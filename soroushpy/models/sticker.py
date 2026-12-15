from .MaskPosition import MaskPosition
from .photosize import PhotoSize

class Sticker:

    __slots__ = (
        'file_id',
        'file_unique_id',
        'width',
        'height',
        'is_animated',
        'is_video',
        'thumb',
        'emoji',
        'set_name',
        'mask_position',
        'file_size'
    )

    def __init__(self, data: dict):

        self.file_id: str = data.get('file_id')
        self.file_unique_id: str = data.get('file_unique_id')
        self.width: int = data.get('width')
        self.height: int = data.get('height')
        self.is_animated: bool = data.get('is_animated')
        self.is_video: bool = data.get('is_video')

        self.thumb: PhotoSize = None
        if data.get('thumb'):
            self.thumb = PhotoSize(data['thumb'])

        self.emoji: str = data.get('emoji')
        self.set_name: str = data.get('set_name')

        self.mask_position: MaskPosition = None
        if data.get('mask_position'):
            self.mask_position = MaskPosition(data['mask_position'])

        self.file_size: int = data.get('file_size')