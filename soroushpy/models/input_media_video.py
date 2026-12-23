import json
from typing import List, Optional
from .MessageEntity import MessageEntity


class InputMediaVideo:
    __slots__ = (
        "type",
        "media",
        "caption",
        "parse_mode",
        "caption_entities",
        "width",
        "height",
        "duration",
        "supports_streaming",
        "is_local_file",
    )

    def __init__(
        self,
        media: str,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        caption_entities: Optional[List[MessageEntity]] = None,
        width: Optional[int] = None,
        height: Optional[int] = None,
        duration: Optional[int] = None,
        supports_streaming: Optional[bool] = None,
        is_local_file: bool = False,
    ) -> None:
        
        self.type: str = "video"
        self.media: str = media
        self.caption: Optional[str] = caption
        self.parse_mode: Optional[str] = parse_mode
        self.caption_entities: Optional[List[MessageEntity]] = caption_entities
        self.width: Optional[int] = width
        self.height: Optional[int] = height
        self.duration: Optional[int] = duration
        self.supports_streaming: Optional[bool] = supports_streaming
        self.is_local_file: bool = is_local_file

    def to_dict(self) -> dict:
        payload = {
            "type": self.type,
            "media": self.media,
        }

        if self.caption is not None:
            payload["caption"] = self.caption
        if self.parse_mode is not None:
            payload["parse_mode"] = self.parse_mode
        if self.caption_entities is not None:
            payload["caption_entities"] = json.dumps(
                [entity.to_dict() for entity in self.caption_entities]
            )
        if self.width is not None:
            payload["width"] = self.width
        if self.height is not None:
            payload["height"] = self.height
        if self.duration is not None:
            payload["duration"] = self.duration
        if self.supports_streaming is not None:
            payload["supports_streaming"] = self.supports_streaming

        return payload