from typing import Any, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import Message
from loguru import logger

from ...config import config
from ..errors import RequestError


class AdminMiddleware(BaseMiddleware):
    async def __call__(self, handler: Callable, event: Any, data: Dict[str, Any]):
        # Проверяем, что это Message
        if isinstance(event, Message):
            user_id = event.from_user.id
            if user_id not in config.admin_ids:
                logger.debug(
                    "User {} tried to access admin command",
                    user_id,
                )
                raise RequestError("Don't have permission for admin commands!")
        return await handler(event, data)
