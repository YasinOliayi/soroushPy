from .inlinekeyboardbutton import InlineKeyboardButton

class InlineKeyboardMarkup:

    __slots__ = (
        'inline_keyboard',
    )

    def __init__(self, data: dict):

        self.inline_keyboard: list[list[InlineKeyboardButton]] = None
        if data.get('inline_keyboard'):
            self.inline_keyboard = [
                [InlineKeyboardButton(button) for button in row]
                for row in data['inline_keyboard']
            ]