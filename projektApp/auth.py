from flask import Blueprint, render_template, request, flash, redirect, url_for
from .models import User
from werkzeug.security import generate_password_hash, check_password_hash
from . import db 

auth = Blueprint('auth', __name__)

@auth.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        passwort = request.form.get('passwort')

        user = User.query.filter_by(email = email).first()
        if user:
            if check_password_hash(user.passwort, passwort):
               flash('Erfolgreich', category= 'erfolgreich') 
            else:
                flash('Falsches Passwort', category='passwort') 
        else:
            flash('Account existiert nicht', category='passwort')        
    return render_template("login.html")

@auth.route('/logout')
def logout():
    return render_template("login.html")

@auth.route('/signup', methods=['GET','POST'])
def signup():
    if request.method == 'POST':
        email = request.form.get('email')
        passwort = request.form.get('passwort')
        passwort2 = request.form.get('passwort2')

       
        if passwort != passwort2:
            flash('Passwörter sind nicht gleich', category='passwort')
        else:
            new_user = User(email = email, passwort = generate_password_hash(passwort, method='sha256'))
            db.session.add(new_user)
            db.session.commit()
            flash('Account angelegt', category='erfolgreich')
            return redirect(url_for('views.index')) 
            #add user 
            

    return render_template("signup.html")