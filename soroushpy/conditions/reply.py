from ..models import Update
from .filter import Filter

def check(update: Update):

    return (
        update.message is not None and
        update.message.reply_to_message is not None
    )


reply = Filter(check)