import asyncio
from soroushpy import Client
from soroushpy.keyboards import InlineKeypad, InlineRow, InlineButton
from soroushpy.models import Update
from soroushpy.conditions import equals, callback_query

app = Client("BOT_TOKEN")

keypad = InlineKeypad(
    [
        InlineRow(
            [
                InlineButton("Hello", callback_data="hello"),
                InlineButton("Website", url="https://www.google.com"),
            ]
        )
    ]
)


@app.on_update(equals("/start"))
async def start_handler(update: Update):
    await app.send_message(update.message.chat.id, "Choose:", reply_markup=keypad)


@app.on_update(callback_query("hello"))
async def hello_handler(update: Update):
    cb = update.callback_query
    await app.answer_callback_query(cb.id, text="Hi!")
    await app.edit_message_text(cb.message.chat.id, cb.message.message_id, "You clicked Hello")


asyncio.run(app.run())