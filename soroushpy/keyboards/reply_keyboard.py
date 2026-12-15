from typing import List
import json

class Button:
    __slots__ = ('text', 'request_contact', 'request_location')

    def __init__(self, text: str, request_contact: bool = False, request_location: bool = False):
        self.text = text
        self.request_contact = request_contact
        self.request_location = request_location

    def to_dict(self):
        return {'text': self.text, 'request_contact': self.request_contact, 'request_location': self.request_location}


class KeypadRow:
    __slots__ = ('buttons',)

    def __init__(self, buttons: List[Button]):
        self.buttons = buttons

    def to_list(self):

        result = []

        for btn in self.buttons:
          
            result.append(btn.to_dict())
           
        return result


class Keypad:
    __slots__ = ('rows', 'one_time_keyboard', 'resize_keyboard', 'input_field_placeholder')

    def __init__(self, rows: List[KeypadRow], one_time: bool = False, resize: bool = True, input_field_placeholder : str = ""):
        self.rows = rows
        self.one_time_keyboard = one_time
        self.resize_keyboard = resize
        self.input_field_placeholder = input_field_placeholder

    def _build_dict(self):
        keyboard = [row.to_list() for row in self.rows]
        return {
            'keyboard': keyboard,
            'one_time_keyboard': self.one_time_keyboard,
            'resize_keyboard': self.resize_keyboard,
            'input_field_placeholder' : self.input_field_placeholder
        }

    def to_dict(self):
        return json.dumps(self._build_dict())

    def __str__(self):
        return json.dumps(self.to_dict())
