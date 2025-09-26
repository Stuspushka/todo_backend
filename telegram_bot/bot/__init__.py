from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.redis import RedisStorage
import os
import asyncio

from .handlers import router

bot = Bot(token=os.getenv('TELEGRAM_BOT_TOKEN'))
storage = RedisStorage.from_url(os.getenv('REDIS_URL'))
dp = Dispatcher(storage=storage)

dp.include_router(router)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
