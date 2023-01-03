from . import db

class Veranstaltung(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    veranstaltungsname = db.Column(db.String(128), unique=True)
    gelernte_Zeit = db.Column(db.Integer, default=0)
    termine = db.relationship('Termin', cascade="all, delete-orphan") #Termin kann nicht losgelöst von Veranstaltung existieren

class Termin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    datum = db.Column(db.Date)
    von_Uhrzeit = db.Column(db.Time)
    bis_Uhrzeit = db.Column(db.Time)
    wiederholung = db.Column(db.Integer) #1 Nie, 2 Wöchentlich, 3 alle 2 Wochen, 4 monatlich, 5 jährlich
    typ = db.Column(db.Integer) #1 Vorlesung, 2 Tutorium, 3 Seminar, 4 Prüfung, 5 Sonstiges
    veranstaltungs_id = db.Column(db.Integer, db.ForeignKey('veranstaltung.id'))