from typing import Union

class BotCommandScopeChat:
    __slots__ = (
        "type",
        "chat_id",
    )

    def __init__(
        self,
        chat_id: Union[int, str],
    ) -> None:
        
        self.type: str = "chat"
        self.chat_id: Union[int, str] = chat_id

    def to_dict(self) -> dict:
        return {
            "type": self.type,
            "chat_id": self.chat_id,
        }