from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import ErrorEvent, Message
from loguru import logger

from ...log_context import request_id_var
from .admin import router as admin_router

router = Router()
router.include_router(admin_router)


@router.message(CommandStart())
async def start_handler(message: Message) -> None:
    await message.answer(
        "👋 Привет!\n\n"
        "Я бот для управления VPN-доступом.\n"
        "Скоро здесь появится выдача ключей и уведомления ⏳"
    )


@router.message(Command("error"))
async def test_error_handler(message: Message) -> None:
    raise RuntimeError("Test error from /error command")


@router.errors()
async def error_handler(event: ErrorEvent):
    logger.exception(
        "Unhandled error while handling update: {}",
        event.exception,
    )
    request_id_var.set(None)
