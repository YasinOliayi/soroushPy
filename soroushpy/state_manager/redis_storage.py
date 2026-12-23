import redis.asyncio as redis
from redis.exceptions import RedisError as LibRedisError

from ..exceptions import RedisError

Value = str | int | float


class RedisStorage:

    def __init__(self, url: str):
        try:
            self.storage = redis.from_url(
                url,
                decode_responses=True,
                socket_timeout=5,
                socket_connect_timeout=2,
            )
        except (ValueError, LibRedisError) as e:
            raise RedisError(f"Invalid Redis URL or configuration: {e}") from e

    async def ping(self) -> bool:
        try:
            return bool(await self.storage.ping())
        except (LibRedisError, OSError):
            return False

    async def set(self, key: str, value: Value, ttl: int | None = None) -> bool:
        try:
            return bool(await self.storage.set(key, value, ex=ttl))
        except LibRedisError as e:
            raise RedisError(f"set failed for key '{key}': {e}") from e

    async def get(self, key: str) -> str | None:
        try:
            return await self.storage.get(key)
        except LibRedisError as e:
            raise RedisError(f"get failed for key '{key}': {e}") from e

    async def delete(self, key: str) -> bool:
        try:
            return bool(await self.storage.delete(key))
        except LibRedisError as e:
            raise RedisError(f"delete failed for key '{key}': {e}") from e

    async def exists(self, key: str) -> bool:
        try:
            return bool(await self.storage.exists(key))
        except LibRedisError as e:
            raise RedisError(f"exists failed for key '{key}': {e}") from e

    async def update(self, key: str, new_value: Value) -> bool:
        try:
            return bool(await self.storage.set(key, new_value, keepttl=True, xx=True))
        except LibRedisError as e:
            raise RedisError(f"update failed for key '{key}': {e}") from e

    async def expire(self, key: str, ttl: int) -> bool:
        try:
            return bool(await self.storage.expire(key, ttl))
        except LibRedisError as e:
            raise RedisError(f"expire failed for key '{key}': {e}") from e

    async def persist(self, key: str) -> bool:
        try:
            return bool(await self.storage.persist(key))
        except LibRedisError as e:
            raise RedisError(f"persist failed for key '{key}': {e}") from e

    async def get_ttl(self, key: str) -> int:
        try:
            return await self.storage.ttl(key)
        except LibRedisError as e:
            raise RedisError(f"get_ttl failed for key '{key}': {e}") from e

    async def hset(self, key: str, field: str, value: Value) -> bool:
        try:
            await self.storage.hset(key, field, value)
            return True
        except LibRedisError as e:
            raise RedisError(f"hset failed for key '{key}': {e}") from e

    async def hset_many(self, key: str, mapping: dict[str, Value]) -> bool:
        try:
            await self.storage.hset(key, mapping=mapping)
            return True
        except LibRedisError as e:
            raise RedisError(f"hset_many failed for key '{key}': {e}") from e

    async def hget(self, key: str, field: str) -> str | None:
        try:
            return await self.storage.hget(key, field)
        except LibRedisError as e:
            raise RedisError(f"hget failed for key '{key}': {e}") from e

    async def hgetall(self, key: str) -> dict[str, str]:
        try:
            return await self.storage.hgetall(key)
        except LibRedisError as e:
            raise RedisError(f"hgetall failed for key '{key}': {e}") from e

    async def hdel(self, key: str, *fields: str) -> int:
        try:
            return await self.storage.hdel(key, *fields)
        except LibRedisError as e:
            raise RedisError(f"hdel failed for key '{key}': {e}") from e

    async def hexists(self, key: str, field: str) -> bool:
        try:
            return bool(await self.storage.hexists(key, field))
        except LibRedisError as e:
            raise RedisError(f"hexists failed for key '{key}': {e}") from e

    async def hkeys(self, key: str) -> list[str]:
        try:
            return await self.storage.hkeys(key)
        except LibRedisError as e:
            raise RedisError(f"hkeys failed for key '{key}': {e}") from e

    async def hlen(self, key: str) -> int:
        try:
            return await self.storage.hlen(key)
        except LibRedisError as e:
            raise RedisError(f"hlen failed for key '{key}': {e}") from e

    async def close(self) -> None:
        try:
            await self.storage.aclose()
        except LibRedisError as e:
            raise RedisError(f"close failed: {e}") from e