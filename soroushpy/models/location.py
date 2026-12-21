class Location:

    __slots__ = (
        'latitude',
        'longitude'
    )

    def __init__(self, data: dict):

        self.latitude: float = data.get('latitude')
        self.longitude: float = data.get('longitude')