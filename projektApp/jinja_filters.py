#jinja Filter
from flask import Blueprint


filter = Blueprint('filter',__name__, template_folder='templates')

@filter.app_template_filter('date_format')
def date_format(value, format="%d.%m.%y"):
    return value.strftime(format)
@filter.app_template_filter('time_format')
def time_format(value, format="%H:%M"):
    return value.strftime(format)