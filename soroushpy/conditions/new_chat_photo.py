from .filter import Filter
from ..models import Update


def check(update: Update):

    return (
        update.message is not None and
        update.message.new_chat_photo is not None
    )


new_chat_photo = Filter(check)