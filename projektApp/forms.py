from flask_wtf import FlaskForm
from wtforms import StringField, DateField, TimeField, RadioField, SelectField, SubmitField, validators, ValidationError

'''
Custom Validator "RequiredIfButtonOrAny"
Wenn buttonReq gedrückt wird, muss Feld ausgefüllt werden. Wenn buttonOpt gedrückt wird, muss Feld nur ausgefüllt werden,
wenn eins der 3 Felder (field_1 bis field_3) ausgefüllt ist. Funktioniert auch für nur 2 gegebene Felder, indem das 3. Feld gleich
dem eigentlichen Feld gesetzt wird.
'''
class RequiredIfButtonOrAny(object):
    def __init__(self, buttonReq=None, buttonOpt=None, field_1=None, field_2=None, field_3=None, message=None):
        self.buttonReq = buttonReq
        self.buttonOpt = buttonOpt
        self.field_1 = field_1
        self.field_2 = field_2
        self.field_3 = field_3
        if message is None:
            message = 'Fülle dieses Feld aus.'
        self.message = message
    def __call__(self, form, field):
        buttonReq = form._fields.get(self.buttonReq)
        buttonOpt = form._fields.get(self.buttonOpt)
        field_1 = form._fields.get(self.field_1)
        field_2 = form._fields.get(self.field_2)
        field_3 = form._fields.get(self.field_3)

        if None in [buttonReq, buttonOpt, field_1, field_2]:
            raise Exception('Fehlende Argumente. Gegebene Argumente: %s %s %s %s %s', buttonReq, buttonOpt, field_1, field_2, field_3)
        if field_3 is None:
            field_3 = field
        
        if bool(buttonReq.data):
            self.required_field(form, field)
        elif bool(buttonOpt.data):
            if field_1.data or field_2.data or field_3.data:
                self.required_field(form, field)
            else:
                self.optional_field(form, field)
    #einfachere Version von wtforms InputRequired
    def required_field(self, form, field):
        if field.raw_data and field.raw_data[0]:
            return
        field.errors[:] = []
        raise validators.StopValidation(self.message)
    #cleart alle ValidationErrors
    def optional_field(self, form, field):
        field.errors[:] = []

class ModulForm(FlaskForm):
    veranstaltungsname = StringField('Veranstaltungsname', [validators.InputRequired(), validators.Length(min=2, max=50)])
    submit_termin = SubmitField('Termin hinzufügen')
    submit_all = SubmitField('Senden')

class TerminForm(FlaskForm):
    datum = DateField('Datum', validators = [RequiredIfButtonOrAny('submit_termin', 'submit_all', 'von_Uhrzeit', 'bis_Uhrzeit')])
    von_Uhrzeit = TimeField('von', [RequiredIfButtonOrAny('submit_termin', 'submit_all', 'datum', 'bis_Uhrzeit')], format="%H:%M")
    bis_Uhrzeit = TimeField('bis', [RequiredIfButtonOrAny('submit_termin', 'submit_all', 'datum', 'von_Uhrzeit')], format="%H:%M")
    wiederholung = RadioField('Wiederholung', choices=[(1, 'nie'), (2, 'wöchentlich'), (3, 'alle 2 Wochen'), (4, 'monatlich'), (5, 'jährlich')], validators = [RequiredIfButtonOrAny('submit_termin', 'submit_all', 'datum', 'von_Uhrzeit', 'bis_Uhrzeit')])
    typ = SelectField('Termintyp auswählen', choices=[(1, 'Vorlesung'), (2, 'Tutorium'), (3, 'Seminar'), (4, 'Prüfung'), (5, 'Sonstiges')])
    submit_termin = SubmitField('Termin hinzufügen')
    submit_all = SubmitField('Senden')