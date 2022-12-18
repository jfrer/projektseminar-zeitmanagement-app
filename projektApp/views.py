from flask import Blueprint, render_template

views = Blueprint('views',__name__)

@views.route('/')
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