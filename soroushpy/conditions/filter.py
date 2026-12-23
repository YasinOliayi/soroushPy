import inspect

_UNSET = object()


class Filter:

    def __init__(self, func):
        self.func = func

    def __call__(self, update=_UNSET):

        if update is _UNSET:
            return self

        return self._run(update)

    async def _run(self, update):

        result = self.func(update)

        if inspect.isawaitable(result):
            result = await result

        return result

    def __and__(self, other):

        async def check(update):
            return await self(update) and await other(update)

        return Filter(check)

    def __or__(self, other):

        async def check(update):
            return await self(update) or await other(update)

        return Filter(check)

    def __invert__(self):

        async def check(update):
            return not await self(update)

        return Filter(check)