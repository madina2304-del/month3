import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from src.handlers import router
from db.database import init_db

async def main():
    logging.basicConfig(level=logging.INFO)
    init_db() 
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)
    
    print("Бот успешно запущен и готов к сдаче!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())