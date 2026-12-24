import json
from typing import  List

class InlineButton:
    __slots__ = ('text', 'url', 'callback_data')

    def __init__(self, text: str, url: str = None, callback_data: str = None):
        self.text = text
        self.url = url
        self.callback_data = callback_data

       
    def to_dict(self):
        return {k: v for k, v in {
            'text': self.text,
            'url': self.url,
            'callback_data': self.callback_data,
        }.items() if v is not None}


class InlineRow:
    __slots__ = ('buttons',)

    def __init__(self, buttons: List[InlineButton]):
       
        self.buttons = buttons

    def to_list(self):
        return [btn.to_dict() for btn in self.buttons]


class InlineKeypad:
    __slots__ = ('rows',)

    def __init__(self, rows: List[InlineRow]):
        self.rows = rows

    def to_dict(self):
        return json.dumps({'inline_keyboard': [row.to_list() for row in self.rows]})

    def __str__(self):
        return json.dumps(self.to_dict())
