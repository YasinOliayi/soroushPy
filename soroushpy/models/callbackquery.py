from .user import User
from .message import Message


class CallbackQuery:

    __slots__ = (
        'id',
        'author',
        'message',
        'data'
    )

    def __init__(self, data: dict):

        self.id: str = data.get('id')
        self.author: User = User(data['from']) if data.get('from') else None

        self.message: Message = None
        if data.get('message'):
            self.message = Message(data['message'])

        self.data: str = data.get('data')