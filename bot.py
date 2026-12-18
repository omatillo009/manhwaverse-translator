import os
import asyncio
import logging

from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import CommandStart

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = 8372715909

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


def is_admin(message: Message):
    return message.from_user.id == ADMIN_ID


@dp.message(CommandStart())
async def start(message: Message):
    if not is_admin(message):
        await message.answer("Bu bot faqat administratorlar uchun.")
        return

    await message.answer(
        "👋 ManhwaVerse Translator botiga xush kelibsiz!\n\n"
        "Matn yoki rasm yuborishingiz mumkin.\n"
        "Tarjima tizimi keyingi bosqichda ulanadi."
    )


@dp.message(F.text)
async def text_handler(message: Message):
    if not is_admin(message):
        return

    await message.answer(
        "Matn qabul qilindi. Tarjima tizimi hali ulanmagan."
    )


@dp.message(F.photo)
async def photo_handler(message: Message):
    if not is_admin(message):
        return

    await message.answer(
        "Rasm qabul qilindi. OCR va tarjima tizimi keyingi bosqichda ulanadi."
    )


async def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN topilmadi!")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
