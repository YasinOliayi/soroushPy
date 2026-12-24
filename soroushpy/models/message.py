from .chat import Chat
from .user import User
from .MessageEntity import MessageEntity
from .animation import Animation
from .audio import Audio
from .document import Document
from .photosize import PhotoSize
from .videonote import VideoNote
from .voice import Voice 
from .contact import Contact
from.location import Location
from .inlinekeyboardmarkup import InlineKeyboardMarkup
from .video import Video
from .sticker import Sticker


class Message:

    __slots__ = (
        'message_id',
        'author',
        'date',
        'chat',
        'forward_from',
        'forward_from_chat',
        'forward_from_message_id',
        'forward_signature',
        'forward_sender_name',
        'forward_date',
        'reply_to_message',
        'via_bot',
        'edit_date',
        'has_protected_content',
        'media_group_id',
        'text',
        'entities',
        'animation',
        'audio',
        'document',
        'photo',
        'sticker',
        'video',
        'video_note',
        'voice',
        'caption',
        'caption_entities',
        'contact',
        'location',
        'new_chat_title',
        'new_chat_photo',
        'pinned_message',
        'reply_markup'
    )

    def __init__(self, data: dict):

        self.message_id: int = data.get('message_id')

        self.author: User = None
        if data.get('from'):
            self.author = User(data['from'])

        self.chat: Chat = None
        if data.get('chat'):
            self.chat = Chat(data['chat'])


        self.date: int = data.get('date')

        

        self.forward_from: User = None
        if data.get('forward_from'):
            self.forward_from = User(data['forward_from'])

        self.forward_from_chat: Chat = None
        if data.get('forward_from_chat'):
            self.forward_from_chat = Chat(data['forward_from_chat'])

        self.forward_from_message_id: int = data.get('forward_from_message_id')
        self.forward_signature: str = data.get('forward_signature')
        self.forward_sender_name: str = data.get('forward_sender_name')
        self.forward_date: int = data.get('forward_date')

        self.reply_to_message: Message = None
        if data.get('reply_to_message'):
            self.reply_to_message = Message(data['reply_to_message'])

        self.via_bot: User = None
        if data.get('via_bot'):
            self.via_bot = User(data['via_bot'])

        self.edit_date: int = data.get('edit_date')
        self.has_protected_content: bool = data.get('has_protected_content')
        self.media_group_id: str = data.get('media_group_id')
        self.text: str = data.get('text')

        self.entities: list[MessageEntity] = None
        if data.get('entities'):
            self.entities = [MessageEntity(entity) for entity in data['entities']]

        self.animation: Animation = None
        if data.get('animation'):
            self.animation = Animation(data['animation'])

        self.audio: Audio = None
        if data.get('audio'):
            self.audio = Audio(data['audio'])

        self.document: Document = None
        if data.get('document'):
            self.document = Document(data['document'])

        self.photo: list[PhotoSize] = None
        if data.get('photo'):
            self.photo = [PhotoSize(p) for p in data['photo']]

        self.sticker : Sticker = None
        if data.get("sticker"):
            self.sticker = Sticker(data['sticker'])

        self.video: Video = None
        if data.get('video'):
            self.video = Video(data['video'])

        self.video_note: VideoNote = None
        if data.get('video_note'):
            self.video_note = VideoNote(data['video_note'])

        self.voice: Voice = None
        if data.get('voice'):
            self.voice = Voice(data['voice'])

        self.caption: str = data.get('caption')

        self.caption_entities: list[MessageEntity] = None
        if data.get('caption_entities'):
            self.caption_entities = [MessageEntity(entity) for entity in data['caption_entities']]

        self.contact: Contact = None
        if data.get('contact'):
            self.contact = Contact(data['contact'])

        self.location: Location = None
        if data.get('location'):
            self.location = Location(data['location'])

        self.new_chat_title: str = data.get('new_chat_title')

        self.new_chat_photo: list[PhotoSize] = None
        if data.get('new_chat_photo'):
            self.new_chat_photo = [PhotoSize(p) for p in data['new_chat_photo']]

        self.pinned_message: Message = None
        if data.get("pinned_message"):
            self.pinned_message = Message(data["pinned_message"])

        self.reply_markup: InlineKeyboardMarkup = None
        if data.get('reply_markup'):
            self.reply_markup = InlineKeyboardMarkup(data['reply_markup'])
