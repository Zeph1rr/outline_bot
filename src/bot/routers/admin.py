from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from ..middlewares import AdminMiddleware

router = Router()
router.message.middleware(AdminMiddleware())


@router.message(Command("admin_test"))
async def admin_test(message: Message):
    await message.answer("✅ Привет, админ! Эта команда только для админов.")


@router.message(Command("stats"))
async def admin_stats(message: Message):
    # пример статистики
    await message.answer("📊 Здесь будут статистические данные бота")
