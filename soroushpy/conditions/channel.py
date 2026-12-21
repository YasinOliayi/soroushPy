from .filter import Filter
from ..models import Update


def check(update: Update):

    return update.chat_type == "channel"


channel = Filter(check)