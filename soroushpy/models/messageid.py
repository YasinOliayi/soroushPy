class MessageId:

    __slots__ = (
        'message_id',
    )

    def __init__(self, data: dict):

        self.message_id: int = data.get('message_id')