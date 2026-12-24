from .photosize import PhotoSize

class VideoNote:

    __slots__ = (
        'file_id',
        'file_unique_id',
        'length',
        'duration',
        'thumb',
        'file_size'
    )

    def __init__(self, data: dict):

        self.file_id: str = data.get('file_id')
        self.file_unique_id: str = data.get('file_unique_id')
        self.length: int = data.get('length')
        self.duration: int = data.get('duration')

        self.thumb: PhotoSize = None
        if data.get('thumb'):
            self.thumb = PhotoSize(data['thumb'])

        self.file_size: int = data.get('file_size')