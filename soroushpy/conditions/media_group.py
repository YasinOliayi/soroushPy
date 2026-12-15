from .filter import Filter
from ..models import Update


def check(update: Update):

    return (
        update.message is not None and
        update.message.media_group_id is not None
    )


media_group = Filter(check)