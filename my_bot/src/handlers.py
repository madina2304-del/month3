from aiogram import Router, F, types
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from src.keyboards import keyboard_main, inline

router = Router()


users_data = {}


class RegistrationStates(StatesGroup):
    name = State()
    age = State()


@router.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        f"Привет, {message.from_user.first_name}! Добро пожаловать.\n"
        f"Нажми на кнопку ниже, чтобы зарегистрироваться.",
        reply_markup=keyboard_main
    )


@router.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer(
        "Список доступных команд:\n"
        "/start — Приветствие и кнопка регистрации\n"
        "/help — Список команд\n"
        "/profile — Посмотреть свои данные"
    )


@router.message(Command("profile"))
async def cmd_profile(message: types.Message):
    user_id = message.from_user.id
    if user_id in users_data:
        data = users_data[user_id]
        await message.answer(f"📋 Ваш профиль:\nИмя — {data['name']}\nВозраст — {data['age']}")
    else:
        await message.answer("Вы ещё не зарегистрированы! Напишите /start или нажмите 'Зарегистрироваться'.")


@router.message(F.text == "Зарегистрироваться")
async def start_registration(message: types.Message, state: FSMContext):
    await state.set_state(RegistrationStates.name)
    await message.answer("Шаг 1: Введите ваше имя:", reply_markup=types.ReplyKeyboardRemove()) # убираем кнопку старта


@router.message(RegistrationStates.name)
async def process_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text) # Сохраняем имя
    await state.set_state(RegistrationStates.age) # Переключаем на возраст
    await message.answer("Шаг 2: Введите ваш возраст (только число):")


@router.message(RegistrationStates.age)
async def process_age(message: types.Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Ошибка! Возраст должен быть числом. Попробуйте ещё раз:")
        return 

    await state.update_data(age=int(message.text))
    
   
    data = await state.get_data()
    await message.answer(
        f"Ваши данные:\n"
        f"Имя — {data['name']}\n"
        f"Возраст — {data['age']}\n\n"
        f"Всё верно?",
        reply_markup=inline
    )


@router.callback_query(F.data == "confirm")
async def process_confirm(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    
   
    users_data[callback.from_user.id] = {
        "name": data["name"],
        "age": data["age"]
    }
    
    await callback.answer("Успешно!") 
    await callback.message.answer("Регистрация завершена! 🎉 Теперь вам доступна команда /profile")
    await state.clear() 


@router.callback_query(F.data == "restart")
async def process_restart(callback: types.CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_state(RegistrationStates.name) 
    await callback.message.answer("Хорошо, давай сначала.\nШаг 1: Введите ваше имя:")
   