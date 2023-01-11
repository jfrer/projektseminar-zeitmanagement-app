#jinja Filter
from flask import Blueprint


filter = Blueprint('filter',__name__, template_folder='templates')

@filter.app_template_filter('date_format')
def date_format(value, format="%d.%m.%y"):
    return value.strftime(format)
@filter.app_template_filter('time_format')
def time_format(value, format="%H:%M"):
    return value.strftime(format)
@filter.app_template_filter('termin_typ')
def termin_typ(value):
    typ_dict = {1: 'Vorlesung', 2: 'Tutorium', 3: 'Seminar', 4: 'Prüfung', 5: 'Sonstiges'}
    return typ_dict[value]

@filter.app_template_filter('date_month_format')
def date_month_format(date):
    #eigene Abkürzungen für Monat statt der englischen (%b)
    months = {1: 'Jan.', 2: 'Feb.', 3: 'Mär.', 4: 'Apr.', 5: 'Mai', 6: 'Jun.', 7: 'Jul.', 8: 'Aug.', 9: 'Sep.', 10: 'Okt.', 11: 'Nov.', 12: 'Dez.'}
    day = date.strftime("%d.")
    month = months[date.month]
    return f'{day} {month}'