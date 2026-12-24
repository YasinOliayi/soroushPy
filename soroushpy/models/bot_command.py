class BotCommand:
    __slots__ = (
        "command",
        "description",
    )

    def __init__(
        self,
        command: str,
        description: str,
    ) -> None:
        
        self.command: str = command
        self.description: str = description

    def to_dict(self) -> dict:
        return {
            "command": self.command,
            "description": self.description,
        }