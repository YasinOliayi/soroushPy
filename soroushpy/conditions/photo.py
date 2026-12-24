from .filter import Filter
from ..models import Update


def check(update: Update):

    return (
        update.message is not None and
        update.message.photo is not None
    )


photo = Filter(check)