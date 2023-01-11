from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from os import path
from flask_login import LoginManager

db = SQLAlchemy()
DB_NAME = "datebase.db"

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = '\xa4\xa3W\xe4hSY\xf4\x84\x1a&\xb0\x05\r\x10\xafg\x18\x07\xfd\xa4\x19\xf4\x99' #generiert mit os.urandom(24)
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{DB_NAME}'
    db.init_app(app)
    #Context Processor der aktuelles Datum global verfügbar macht
    app.context_processor(get_today)
    #Blueprints importieren und registrieren
    from .views import views
    from .courses import courses
    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(courses, url_prefix='/module')
    #Blueprints für jinja Filter importieren und registrieren
    from .jinja_filters import filter
    app.register_blueprint(filter)
    #Datenbankmodelle importieren und Datenbank erstellen wenn sie noch nicht existiert
    from .models import Veranstaltung, Termin
    create_database(app)
    return app

def create_database(app):
    if not path.exists('projektApp/' + DB_NAME):
        with app.app_context():
            db.create_all()
        print('Created Database!')

def get_today():
    return {'current_date' : datetime.today()}