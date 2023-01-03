from flask import Blueprint, render_template, request, flash, url_for, redirect
from .models import Veranstaltung, Termin
from . import db
from .forms import ModulForm, TerminForm

courses = Blueprint('courses',__name__)

@courses.route('/')
def module():
    veranstaltungen = db.session.execute(db.select(Veranstaltung)).scalars()
    return render_template("module.html", veranstaltungen=veranstaltungen)
@courses.route('/modul-hinzufuegen', methods=['GET', 'POST'])
def modul_hinzufuegen():
    form = ModulForm()
    if request.method == 'POST':
        db.session.rollback() #Wird benötigt damit Datenbankverbindung wieder geöffnet wird. Noch nicht herausgefunden warum Datenbankverbindung vorher noch in Benutzung
        if form.validate():
            print(form.data)
            veranstaltung = Veranstaltung(veranstaltungsname=form.veranstaltungsname.data)
            veranstaltung_exists = db.session.execute(db.select(Veranstaltung).filter_by(veranstaltungsname = veranstaltung.veranstaltungsname)).scalar() #scalar_one()
            if veranstaltung_exists is None:
               db.session.add(veranstaltung)
               db.session.commit()
            
            else:
                veranstaltung=veranstaltung_exists #später entfernen und durch auskommentierten Code ersetzen
                '''
                flash('Es existiert bereits eine Veranstaltung unter diesem Namen', category= 'error')
                return render_template("addModul.html", form=form)
                '''
            if form.submit_termin.data:
                return redirect(url_for('courses.termine_hinzufuegen', veranstaltungsname=veranstaltung.veranstaltungsname))
            elif form.submit_all.data:
                return redirect(url_for('courses.module'))
    return render_template("addModul.html", form=form)
@courses.route('/modul-hinzufuegen/<veranstaltungsname>', methods=['GET', 'POST'])
def termine_hinzufuegen(veranstaltungsname):
    form = TerminForm()
    veranstaltung = db.session.execute(db.select(Veranstaltung).filter_by(veranstaltungsname = veranstaltungsname)).scalar()
    if request.method == 'POST':
        if form.validate():
            termin = Termin(datum=form.datum.data, von_Uhrzeit=form.von_Uhrzeit.data, bis_Uhrzeit=form.bis_Uhrzeit.data, wiederholung = form.wiederholung.data, typ=form.typ.data, veranstaltungs_id=veranstaltung.id)
            termin_exists = db.session.execute(db.select(Termin).filter_by(datum=termin.datum, von_Uhrzeit=termin.von_Uhrzeit, bis_Uhrzeit=termin.bis_Uhrzeit, typ=termin.typ, veranstaltungs_id=termin.veranstaltungs_id)).scalar()
            if termin_exists is None and not None in [termin.datum, termin.von_Uhrzeit, termin.bis_Uhrzeit, termin.wiederholung, termin.typ, termin.veranstaltungs_id]:
                db.session.add(termin)
                db.session.commit()
            if form.submit_termin.data:
                #clear Form und reload mit Terminen
                form = TerminForm(formdata=None)
                return redirect(url_for('courses.termine_hinzufuegen', veranstaltungsname=veranstaltungsname))
            elif form.submit_all.data:
                #redirect zu Module ->Wenn Termin NULL Values enthält nicht speichern!!!
                return redirect(url_for('courses.module'))
    return render_template("addTermin.html", form=form, veranstaltungsid=veranstaltung.id, termine=veranstaltung.termine)

@courses.route('/modul_loeschen/<int:veranstaltungsid>', methods=['GET'])
def modul_loeschen(veranstaltungsid):
    veranstaltung = db.get_or_404(Veranstaltung, veranstaltungsid)
    print(veranstaltung)
    print(type(veranstaltung))
    if veranstaltung is not None:
        db.session.delete(veranstaltung)
        db.session.commit()
    return redirect(url_for('courses.module'))

@courses.route('/modul_bearbeiten/<int:veranstaltungsid>', methods=['GET', 'POST'])
def modul_bearbeiten(veranstaltungsid):
    veranstaltung = db.get_or_404(Veranstaltung, veranstaltungsid)
    form = ModulForm()
    if request.method == 'GET':
        form.veranstaltungsname.data = veranstaltung.veranstaltungsname
    if request.method == 'POST':
        if form.validate():
            redirect(url_for('courses.modul_bearbeiten', veranstaltungsid=veranstaltungsid))
    return render_template("editModul.html", form=form, termine=veranstaltung.termine)