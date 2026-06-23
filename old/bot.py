import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from dotenv import load_dotenv
import os

#load_dotenv()
#BOT_TOKEN = os.getenv("BOT_TOKEN")
BOT_TOKEN = "8896382753:AAE1GPgD7xUnUA-6SERyx-8jGZbBeGuNtko"

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не найден в .env файле!")

bot = Bot(BOT_TOKEN)

dp = Dispatcher()

@dp.message()
async def hello_handler(message):
    if message.text == 'hi':
        await message.answer("wazzzzaaaaaaap!!!")
    else:
        await message.answer(message.text)
#@dp.message()
#async def echo_handler(message):
#    await message.answer(message.text)

async def main():
    print("Bot starting...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())