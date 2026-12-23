from .filter import Filter
from ..models import Update


def check(update: Update):

    return (
        update.message is not None and
        update.message.document is not None
    )


document = Filter(check)