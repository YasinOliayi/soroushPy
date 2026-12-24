from .chatphoto import ChatPhoto



class Chat:

    __slots__ = (
        'id',
        'type',
        'title',
        'username',
        'first_name',
        'last_name',
        'photo',
        'bio',
        'description',
        'invite_link',
        'pinned_message',
        'permissions',
        'slow_mode_delay',
        'message_auto_delete_time',
        'has_protected_content',
        'sticker_set_name',
        'can_set_sticker_set',
        'linked_chat_id',
        'location',
        'all_members_are_administrators'
    )

    def __init__(self, data: dict):

        self.id: int = data.get('id')
        self.type: str = data.get('type')
        self.title: str = data.get('title')
        self.username: str = data.get('username')
        self.first_name: str = data.get('first_name')
        self.last_name: str = data.get('last_name')

        self.photo: ChatPhoto = None
        if data.get('photo'):
            self.photo = ChatPhoto(data['photo'])

        self.bio: str = data.get('bio')
        self.description: str = data.get('description')
        self.invite_link: str = data.get('invite_link')

        self.pinned_message = None

        if data.get("pinned_message"):
            from .message import Message
            self.pinned_message = Message(data['pinned_message'])

        self.slow_mode_delay: int = data.get('slow_mode_delay')
        self.message_auto_delete_time: int = data.get('message_auto_delete_time')
        self.has_protected_content: bool = data.get('has_protected_content')
        self.sticker_set_name: str = data.get('sticker_set_name')
        self.can_set_sticker_set: bool = data.get('can_set_sticker_set')
        self.linked_chat_id: int = data.get('linked_chat_id')

        self.location = None

        self.all_members_are_administrators: bool = data.get('all_members_are_administrators')