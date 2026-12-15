from .filter import Filter
from ..models import Update


def check(update: Update):

    return (
        update.message is not None and
        update.message.pinned_message is not None
    )


pinned_message = Filter(check)