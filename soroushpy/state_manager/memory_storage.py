import time
import threading
from typing import Any


class MemoryStorage:

    def __init__(self) -> None:
        self.storage: dict[str, dict[str, Any]] = {}
        self.cleanup_thread: threading.Thread | None = None
        self._lock = threading.RLock()


    def set(self, key: str, value: Any, ttl: int | None = None, data: dict[str, Any] | None = None) -> bool:
        expire_at = (time.time() + ttl) if ttl is not None else None

        if value is None:
            raise TypeError("'value' must not be None")

        if data is not None and not isinstance(data, dict):
            raise TypeError("'data' must be a dict")

        with self._lock:
            self.storage[key] = {
                "value": value,
                "expire_at": expire_at,
                "data": dict(data) if data else {},
            }

            if self.cleanup_thread is None or not self.cleanup_thread.is_alive():
                self.cleanup_thread = threading.Thread(
                    target=self._cleanup,
                    daemon=True
                )
                self.cleanup_thread.start()

        return True


    def get(self, key: str) -> Any | None:
        with self._lock:
            data = self.storage.get(key)

            if data is None:
                return None

            if data["expire_at"] is not None and time.time() >= data["expire_at"]:
                del self.storage[key]
                return None

            return data["value"]


    def get_data(self, key: str) -> dict[str, Any]:
        with self._lock:
            if not self.exists(key):
                return {}
            return self.storage[key]["data"]


    def change_data(self, key: str, **fields: Any) -> bool:
        with self._lock:
            if not self.exists(key):
                return False
            self.storage[key]["data"].update(fields)
            return True


    def delete_data(self, key: str, *fields: str) -> int:
        with self._lock:
            if not self.exists(key):
                return 0

            data = self.storage[key]["data"]
            removed = 0
            for field in fields:
                if field in data:
                    del data[field]
                    removed += 1
            return removed


    def clear_data(self, key: str) -> bool:
        with self._lock:
            if not self.exists(key):
                return False
            self.storage[key]["data"].clear()
            return True


    def delete(self, key: str) -> bool:
        with self._lock:
            if not self.exists(key):
                return False
            del self.storage[key]
            return True


    def exists(self, key: str) -> bool:
        return True if self.get(key) is not None else False


    def update(self, key: str, new_value: Any) -> bool:
        with self._lock:
            data = self.storage.get(key)

            if data is None:
                return False

            if data["expire_at"] is not None and time.time() >= data["expire_at"]:
                del self.storage[key]
                return False

            self.storage[key]["value"] = new_value
            return True


    def expire(self, key: str, ttl: int) -> bool:
        with self._lock:
            if self.exists(key):
                self.storage[key]["expire_at"] = time.time() + ttl
                return True

            return False


    def persist(self, key: str) -> bool:
        with self._lock:
            if not self.exists(key):
                return False

            if self.storage[key]["expire_at"] is None:
                return False

            self.storage[key]["expire_at"] = None
            return True


    def get_ttl(self, key: str) -> int:
        with self._lock:
            data = self.storage.get(key)

            if data is None:
                return -2

            if data["expire_at"] is None:
                return -1

            expire = data["expire_at"] - time.time()

            if expire <= 0:
                return -2

            return int(expire)


    def _cleanup(self) -> None:

        while True:
            now = time.time()

            with self._lock:
                expired_keys = [
                    key for key, data in self.storage.items()
                    if data["expire_at"] is not None
                    and now >= data["expire_at"]
                ]

                for key in expired_keys:
                    self.storage.pop(key, None)

            time.sleep(180)