from .filter import Filter
from ..models import Update


def chat_id(value):

    def check(update: Update):
        return str(update.chat_id) == str(value)

    return Filter(check)