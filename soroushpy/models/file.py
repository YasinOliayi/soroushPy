from typing import Optional


class File:
    __slots__ = (
        'file_id',
        'file_unique_id',
        'file_size',
        'file_path',
    )

    def __init__(self, data: dict):
    

        self.file_id: str = data.get('file_id')
        self.file_unique_id: str = data.get('file_unique_id')
        self.file_size: int = data.get('file_size')
        self.file_path: str = data.get('file_path')

    def get_download_url(
        self,
        token: str,
        base_file_url: str = "https://api.splus.ir/file/bot",
    ) -> Optional[str]:

        
        if not self.file_path:
            return None
        
        return f"{base_file_url}{token}/{self.file_path}"