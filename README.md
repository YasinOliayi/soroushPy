# soroushPy

Async Python library for building Soroush Plus bots.

## Features

- Long polling and webhook support
- Composable filters (`equals`, `regex`, `at_state`, ...)
- Built-in state management with in-memory or Redis storage
- Fully typed

## Installation

```bash
pip install soroushpy
```

Requires Python 3.12 or later.

## Quick Start

```python
import asyncio

from soroushpy.bot import Client
from soroushpy.models import Update
from soroushpy.conditions import equals

client = Client("token")


@client.on_update(equals("/start"))
async def start(update: Update):
    await client.send_message(update.message.chat.id, "Hello!")


asyncio.run(client.run())
```

## Links

- [GitHub Repository](https://github.com/YasinOliayi/soroushPy)
- [Pypi Page](https://pypi.org/project/soroushPy/)
- [Documentation](https://yasinoliayi.github.io/soroushPy/)

## License

MIT
