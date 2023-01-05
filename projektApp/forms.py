from flask_wtf import FlaskForm
from wtforms import StringField, DateField, TimeField, RadioField, SelectField, SubmitField, validators

class ModulForm(FlaskForm):
    veranstaltungsname = StringField('Veranstaltungsname', [validators.InputRequired(), validators.Length(min=2, max=50)])
    submit_termin = SubmitField('Termin hinzufügen')
    submit_all = SubmitField('Senden')

class TerminForm(FlaskForm):
    datum = DateField('Datum', validators = [validators.InputRequired()])
    von_Uhrzeit = TimeField('von', [validators.InputRequired()], format="%H:%M")
    bis_Uhrzeit = TimeField('bis', [validators.InputRequired()], format="%H:%M")
    wiederholung = RadioField('Wiederholung', choices=[(1, 'nie'), (2, 'wöchentlich'), (3, 'alle 2 Wochen'), (4, 'monatlich'), (5, 'jährlich')], validators=[validators.InputRequired()], coerce=int)
    typ = SelectField('Termintyp auswählen', choices=[(1, 'Vorlesung'), (2, 'Tutorium'), (3, 'Seminar'), (4, 'Prüfung'), (5, 'Sonstiges')], coerce=int)
    submit_termin = SubmitField('Speichern')