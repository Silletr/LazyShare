from pyrogram import Client, errors
from pyrogram.enums import ChatType
from dotenv import load_dotenv
import os
import asyncio

load_dotenv()

APP_ID = os.getenv("APP_ID")
API_HASH = os.getenv("API_HASH")

app = Client("user_bot_session", api_id=APP_ID, api_hash=API_HASH)

CHANNEL_ID = "PortMaster RU" 
FRIEND = -1003682212819

async def check_channel(client):
    messages = [msg async for msg in client.get_chat_history(CHANNEL_ID)]
    
    for i, msg in enumerate(messages):
        try:
            await client.forward_messages(
                chat_id=FRIEND,
                from_chat_id=CHANNEL_ID,
                message_ids=msg.id
            )
            print(f"Forwarded {i+1}/{len(messages)} | ID: {msg.id}")
            await asyncio.sleep(1)

        except errors.FloodWait as e:
            print(f"Flood wait: {e.value}s")
            await asyncio.sleep(e.value + 5)
        except Exception as e:
            print(f"Error forwarding {msg.id}: {str(e)}")
            continue

async def main():
    async with app:
        print("--- ALL CHATS ---")
        async for dialog in app.get_dialogs():
            if dialog.chat.type == ChatType.CHANNEL:
                print(f"{dialog.chat.title} ID = {dialog.chat.id}")

        await check_channel(app)

app.run(main())
