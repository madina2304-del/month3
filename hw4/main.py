import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from src.handiers import router
from db.questions import init_db


logging.basicConfig(level=logging.INFO)

async def main():
    init_db()

  
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
  
    dp.include_router(router)

    logging.info("Quiz Bot успешно запущен!")
    
  
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен.")