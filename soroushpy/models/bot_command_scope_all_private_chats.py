class BotCommandScopeAllPrivateChats:
    __slots__ = ("type",)

    def __init__(self) -> None:
        self.type: str = "all_private_chats"

    def to_dict(self) -> dict:
        return {
            "type": self.type,
        }