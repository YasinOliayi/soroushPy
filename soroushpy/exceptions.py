class BaseError(Exception):
    pass


class APIError(BaseError):

    def __init__(self, error_code: int = None, description: str = None, retry_after : int = None):

        self.error_code = error_code
        self.description = description
        self.retry_after = retry_after

        super().__init__(f"error_code:{error_code}, description:{description}")


class NetworkError(BaseError):

    pass


class RedisError(BaseError):

    pass
