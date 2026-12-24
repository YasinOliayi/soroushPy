from time import monotonic, sleep
import threading
from typing import Any, Union
import copy

class MemoryStorage:

    def __init__(self) -> None:
        self._storage: dict[str, dict[str, Any]] = {}
        self._cleanup_thread: threading.Thread | None = None
        self._lock = threading.Lock()



    def _get_entry_unlocked(self, key: str) -> dict[str, Any] | None:
        entry = self._storage.get(key)
        if entry is None:
            return None
        if entry["expire_at"] is not None and monotonic() >= entry["expire_at"]:
            del self._storage[key]
            return None
        return entry


    def set(self, key: str, value: str, ttl: int | None = None, data: dict[str, Any] | None = None) -> bool:

        if ttl is not None and ttl <= 0:
            raise ValueError("'ttl' must be a positive integer")

        expire_at = (monotonic() + ttl) if ttl is not None else None

        copyed_data = copy.deepcopy(data) if data is not None else {}

        with self._lock:
            self._storage[key] = {
                "value": value,
                "expire_at": expire_at,
                "data": copyed_data ,
            }

            if self._cleanup_thread is None or not self._cleanup_thread.is_alive():
                self._cleanup_thread = threading.Thread(
                    target=self._cleanup,
                    daemon=True
                )
                self._cleanup_thread.start()

        return True


    def get(self, key: str) -> str | None:

        with self._lock:
            entry = self._get_entry_unlocked(key)
            return entry["value"] if entry is not None else None



    def get_data(self, key: str) -> Union[dict[str, Any], None]:

        with self._lock:
     
            entry = self._get_entry_unlocked(key)

            if entry is None:
                return None

            return copy.deepcopy(entry["data"])


    def change_data(self, key: str, **fields: Any) -> bool:

        

        with self._lock:
            if self._get_entry_unlocked(key) is None:
                return False
            new_fields = copy.deepcopy(fields)
            self._storage[key]["data"].update(new_fields)
            return True


    def delete_data(self, key: str, *fields: str) -> Union[int, None]:
        with self._lock:
            if self._get_entry_unlocked(key) is None:
                return None

            data = self._storage[key]["data"]
            removed = 0
            for field in fields:
                if field in data:
                    del data[field]
                    removed += 1
            return removed


    def clear_data(self, key: str) -> bool:
        with self._lock:
            if self._get_entry_unlocked(key) is None:
                return False
            self._storage[key]["data"].clear()
            return True


    def delete(self, key: str) -> bool:
        with self._lock:
            if self._get_entry_unlocked(key) is None:
                return False
            del self._storage[key]
            return True


    def exists(self, key: str) -> bool:

       with self._lock:
            return True if self._get_entry_unlocked(key) is not None else False


    def update(self, key: str, new_value: str) -> bool:
        
        with self._lock:

            if self._get_entry_unlocked(key) is None:
                return False

            self._storage[key]["value"] = new_value
            return True


    def expire(self, key: str, ttl: int) -> bool:

        if ttl <= 0:
            raise ValueError("'ttl' must be a positive integer")
        
        with self._lock:
            if self._get_entry_unlocked(key) is not None:
                self._storage[key]["expire_at"] = monotonic() + ttl
                return True

            return False


    def persist(self, key: str) -> bool:
        with self._lock:
            if self._get_entry_unlocked(key) is None:
                return False

            if self._storage[key]["expire_at"] is None:
                return False

            self._storage[key]["expire_at"] = None
            return True


    def get_ttl(self, key: str) -> int:

        with self._lock:

            data = self._get_entry_unlocked(key)

            if data is None:

                return -2

            if data["expire_at"] is None:
                return -1


            expire = data["expire_at"] - monotonic()

            

            return int(expire)


    def _cleanup(self) -> None:

        while True:
            now = monotonic()

            with self._lock:
                expired_keys = [
                    key for key, data in self._storage.items()
                    if data["expire_at"] is not None
                    and now >= data["expire_at"]
                ]

                for key in expired_keys:
                    self._storage.pop(key, None)

            sleep(300)