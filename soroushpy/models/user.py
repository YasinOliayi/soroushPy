
class User:

    __slots__ = (
        'id',
        'is_bot',
        'first_name',
        'last_name',
        'username',
        'language_code',
        'can_join_groups',
        'can_read_all_group_messages',
        'supports_inline_queries'
    )

    def __init__(self, data: dict):

        self.id: int = data.get('id')
        self.is_bot: bool = data.get('is_bot')
        self.first_name: str = data.get('first_name')
        self.last_name: str = data.get('last_name')
        self.username: str = data.get('username')
        self.language_code: str = data.get('language_code')
        self.can_join_groups: bool = data.get('can_join_groups')
        self.can_read_all_group_messages: bool = data.get('can_read_all_group_messages')
        self.supports_inline_queries: bool = data.get('supports_inline_queries')

