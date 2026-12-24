from .filter import Filter
from ..models import Update


def user_id(value):

    def check(update: Update):
        return str(update.user_id) == str(value)

    return Filter(check)