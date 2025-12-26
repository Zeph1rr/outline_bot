import asyncio

from aiogram import Bot, Dispatcher
from loguru import logger

from .bot.middlewares import LoggingMiddleware
from .bot.routers import router
from .config import config
from .logging import setup_logging


async def main() -> None:
    setup_logging()

    logger.info("Bot starting...")

    bot = Bot(
        token=config.bot_token.get_secret_value(),
    )

    dp = Dispatcher()
    dp.include_router(router)
    dp.message.middleware(LoggingMiddleware())
    try:
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot)
    finally:
        logger.info("Bot stoped")


if __name__ == "__main__":
    asyncio.run(main())
