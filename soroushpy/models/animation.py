from .photosize import PhotoSize

class Animation:

    __slots__ = (
        'file_id',
        'file_unique_id',
        'width',
        'height',
        'duration',
        'thumb',
        'file_name',
        'mime_type',
        'file_size'
    )

    def __init__(self, data: dict):

        self.file_id: str = data.get('file_id')
        self.file_unique_id: str = data.get('file_unique_id')
        self.width: int = data.get('width')
        self.height: int = data.get('height')
        self.duration: int = data.get('duration')

        self.thumb: PhotoSize = None
        if data.get('thumb'):
            self.thumb = PhotoSize(data['thumb'])

        self.file_name: str = data.get('file_name')
        self.mime_type: str = data.get('mime_type')
        self.file_size: int = data.get('file_size')