from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_user, login_required, logout_user, current_user

views = Blueprint('views',__name__)

@views.route('/') #@login_required
def index():
    return render_template("index.html")
@views.route('/kalender')
def kalender():
    return render_template("Kalender.html")
@views.route('/to-do')
def toDo():
    return render_template("todo.html")
@views.route('/pomodoro')
def pomodoro():
    return render_template("pomodoro.html")
@views.route('/module')
def module():
    return render_template("module.html")