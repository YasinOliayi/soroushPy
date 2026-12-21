class Contact:

    __slots__ = (
        'phone_number',
        'first_name',
        'last_name',
        'user_id',
        'vcard'
    )

    def __init__(self, data: dict):

        self.phone_number: str = data.get('phone_number')
        self.first_name: str = data.get('first_name')
        self.last_name: str = data.get('last_name')
        self.user_id: int = data.get('user_id')
        self.vcard: str = data.get('vcard')