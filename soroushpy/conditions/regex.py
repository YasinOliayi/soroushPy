from .filter import Filter
from ..models import Update

import re


def regex(pattern: str | re.Pattern):

    if isinstance(pattern, re.Pattern):
        compiled = pattern
    else:
        compiled = re.compile(pattern)

    def check(update: Update):

        return (
            update.message and
            update.message.text and
            bool(compiled.search(update.message.text))
        )

    return Filter(check)