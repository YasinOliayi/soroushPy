from .filter import Filter
from ..models import Update


def check(update: Update) -> bool:

    return update.message and update.message.voice


voice = Filter(check)