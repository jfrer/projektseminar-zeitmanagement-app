from flask import Blueprint, render_template, request, flash, redirect, url_for
from .models import User
from werkzeug.security import generate_password_hash, check_password_hash
from . import db 
from flask_login import login_user, login_required, logout_user, current_user


auth = Blueprint('auth', __name__)

@auth.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        passwort = request.form.get('passwort')

        user = db.session.execute(db.select(User).filter_by(email = email)).scalar() #User.query.filter_by(email = email).first()
        if user:
            if check_password_hash(user.passwort, str(passwort)):
               flash('Erfolgreich', category= 'erfolgreich')
               login_user(user, remember=True) 
               return redirect(url_for('views.index'))
            else:
                flash('Falsches Passwort', category='passwort') 
        else:
            flash('Account existiert nicht', category='passwort')        
    return render_template("login.html", user=current_user)

@auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))

@auth.route('/signup', methods=['GET','POST'])
def signup():
    if request.method == 'POST':
        email = request.form.get('email')
        passwort = request.form.get('passwort')
        passwort2 = request.form.get('passwort2')

        user = db.session.execute(db.select(User).filter_by(email = email)).scalar()#User.query.filter_by(email = email).first()
        if user:
            flash('Email existiert schon', category='passwort')

        elif passwort != passwort2:
            flash('Passwörter sind nicht gleich', category='passwort')
        else:
            new_user = User(email = email, passwort = generate_password_hash(str(passwort), method='sha256'))
            db.session.add(new_user)
            db.session.commit()
            login_user(new_user, remember=True)

            flash('Account angelegt', category='erfolgreich')
            return redirect(url_for('views.index')) 
            
            

    return render_template("signup.html", user=current_user)