from .filter import Filter
from ..models import Update


def check(update: Update):

    return (
        update.message is not None and
        update.message.sticker is not None
    )


sticker = Filter(check)