from flask import Blueprint, render_template, request, flash, url_for, redirect, abort
from .models import Veranstaltung, Termin
from . import db
from .forms import ModulForm, TerminForm
from flask_login import login_user, login_required, logout_user, current_user

courses = Blueprint('courses',__name__)

@courses.route('/')
@login_required
def module():
    veranstaltungen = current_user.veranstaltungen
    return render_template("courses/module.html", veranstaltungen=veranstaltungen)

@courses.route('/modul-hinzufuegen', methods=['GET', 'POST'])
@login_required
def modul_hinzufuegen():
    form = ModulForm()
    if request.method == 'POST':
        #db.session.rollback() #Wird benötigt damit Datenbankverbindung wieder geöffnet wird. Noch nicht herausgefunden warum Datenbankverbindung vorher noch in Benutzung
        if form.validate():
            veranstaltung = Veranstaltung(veranstaltungsname=form.veranstaltungsname.data, user_id=current_user.id)
            #existiert bereits eine Veranstaltung unter diesem Namen für diesen User? Nur hinzufügen, wenn nicht
            veranstaltung_exists = db.session.execute(db.select(Veranstaltung).filter_by(veranstaltungsname = veranstaltung.veranstaltungsname, user_id=veranstaltung.user_id)).scalar() #scalar_one()
            if veranstaltung_exists is None:
               db.session.add(veranstaltung)
               db.session.commit()
            else:
                db.session.rollback()
                flash('Es existiert bereits eine Veranstaltung unter diesem Namen', category= 'error')
                return redirect(url_for('courses.modul_hinzufuegen')) #auf Seite bleiben, wenn Name bereits existiert
            if form.submit_termin.data:
                return redirect(url_for('courses.termin_hinzufuegen', veranstaltungsid=veranstaltung.id)) #zu Termine hinzufügen wechseln
            elif form.submit_all.data:
                return redirect(url_for('courses.module')) #zur Modulseite zurück
    return render_template("courses/addModul.html", form=form)

@courses.route('/modul-bearbeiten/<int:veranstaltungsid>', methods=['GET', 'POST'])
@login_required
def modul_bearbeiten(veranstaltungsid):
    veranstaltung = db.get_or_404(Veranstaltung, veranstaltungsid)
    #Schutz vor unerlaubtem Zugriff:
    if current_user.id != veranstaltung.user_id:
        abort(404)
    form = ModulForm()
    if request.method == 'GET':
        form.veranstaltungsname.data = veranstaltung.veranstaltungsname
    if request.method == 'POST':
        if form.validate():
            #Name hat sich geändert
            if(veranstaltung.veranstaltungsname != form.veranstaltungsname.data):
                #Check ob eine andere Veranstaltung bereits diesen Namen hat 
                if (db.session.execute(db.select(Veranstaltung).filter_by(veranstaltungsname=form.veranstaltungsname.data, user_id=current_user.id)).scalar()) is None:
                    veranstaltung.veranstaltungsname = form.veranstaltungsname.data
                    db.session.commit()
                    return redirect(url_for('courses.module'))
                else:
                    db.session.rollback()
                    flash('Es existiert bereits eine Veranstaltung unter diesem Namen', category= 'error')
            #Name unverändert
            else:
                return redirect(url_for('courses.module'))
    return render_template("courses/editModul.html", form=form, termine=veranstaltung.termine, veranstaltungsid=veranstaltungsid)

@courses.route('/modul-loeschen/<int:veranstaltungsid>', methods=['POST'])
@login_required
def modul_loeschen(veranstaltungsid):
    veranstaltung = db.get_or_404(Veranstaltung, veranstaltungsid)
    #Schutz vor unerlaubtem Zugriff:
    if current_user.id != veranstaltung.user_id:
        abort(404)
    db.session.delete(veranstaltung)
    db.session.commit()
    return redirect(url_for('courses.module'))

