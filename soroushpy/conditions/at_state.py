import inspect

from .filter import Filter
from ..models import Update
from ..state_manager import MemoryStorage, RedisStorage


def at_state(manager: MemoryStorage | RedisStorage, state: str | None = None):

    async def check(update: Update) -> bool:

        if update.user_id is None:
            return False

        current = manager.get(update.user_id)

        if inspect.isawaitable(current):
            current = await current

        if state is None:
            return current is not None

        return current == state

    return Filter(check)