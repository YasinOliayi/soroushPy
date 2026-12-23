from .message import Message
from .callbackquery import CallbackQuery

class Update:

    __slots__ = (
        'update_id',
        'message',
        'edited_message',
        'callback_query'
    )

    def __init__(self, data: dict):

        self.update_id: int = data.get('update_id')

        self.message: Message = None
        if data.get('message'):
            self.message = Message(data['message'])

        self.edited_message: Message = None
        if data.get('edited_message'):
            self.edited_message = Message(data['edited_message'])

        self.callback_query: CallbackQuery = None
        if data.get('callback_query'):
            self.callback_query = CallbackQuery(data['callback_query'])

    @property
    def chat_type(self):

        chat = None

        if self.message and self.message.chat :

            chat = self.message.chat

        elif self.edited_message and self.edited_message.chat:

            chat = self.edited_message.chat

        elif (self.callback_query and
              self.callback_query.message and
              self.callback_query.message.chat):

            chat = self.callback_query.message.chat

        return chat.type if chat else None


    @property
    def user_id(self):

        user = None

        if self.message and self.message.author:
            user = self.message.author

        elif self.edited_message and self.edited_message.author:
            user = self.edited_message.author

        elif self.callback_query and self.callback_query.author:
            user = self.callback_query.author

        return user.id if user else None


    @property
    def chat_id(self):

        chat = None

        if self.message and self.message.chat:
            chat = self.message.chat

        elif self.edited_message and self.edited_message.chat:
            chat = self.edited_message.chat

        elif (self.callback_query and
            self.callback_query.message and
            self.callback_query.message.chat):
            chat = self.callback_query.message.chat

        return chat.id if chat else None