from ..models import Update
from .filter import Filter


def callback_query(callback_data : str = None):

    def check(update: Update):

        if update.callback_query is None:
            return False

        if callback_data is None:
            return True

        return update.callback_query.data == callback_data

    return Filter(check)