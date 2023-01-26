from flask_wtf import FlaskForm
from wtforms import StringField, DateField, TimeField, RadioField, SelectField, SubmitField, DateTimeLocalField ,validators

class ModulForm(FlaskForm):
    veranstaltungsname = StringField('Veranstaltungsname', [validators.InputRequired(), validators.Length(min=2, max=128)])
    submit_termin = SubmitField('Termin hinzufügen')
    submit_all = SubmitField('Senden')

class TerminForm(FlaskForm):
    datum = DateField('Datum', validators = [validators.InputRequired()])
    von_Uhrzeit = TimeField('von', [validators.InputRequired()], format="%H:%M")
    bis_Uhrzeit = TimeField('bis', [validators.InputRequired()], format="%H:%M")
    wiederholung = RadioField('Wiederholung', choices=[(1, 'nie'), (2, 'wöchentlich'), (3, 'alle 2 Wochen'), (4, 'monatlich'), (5, 'jährlich')], validators=[validators.InputRequired()], coerce=int)
    typ = SelectField('Termintyp auswählen', choices=[(1, 'Vorlesung'), (2, 'Tutorium'), (3, 'Seminar'), (4, 'Prüfung'), (5, 'Sonstiges')], coerce=int)
    submit_termin = SubmitField('Speichern')

class ToDoForm(FlaskForm):
    veranstaltungs_id = SelectField('Modul wählen', choices=[], coerce=int, validators=[validators.InputRequired()]) #anfangs leer initialisert, dynamisch: (veranstaltungsid, 'Veranstaltungsname')
    bezeichnung = StringField('Aufgabe', validators=[validators.InputRequired(), validators.Length(min=2, max=256)])
    wichtigkeit = SelectField('Wichtigkeit wählen', choices=[(0, 'nicht wichtig'), (1, 'wichtig')], coerce=int, validators=[validators.InputRequired()])
    dringlichkeit = SelectField('Dringlichkeit wählen', choices=[(0, 'nicht dringend'), (1, 'dringend')], coerce=int, validators=[validators.InputRequired()])
    deadline = DateTimeLocalField('Zu erledigen bis (optional)', validators=[validators.Optional()], format="%Y-%m-%dT%H:%M") #format beschreibt nicht das Anzeigeformat (das ist local abhängig von den Browser Einstellungen), sondern das Format der übermittelten Daten
    submit_todo = SubmitField('Speichern')

class PomodoroForm(FlaskForm):
    veranstaltungs_id = SelectField('Modul wählen', choices=[], coerce=int, validators=[validators.InputRequired()]) #anfangs leer initialisert, dynamisch: (veranstaltungsid, 'Veranstaltungsname')

class KalenderForm(FlaskForm):
    jahr = SelectField('Jahr wählen', choices=[], coerce=int, validators=[validators.InputRequired()]) #Choices fürs Jahr werden in der Route dynamisch gesetzt
    monat = SelectField('Monat wählen', choices=[(1, 'Januar'), (2, 'Februar'), (3, 'März'), (4, 'April'), (5, 'Mai'), (6, 'Juni'), (7, 'Juli'), (8, 'August'), (9, 'September'), (10, 'Oktober'), (11, 'November'), (12, 'Dezember')], coerce=int, validators=[validators.InputRequired()])