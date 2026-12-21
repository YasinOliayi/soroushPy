import asyncio

from soroushpy import Client
from soroushpy.models import Update
from soroushpy.conditions import equals, at_state, text
from soroushpy.state_manager import MemoryStorage

app = Client("BOT_TOKEN")
manager = MemoryStorage()


@app.on_update(equals("/cancel"))
async def cancel_handler(update: Update):
    if manager.delete(update.user_id):
        await app.send_message(update.message.chat.id, "The operation was canceled.")
    else:
        await app.send_message(update.message.chat.id, "There is nothing to cancel.")


@app.on_update(equals("/start"))
async def start_handler(update: Update):
    manager.set(update.user_id, "waiting_for_email", ttl=300)
    await app.send_message(
        update.message.chat.id,
        "Please send your email. Send /cancel to stop.",
    )


@app.on_update(at_state(manager, "waiting_for_email") & text)
async def email_handler(update: Update):

    manager.set(update.user_id, "waiting_for_age", data={"email": update.message.text}, ttl=300)
    await app.send_message(update.message.chat.id, "Thanks. Now send your age.")


@app.on_update(at_state(manager, "waiting_for_age") & text)
async def age_handler(update: Update):

    manager.change_data(update.user_id, age=update.message.text)
    info = manager.get_data(update.user_id)
    manager.delete(update.user_id)

    await app.send_message(
        update.message.chat.id,
        f"Your information:\n\nEmail: {info['email']}\nAge: {info['age']}",
    )


asyncio.run(app.run())