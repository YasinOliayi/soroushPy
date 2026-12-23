from .photosize import PhotoSize

class Audio:

    __slots__ = (
        'file_id',
        'file_unique_id',
        'duration',
        'performer',
        'title',
        'file_name',
        'mime_type',
        'file_size',
        'thumb'
    )

    def __init__(self, data: dict):

        self.file_id: str = data.get('file_id')
        self.file_unique_id: str = data.get('file_unique_id')
        self.duration: int = data.get('duration')
        self.performer: str = data.get('performer')
        self.title: str = data.get('title')
        self.file_name: str = data.get('file_name')
        self.mime_type: str = data.get('mime_type')
        self.file_size: int = data.get('file_size')

        self.thumb: PhotoSize = None
        if data.get('thumb'):
            self.thumb = PhotoSize(data['thumb'])