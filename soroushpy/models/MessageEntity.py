import json

from .user import User


class MessageEntity:

    __slots__ = (
        'type',
        'offset',
        'length',
        'url',
        'user',
        'language'
    )

    def __init__(self, data: dict):

        self.type: str = data.get('type')
        self.offset: int = data.get('offset')
        self.length: int = data.get('length')
        self.url: str = data.get('url')

        self.user: User = None
        if data.get('user'):
            self.user = User(data['user'])

        self.language: str = data.get('language')

    def to_dict(self) -> dict:

        return {
            'type': self.type,
            'offset': self.offset,
            'length': self.length,
            'url': self.url,
            'user': self.user.to_dict() if self.user else None,
            'language': self.language
        }

    def to_json(self) -> str:

        return json.dumps(self.to_dict(), ensure_ascii=False)