from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from os import path
from flask_login import LoginManager

db = SQLAlchemy()
DB_NAME = "datebase.db"

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = '\xa4\xa3W\xe4hSY\xf4\x84\x1a&\xb0\x05\r\x10\xafg\x18\x07\xfd\xa4\x19\xf4\x99' #generiert mit os.urandom(24)
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{DB_NAME}' #in den {} Python code (deswegen das f)
    db.init_app(app)

   

    #Blueprints importieren und registrieren
    from .views import views
    from .auth import auth
    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')

    from .models import User
    create_database(app)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(id):
        return User.query.get(int(id))

    return app


def create_database(app):
    if not path.exists('projektApp/' + DB_NAME): #prüfen ob Datenbank existiert
        with app.app_context():
            db.create_all()
        print('Created Database!')
   