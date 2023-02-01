#jinja Filter
from flask import Blueprint
from datetime import date


filter = Blueprint('filter',__name__, template_folder='templates')

#Formatierung Datum mit Jahr
@filter.app_template_filter('date_format')
def date_format(value, format="%d.%m.%y"):
    return value.strftime(format)

#Formatierung Uhrzeit
@filter.app_template_filter('time_format')
def time_format(value, format="%H:%M"):
    return value.strftime(format)

#Termintyp ist in Datenbank als Int von 1-5 gespeichert, Auflösung erfolgt durch den Filter
@filter.app_template_filter('termin_typ')
def termin_typ(value):
    typ_dict = {1: 'Vorlesung', 2: 'Tutorium', 3: 'Seminar', 4: 'Prüfung', 5: 'Sonstiges'}
    return typ_dict[value]

#Formatierung der gelernten Zeit für Modulübersicht
@filter.app_template_filter('learning_time_format')
def learning_time_format(value):
    #value ist gelernete Zeit in Minuten
    h = value // 60 #Stunden
    m = value % 60 #Minuten
    if h == 0:
        return f'{m}m'
    elif m == 0:
        return f'{h}h'
    else:
        return f'{h}h:{m}m'

#Formatierung Datum ohne Jahr mit abgekürztem Monat
@filter.app_template_filter('date_month_format')
def date_month_format(datum):
    #eigene Abkürzungen für Monat statt der englischen (%b)
    months = {1: 'Jan.', 2: 'Feb.', 3: 'Mär.', 4: 'Apr.', 5: 'Mai', 6: 'Jun.', 7: 'Jul.', 8: 'Aug.', 9: 'Sep.', 10: 'Okt.', 11: 'Nov.', 12: 'Dez.'}
    day = datum.strftime("%d.")
    month = months[datum.month]
    return f'{day} {month}'
#Formatierung mit vollem Monat für Zeitplan
@filter.app_template_filter('date_full_month_format')
def date_full_month_format(datum):
    months = {1: 'Januar', 2: 'Februar', 3: 'März', 4: 'April', 5: 'Mai', 6: 'Juni', 7: 'Juli', 8: 'August', 9: 'September', 10: 'Oktober', 11: 'November', 12: 'Dezember'}
    day = datum.strftime("%d.")
    month = months[datum.month]
    return f'{day} {month}'

#nur den Tag
@filter.app_template_filter('date_day_only')
def date_day_only(datum):
    return datum.strftime("%d")
#gibt wieder wie viele Tage das Datum in der Zukunft liegt (negativ für vergangende Tage)
@filter.app_template_filter('days_from_today')
def days_from_today(datum):
    return (datum - date.today()).days

#nutzt den Filter days_from_today um zu testen ob die deadline eines Todos höchstens 2 Tage in der Zukunft liegt 
@filter.app_template_test('le_than_2_days')
def less_than_2_days(deadline):
    return days_from_today(deadline.date()) <= 2