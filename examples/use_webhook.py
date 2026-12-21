# pip install soroushpy[webhook]

import asyncio

from soroushpy import Client
from soroushpy.models import Update
from soroushpy.conditions import text
from soroushpy.exceptions import APIError


WEBHOOK_URL = "https://your-domain.com/webhook"

app = Client("BOT_TOKEN", use_webhook=True)


@app.on_update(text)
async def hello_handler(update: Update):
    await app.send_message(
        update.message.chat.id,
        "Hello!",
        reply_to_message_id=update.message.message_id
    )


async def main():
    try:
        await app.set_webhook(WEBHOOK_URL)

    except APIError as e:
        print(f"Failed to set webhook: {e}")
        return

    await app.run(
        webhook_path="/webhook",
        webhook_port=8000,
        webhook_host="0.0.0.0"
    )


asyncio.run(main())


#Replace `https://your-domain.com/webhook` with your public HTTPS webhook URL.