import json
from typing import List, Optional
from .MessageEntity import MessageEntity


class InputMediaDocument:
    __slots__ = (
        "type",
        "media",
        "caption",
        "parse_mode",
        "caption_entities",
        "disable_content_type_detection",
        "is_local_file",
    )

    def __init__(
        self,
        media: str,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        caption_entities: Optional[List[MessageEntity]] = None,
        disable_content_type_detection: Optional[bool] = None,
        is_local_file: bool = False,
    ) -> None:
        
        self.type: str = "document"
        self.media: str = media
        self.caption: Optional[str] = caption
        self.parse_mode: Optional[str] = parse_mode
        self.caption_entities: Optional[List[MessageEntity]] = caption_entities
        self.disable_content_type_detection: Optional[bool] = disable_content_type_detection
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
        if self.disable_content_type_detection is not None:
            payload["disable_content_type_detection"] = self.disable_content_type_detection

        return payload