import json

class ReplyKeyboardRemove:

    __slots__ = ('remove_keyboard',)

    def __init__(self):

        self.remove_keyboard: bool = True

    def to_dict(self) -> dict:

        return json.dumps({
            'remove_keyboard': self.remove_keyboard
        })

