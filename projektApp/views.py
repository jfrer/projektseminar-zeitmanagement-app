from flask import Blueprint, render_template, request, redirect, url_for, abort
from .models import Veranstaltung, ToDo
from . import db
from .forms import ToDoForm, PomodoroForm, KalenderForm
from operator import attrgetter
from itertools import groupby
from datetime import datetime, timedelta, date
from calendar import monthrange
from flask_login import login_required, current_user


views = Blueprint('views',__name__)

@views.route('/')
@login_required
def index():
    veranstaltungen = current_user.veranstaltungen
    #todos
    todos = [todo for veranstaltung in veranstaltungen for todo in veranstaltung.todos] #flat list aller todos
    #Gruppieren der ToDos nach Wichtigkeit und Dringlichkeit
    todos.sort(key = attrgetter('wichtigkeit', 'dringlichkeit'))
    todo_dict = {groupname: list(group) for (groupname, group) in groupby(todos, key= attrgetter('wichtigkeit', 'dringlichkeit'))}
    #termine
    termine = [termin for veranstaltung in veranstaltungen for termin in veranstaltung.termine] #flat list aller Termine
    heute = datetime.today().date()
    morgen = heute + timedelta(days=1)
    uebermorgen = heute + timedelta(days=2)
    termine_heute = get_alle_termine_datum(heute, termine)
    termine_morgen = get_alle_termine_datum(morgen, termine)
    termine_uebermorgen = get_alle_termine_datum(uebermorgen, termine)
    #sortieren
    termine_heute.sort(key = attrgetter('von_Uhrzeit'))
    termine_morgen.sort(key = attrgetter('von_Uhrzeit'))
    termine_uebermorgen.sort(key = attrgetter('von_Uhrzeit'))
    #prüfungstermine von heute bis übermorgen für Erinnerungen
    pruefungen_next = [termin for termin in [*termine_heute, *termine_morgen, *termine_uebermorgen] if termin.typ == 4]
    return render_template("index.html", todo_dict=todo_dict, termine_heute=termine_heute, termine_morgen=termine_morgen, termine_uebermorgen=termine_uebermorgen, veranstaltungen=veranstaltungen, pruefungen_next=pruefungen_next)

#Das Dashboard und der Kalender nutzen diese Funktion, die eine Liste von Terminen danach filtert, ob sie an einem bestimmten Tag stattfinden (out-of-place) 
def get_alle_termine_datum(datum, termine):
    def is_last_day_of_month(datum):
        this_month = datum.month
        next_day_month = (datum + timedelta(days=1)).month
        return this_month != next_day_month
    termine_heute = []
    for termin in termine:
        match termin.wiederholung:
            case 1:
                #keine Wiederholung, der Check wird bei case 2, 3, 4, 5 implizit mit abgedeckt
                if datum == termin.datum:
                    termine_heute.append(termin)
            case 2:
                #jede Woche: Der Abstand der beiden Termine muss 7 Tage betragen und datum muss weiter in der Zukunft liegen als Termin
                #datum == termin.datum ist auch abgedeckt
                diff = (datum - termin.datum).days 
                if diff % 7 == 0 and diff >= 0:
                    termine_heute.append(termin)
            case 3:
                #alle 2 Wochen: gleiches Prinzip wie jede Woche
                diff = (datum - termin.datum).days
                if diff % 14 == 0 and diff >= 0:
                    termine_heute.append(termin)
            case 4:
                #jeden Monat: Tag gleich
                #außerdem find monatliche Termine, die an einem Tag stattfinden sollen, der im kürzeren Monat nicht existiert stattdessen am letzten Tag des Monats statt
                if (datum.day == termin.datum.day or is_last_day_of_month(datum) and datum.day < termin.datum.day) and (datum - termin.datum).days >= 0:
                    termine_heute.append(termin)
            case 5:
                #jedes Jahr: Tag und Monat gleich
                #Specialcase für jährliche Termine die am 29. Februar stattfinden nicht implementiert
                if datum.day == termin.datum.day and datum.month == termin.datum.month and (datum - termin.datum).days >= 0:
                    termine_heute.append(termin)
            case _:
                raise ValueError(f'Termin {termin.id} hat Wiederholung {termin.wiederholung}. Geforderte Wiederholung: [1-5]')
    return termine_heute

