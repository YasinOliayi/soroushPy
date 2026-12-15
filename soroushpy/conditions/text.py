from .filter import Filter
from ..models import Update


def check(update: Update):

    return (
        update.message and
        update.message.text
    )


text = Filter(check)