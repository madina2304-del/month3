import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import CommandStart, Command 

BOT_TOKEN = "8889369422:AAH7JTLJXjP2ACupzeOXO3rE7cI66VCHQsg"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()            #обработчик входящих обнавлений


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привет, {message.from_user.first_name}! Я твой первый бот.")
    
    print(f'Пользователь {message.from_user.full_name}!')


@dp.message(Command('help'))
async def cmd_help(message: Message):
    await message.answer(
        "/start - привет \n"
        "/help -  список команд \n"
        "/about - информация о боте"
    )


@dp.message(Command('about'))
async def cmd_about(message: Message):
    await message.answer(
        'Это мой первый бот, созданный на Python с использованием библиотеки aiogram.'
    )


@dp.message(F.text == "пока")
async def bye(message: Message):
    await message.answer('пока мой создатель')



@dp.message()
async def echo(message: Message):
    await message.answer(f"Ты написал {message.text}")


async def main():
    await dp.start_polling(bot)           #отправляет запросы на тг_сервер 

if __name__  == "__main__":
    asyncio.run(main())   