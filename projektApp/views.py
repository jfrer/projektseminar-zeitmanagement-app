from flask import Blueprint, render_template, request, redirect, url_for
from .models import Veranstaltung, ToDo
from . import db
from .forms import ToDoForm
from operator import attrgetter
from itertools import groupby

views = Blueprint('views',__name__)

@views.route('/')
def index():
    veranstaltungen = list(db.session.execute(db.select(Veranstaltung)).scalars()) #Ansonsten nicht mehrfach verwendbar
    todos = [todo for veranstaltung in veranstaltungen for todo in veranstaltung.todos] #flat list aller todos
    #Gruppieren der ToDos nach Wichtigkeit und Dringlichkeit
    todos.sort(key = attrgetter('wichtigkeit', 'dringlichkeit'))
    todo_dict = {groupname: list(group) for (groupname, group) in groupby(todos, key= attrgetter('wichtigkeit', 'dringlichkeit'))}
    return render_template("index.html", todo_dict=todo_dict)
@views.route('/kalender')
def kalender():
    return render_template("Kalender.html")
@views.route('/to-do', methods=['GET', 'POST'])
def toDo():
    form = ToDoForm()
    veranstaltungen = list(db.session.execute(db.select(Veranstaltung)).scalars()) #Ansonsten nicht mehrfach verwendbar
    if veranstaltungen is not None:
        form.veranstaltungs_id.choices = [(veranstaltung.id, veranstaltung.veranstaltungsname) for veranstaltung in veranstaltungen]
    todos = [todo for veranstaltung in veranstaltungen for todo in veranstaltung.todos] #flat list aller todos
    #Gruppieren der ToDos nach Wichtigkeit und Dringlichkeit
    todos.sort(key = attrgetter('wichtigkeit', 'dringlichkeit'))
    todo_dict = {groupname: list(group) for (groupname, group) in groupby(todos, key= attrgetter('wichtigkeit', 'dringlichkeit'))}
    if request.method == 'POST':
        if form.validate():
            print(form.data)
            todo = ToDo(bezeichnung=form.bezeichnung.data, wichtigkeit=form.wichtigkeit.data, dringlichkeit=form.dringlichkeit.data, deadline=form.deadline.data, veranstaltungs_id=form.veranstaltungs_id.data)
            db.session.add(todo)
            db.session.commit()
            return redirect(url_for('views.toDo'))
    return render_template("todo.html", form=form, todo_dict=todo_dict)
@views.route('/to-do/bearbeiten/<int:todoid>', methods = ['GET', 'POSt'])
def todo_bearbeiten(todoid):
    todo = db.get_or_404(ToDo, todoid)
    form = ToDoForm()
    veranstaltungen = list(db.session.execute(db.select(Veranstaltung)).scalars()) #Ansonsten nicht mehrfach verwendbar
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
@views.route('to-do/loeschen/<int:todoid>', methods = ['GET'])
def todo_loeschen(todoid):
    todo = db.get_or_404(ToDo, todoid)
    if todo is not None:
        db.session.delete(todo)
        db.session.commit()
    else:
        db.session.rollback()
    print(request.referrer)
    return redirect(url_for('views.toDo'))
@views.route('/pomodoro')
def pomodoro():
    return render_template("pomodoro.html")


