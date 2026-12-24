class BotCommandScopeDefault:
    __slots__ = ("type",)

    def __init__(self) -> None:
        self.type: str = "default"

    def to_dict(self) -> dict:
        return {
            "type": self.type,
        }