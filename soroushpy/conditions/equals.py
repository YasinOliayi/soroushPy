from .filter import Filter
from ..models import Update


def equals(value : str):

    def check(update: Update):

        return (
            update.message is not None and
            update.message.text == value
        )

    return Filter(check)