@views.route('/kalender/<int:jahr>/<int:monat>', methods=['GET', 'POST'])
@login_required
def kalender(jahr, monat):
    form = KalenderForm()
    form.jahr.choices = [(jahr-1, jahr-1), (jahr, jahr), (jahr+1, jahr+1)] #letztes Jahr, dieses Jahr, nächstes Jahr
    veranstaltungen = current_user.veranstaltungen #werden benötigt um zu den Terminen die passende Veranstaltung anzuzeigen & für Termine
    if request.method == 'GET':
        form.jahr.data = jahr
        form.monat.data = monat
        termine = [termin for veranstaltung in veranstaltungen for termin in veranstaltung.termine] #flat list aller Termine
        tage = [date(jahr, monat, tag) for tag in range(1, monthrange(jahr, monat)[-1] + 1)] #monthrange gibt (Wochentag des 1. tages, Anzahl Tage) für den Monat und das Jahr wieder, nur Anzahl Tage benötigt
        #enthält alle {Tag:Termine} Paare für den aktuellen Monat, für die Tage die Termine haben. Termine sind sortiert nach Startzeit 
        calendar_dict = {tag: sorted(get_alle_termine_datum(tag, termine), key=attrgetter('von_Uhrzeit')) for tag in tage if get_alle_termine_datum(tag, termine)}
        #POST ohne Nebeneffekte sollte eigentlich ein GET Request sein, macht aber die Nutzung von Route Parametern ohne zusätzliches JavaScript möglich
    if request.method == 'POST':
        if form.validate():
            return redirect(url_for('views.kalender', jahr=form.jahr.data, monat=form.monat.data))
    return render_template("kalender.html", form=form, veranstaltungen=veranstaltungen, calendar_dict=calendar_dict)

@views.route('/to-do', methods=['GET', 'POST'])
@login_required
def toDo():
    form = ToDoForm()
    veranstaltungen = current_user.veranstaltungen
    #veranstaltungen = list(db.session.execute(db.select(Veranstaltung)).scalars()) #Ansonsten nicht mehrfach verwendbar
    if veranstaltungen is not None:
        form.veranstaltungs_id.choices = [(veranstaltung.id, veranstaltung.veranstaltungsname) for veranstaltung in veranstaltungen]
    todos = [todo for veranstaltung in veranstaltungen for todo in veranstaltung.todos] #flat list aller todos
    #Gruppieren der ToDos nach Wichtigkeit und Dringlichkeit
    todos.sort(key = attrgetter('wichtigkeit', 'dringlichkeit'))
    todo_dict = {groupname: list(group) for (groupname, group) in groupby(todos, key= attrgetter('wichtigkeit', 'dringlichkeit'))}
    if request.method == 'POST':
        if form.validate():
            todo = ToDo(bezeichnung=form.bezeichnung.data, wichtigkeit=form.wichtigkeit.data, dringlichkeit=form.dringlichkeit.data, deadline=form.deadline.data, veranstaltungs_id=form.veranstaltungs_id.data)
            db.session.add(todo)
            db.session.commit()
            return redirect(url_for('views.toDo'))
    return render_template("todo.html", form=form, todo_dict=todo_dict, veranstaltungen=veranstaltungen)

@views.route('/to-do/bearbeiten/<int:todoid>', methods = ['GET', 'POSt'])
@login_required
def todo_bearbeiten(todoid):
    todo = db.get_or_404(ToDo, todoid)
    #Schutz vor unerlaubtem Zugriff:
    veranstaltung = db.get_or_404(Veranstaltung, todo.veranstaltungs_id)
    if current_user.id != veranstaltung.user_id:
        abort(404)
    form = ToDoForm()
    veranstaltungen = current_user.veranstaltungen
    if veranstaltungen is not None:
        form.veranstaltungs_id.choices = [(veranstaltung.id, veranstaltung.veranstaltungsname) for veranstaltung in veranstaltungen]
    if request.method == 'GET':
        form.veranstaltungs_id.data = todo.veranstaltungs_id
        form.wichtigkeit.data = todo.wichtigkeit
        form.dringlichkeit.data = todo.dringlichkeit
        form.bezeichnung.data = todo.bezeichnung
        form.deadline.data = todo.deadline
    if request.method == 'POST':
        if form.validate():
            todo.veranstaltungs_id = form.veranstaltungs_id.data
            todo.wichtigkeit = form.wichtigkeit.data
            todo.dringlichkeit = form.dringlichkeit.data
            todo.bezeichnung = form.bezeichnung.data
            todo.deadline = form.deadline.data
            db.session.commit()
            return redirect(url_for('views.toDo'))
    return render_template("todoEdit.html", form=form, todo=todo)

@views.route('to-do/loeschen/<int:todoid>', methods = ['POST'])
@login_required
def todo_loeschen(todoid):
    todo = db.get_or_404(ToDo, todoid)
    #Schutz vor unerlaubtem Zugriff:
    veranstaltung = db.get_or_404(Veranstaltung, todo.veranstaltungs_id)
    if current_user.id != veranstaltung.user_id:
        abort(404)
    db.session.delete(todo)
    db.session.commit()
    return redirect(url_for('views.toDo'))

@views.route('/pomodoro', methods=['GET','POST'])
@login_required
def pomodoro():
    form= PomodoroForm()
    veranstaltungen = current_user.veranstaltungen
    if veranstaltungen is not None:
        form.veranstaltungs_id.choices = [(veranstaltung.id, veranstaltung.veranstaltungsname) for veranstaltung in veranstaltungen]
    if request.method== 'POST':
        id=request.form["id"]   
        zeit=request.form["zeit"] 
        veranstaltung= db.get_or_404(Veranstaltung,id)
        veranstaltung.gelernte_Zeit +=int(zeit)
        db.session.commit()
    return render_template("pomodoro.html", form=form)

@views.route('/tipsundtricks', methods=['GET', 'POST'])
@login_required
def tipsundtricks():
    return render_template("tipsundtricks.html")