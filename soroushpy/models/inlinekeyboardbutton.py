class InlineKeyboardButton:

    __slots__ = (
        'text',
        'url',
        'callback_data'
    )

    def __init__(self, data: dict):

        self.text: str = data.get('text')
        self.url: str = data.get('url')
        self.callback_data: str = data.get('callback_data')