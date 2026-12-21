from .filter import Filter
from ..models import Update

def check(update : Update) -> bool:

    return update.chat_type == "private" 

private = Filter(check) 