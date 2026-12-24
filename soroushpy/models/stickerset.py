from .sticker import Sticker
from .photosize import PhotoSize


from typing import List, Optional


class StickerSet:

    __slots__ = (
        'name',
        'title',
        'stickers',
        'thumb',
    )

    def __init__(self, data: dict = None):
        data = data or {}

        self.name: str = data.get('name')
        self.title: str = data.get('title')
        self.stickers: List[Sticker] = [
            Sticker(item) for item in data.get('stickers', [])
        ]
        self.thumb: Optional[PhotoSize] = (
            PhotoSize(data['thumb']) if data.get('thumb') is not None else None
        )