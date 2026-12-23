class PhotoSize:

    __slots__ = (
        'file_id',
        'file_unique_id',
        'width',
        'height',
        'file_size'
    )

    def __init__(self, data: dict):

        self.file_id: str = data.get('file_id')
        self.file_unique_id: str = data.get('file_unique_id')
        self.width: int = data.get('width')
        self.height: int = data.get('height')
        self.file_size: int = data.get('file_size')