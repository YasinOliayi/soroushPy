class WebhookInfo:

    __slots__ = (
        'url',
        'has_custom_certificate',
        'pending_update_count',
        'ip_address',
        'last_error_date',
        'last_error_message',
        'max_connections',
        'allowed_updates'
    )

    def __init__(self, data: dict):

        self.url: str = data.get('url')
        self.has_custom_certificate: bool = data.get('has_custom_certificate')
        self.pending_update_count: int = data.get('pending_update_count')
        self.ip_address: str = data.get('ip_address')
        self.last_error_date: int = data.get('last_error_date')
        self.last_error_message: str = data.get('last_error_message')
        self.max_connections: int = data.get('max_connections')
        self.allowed_updates: list[str] = data.get('allowed_updates')