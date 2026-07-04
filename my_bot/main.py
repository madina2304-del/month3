import asyncio
from aiogram import Bot, Dispatcher
from config import TOKEN
from src.handlers import router

async def main():
    bot = Bot(token=TOKEN)
    dp = Dispatcher()
    
   
    dp.include_router(router)
    
    #
    await bot.delete_webhook(drop_pending_updates=True)
    print("Бот успешно запущен и слушает команды...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
