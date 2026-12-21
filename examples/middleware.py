from soroushpy import Client
from soroushpy.models import Update
from soroushpy.conditions import text
import asyncio

app = Client("BOT_TOKEN")

@app.middleware
async def middleware1(update : Update, call_next):

    print("1")
    await call_next()
    print("2")


@app.middleware
async def middleware2(update : Update, call_next):

    print("3")
    await call_next()
    print("4")
    

@app.on_update(text)
async def main(update : Update):

    await app.send_message(update.message.chat.id, 
                           update.message.text, 
                           reply_to_message_id = update.message.message_id)


asyncio.run(app.run())
