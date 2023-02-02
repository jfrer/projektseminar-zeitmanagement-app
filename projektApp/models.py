from . import db
from flask_login import UserMixin


class Veranstaltung(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    veranstaltungsname = db.Column(db.String(128))
    gelernte_Zeit = db.Column(db.Integer, default=0) #in Minuten
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    termine = db.relationship('Termin', cascade="all, delete-orphan") #Termin kann nicht losgelöst von Veranstaltung existieren
    todos = db.relationship('ToDo', cascade="all, delete-orphan") #ToDos auch nicht
    

class Termin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    datum = db.Column(db.Date)
    von_Uhrzeit = db.Column(db.Time)
    bis_Uhrzeit = db.Column(db.Time)
    wiederholung = db.Column(db.Integer) #1 Nie, 2 Wöchentlich, 3 alle 2 Wochen, 4 monatlich, 5 jährlich -> wird über Lookup Funktion get_alle_termine_datum aufgelöst
    typ = db.Column(db.Integer) #1 Vorlesung, 2 Tutorium, 3 Seminar, 4 Prüfung, 5 Sonstiges -> Wird über Jinja Filter termin_typ (in jinja_filters) aufgelöst
    veranstaltungs_id = db.Column(db.Integer, db.ForeignKey('veranstaltung.id'))

class ToDo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    bezeichnung = db.Column(db.String(256))
    wichtigkeit = db.Column(db.Boolean)
    dringlichkeit = db.Column(db.Boolean)
    deadline = db.Column(db.DateTime)
    veranstaltungs_id = db.Column(db.Integer, db.ForeignKey('veranstaltung.id'))

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True)
    passwort = db.Column(db.String(150))
    veranstaltungen = db.relationship('Veranstaltung', cascade="all, delete-orphan")
