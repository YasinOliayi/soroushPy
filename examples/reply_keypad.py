import asyncio


from soroushpy import Client
from soroushpy.keyboards import Keypad, KeypadRow, Button
from soroushpy.models import Update
from soroushpy.conditions import equals

app = Client("BOT_TOKEN")

keypad = Keypad(
    [
        KeypadRow(
            [
                Button("Hello"),
                Button("Help"),
            ]
        ),
        KeypadRow(
            [
                Button("Send my phone", request_contact=True),
            ]
        ),
    ],
    resize = True
)


@app.on_update(equals("/start"))
async def start_handler(update: Update):
    await app.send_message(update.message.chat.id, "Choose:", reply_markup=keypad)


@app.on_update(equals("Hello"))
async def hello_handler(update: Update):
    await app.send_message(update.message.chat.id, "Hi!")


@app.on_update(equals("Help"))
async def help_handler(update: Update):
    await app.send_message(update.message.chat.id, "This is a reply keyboard example.")


asyncio.run(app.run())