from aiogram import Router, F, html, Bot, types
from aiogram.types import Message


router = Router(name=__name__)


@router.business_message(F.text)
async def send_b_m(message: Message) -> None:
    await message.answer(text="ок")