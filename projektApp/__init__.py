from flask import Flask

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = '\xa4\xa3W\xe4hSY\xf4\x84\x1a&\xb0\x05\r\x10\xafg\x18\x07\xfd\xa4\x19\xf4\x99' #generiert mit os.urandom(24)

    #Blueprints importieren und registrieren
    from .views import views
    app.register_blueprint(views, url_prefix='/')
    return app