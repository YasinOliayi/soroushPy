class Voice:

    __slots__ = (
        'file_id',
        'file_unique_id',
        'duration',
        'mime_type',
        'file_size'
    )

    def __init__(self, data: dict):

        self.file_id: str = data.get('file_id')
        self.file_unique_id: str = data.get('file_unique_id')
        self.duration: int = data.get('duration')
        self.mime_type: str = data.get('mime_type')
        self.file_size: int = data.get('file_size')