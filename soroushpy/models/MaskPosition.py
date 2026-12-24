class MaskPosition:

    __slots__ = (
        'point',
        'x_shift',
        'y_shift',
        'scale'
    )

    def __init__(self, data: dict):

        self.point: str = data.get('point')
        self.x_shift: float = data.get('x_shift')
        self.y_shift: float = data.get('y_shift')
        self.scale: float = data.get('scale')