class ChatPhoto:

    __slots__ = (
        'small_file_id',
        'small_file_unique_id',
        'big_file_id',
        'big_file_unique_id'
    )

    def __init__(self, data: dict):

        self.small_file_id: str = data.get('small_file_id')
        self.small_file_unique_id: str = data.get('small_file_unique_id')
        self.big_file_id: str = data.get('big_file_id')
        self.big_file_unique_id: str = data.get('big_file_unique_id')