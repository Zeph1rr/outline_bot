import time
import uuid
from typing import Any, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import Message
from loguru import logger

from ...log_context import request_id_var


class LoggingMiddleware(BaseMiddleware):
    async def __call__(self, handler: Callable, event: Any, data: Dict[str, Any]):
        request_id = uuid.uuid4().hex[:8]
        token = request_id_var.set(request_id)  # сохраняем в contextvar

        start_time = time.perf_counter()

        if isinstance(event, Message):
            logger.debug(
                "Request received | user_id={} | text={!r}",
                event.from_user.id,
                event.text,
            )

        try:
            result = await handler(event, data)

            elapsed_ms = (time.perf_counter() - start_time) * 1000
            if isinstance(event, Message):
                logger.debug(
                    "Request handled successfully | {:.2f} ms",
                    elapsed_ms,
                )
            request_id_var.reset(token)
            return result

        except Exception:
            elapsed_ms = (time.perf_counter() - start_time) * 1000
            if isinstance(event, Message):
                logger.error(
                    "Request failed | {:.2f} ms",
                    elapsed_ms,
                )
            raise
