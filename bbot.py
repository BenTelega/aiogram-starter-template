import asyncio
import os
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message

TOKEN = "6758464625:AAH7Zy9uaYyMhtAcEpUzm_KMweNV1ANHHx8"  # или просто впишите токен сюда: "123456:ABC..."
bot = Bot(token=TOKEN)
dp = Dispatcher()


# Ловим команду /start
@dp.message(F.text == "/start")
async def cmd_start(message: Message):
    await message.answer("Привет! Я бизнес-бот 🤖. Напишите что-нибудь, и я отвечу.")

@dp.business_message(F.text)
async def send_b_m(message: Message) -> None:
    await message.answer(text="ок")


async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
