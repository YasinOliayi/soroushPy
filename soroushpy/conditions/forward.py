from .filter import Filter
from ..models import Update


def check(update: Update):

    return (
        update.message is not None and
        update.message.forward_from is not None
    )


forward = Filter(check)