@courses.route('termin-hinzufuegen/<int:veranstaltungsid>', methods=['GET', 'POST'])
@login_required
def termin_hinzufuegen(veranstaltungsid):
    form = TerminForm()
    veranstaltung = db.get_or_404(Veranstaltung, veranstaltungsid)
    #Schutz vor unerlaubtem Zugriff:
    if current_user.id != veranstaltung.user_id:
        abort(404)
    if request.method == 'POST':
        if form.validate():
            termin = Termin(datum=form.datum.data, von_Uhrzeit=form.von_Uhrzeit.data, bis_Uhrzeit=form.bis_Uhrzeit.data, wiederholung = form.wiederholung.data, typ=form.typ.data, veranstaltungs_id=veranstaltung.id)
            #Termin ist auch gleich, wenn Wiederholungstyp unterschiedlich. Es sollen keine gleichen Termine für eine Veranstaltung existieren
            termin_exists = db.session.execute(db.select(Termin).filter_by(datum=termin.datum, von_Uhrzeit=termin.von_Uhrzeit, bis_Uhrzeit=termin.bis_Uhrzeit, typ=termin.typ, veranstaltungs_id=termin.veranstaltungs_id)).scalar()
            if termin_exists is None:
                db.session.add(termin)
                db.session.commit()
            else:
                db.session.rollback()
            return redirect(url_for('courses.modul_bearbeiten', veranstaltungsid=veranstaltung.id))
        else:
            return redirect(url_for('courses.termin_hinzufuegen', veranstaltungsid=veranstaltungsid))
    return render_template("courses/addOrEditTermin.html", form=form, mode="hinzufügen", veranstaltungsid=veranstaltungsid, terminid=None)

@courses.route('termin-bearbeiten/<int:terminid>', methods=['GET','POST'])
@login_required
def termin_bearbeiten(terminid):
    termin = db.get_or_404(Termin, terminid)
    #Schutz vor unerlaubtem Zugriff: zugehörige Veranstaltung wird geladen um nachzuschauen ob diese zum eingeloggten User gehört
    veranstaltung = db.get_or_404(Veranstaltung, termin.veranstaltungs_id)
    if current_user.id != veranstaltung.user_id:
        abort(404)
    form = TerminForm()
    if request.method == 'GET':
        form.datum.data = termin.datum
        form.von_Uhrzeit.data = termin.von_Uhrzeit
        form.bis_Uhrzeit.data = termin.bis_Uhrzeit
        form.wiederholung.data = termin.wiederholung
        form.typ.data = termin.typ
    if request.method == 'POST':
        if form.validate():
            #Check ob Änderungen um unnötige Commits zu vermeiden
            if not (form.datum.data == termin.datum and form.von_Uhrzeit.data == termin.von_Uhrzeit and form.bis_Uhrzeit.data == termin.bis_Uhrzeit and form.wiederholung.data == termin.wiederholung and form.typ.data == termin.typ):
                #auch wenn vorher auf Änderungen geprüft wurde: Wenn nur Wiederholung geändert wird (die nicht in Gleichheit zählt), muss sichergestellt werden dass hier nicht derselbe Termin gefunden wird
                termin_exists = db.session.execute(db.select(Termin).filter(Termin.id != termin.id,Termin.datum==form.datum.data, Termin.von_Uhrzeit ==form.von_Uhrzeit.data, Termin.bis_Uhrzeit==form.bis_Uhrzeit.data, Termin.typ==form.typ.data, Termin.veranstaltungs_id==termin.veranstaltungs_id)).scalar()
                if termin_exists is None:
                    termin.datum = form.datum.data
                    termin.von_Uhrzeit = form.von_Uhrzeit.data
                    termin.bis_Uhzeit = form.bis_Uhrzeit.data
                    termin.wiederholung = form.wiederholung.data
                    termin.typ = form.typ.data
                    db.session.commit()
                else:
                    db.session.rollback()
                    flash('Für diese Veranstaltung existiert bereits ein anderer Termin mit diesen Daten', category='error')
            return redirect(url_for('courses.modul_bearbeiten', veranstaltungsid=termin.veranstaltungs_id))
    return render_template("courses/addOrEditTermin.html", form=form, mode="bearbeiten", veranstaltungsid=termin.veranstaltungs_id, terminid = termin.id)

@courses.route('termin-loeschen/<int:terminid>', methods=['POST'])
@login_required
def termin_loeschen(terminid):
    termin = db.get_or_404(Termin, terminid)
    #Schutz vor unerlaubtem Zugriff: zugehörige Veranstaltung wird geladen um nachzuschauen ob diese zum eingeloggten User gehört
    veranstaltung = db.get_or_404(Veranstaltung, termin.veranstaltungs_id)
    if current_user.id != veranstaltung.user_id:
        abort(404)
    db.session.delete(termin)
    db.session.commit()
    return redirect(url_for('courses.modul_bearbeiten', veranstaltungsid=termin.veranstaltungs_id))
