from aiogram import Router, F, types
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from src.keyboards import keyboard_main, inline, kb_languages, kb_help_inline

router = Router()
users_data = {}


class RegistrationStates(StatesGroup):
    name = State()
    age = State()


@router.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(f"Привет! Нажми на кнопку ниже для регистрации.", reply_markup=keyboard_main)


@router.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer("Полезные ссылки для обучения и начало курса:", reply_markup=kb_help_inline)


@router.callback_query(F.data == "start_learning")
async def process_start_learning(callback: types.CallbackQuery):
    await callback.answer("Начинаем обучение! Удачи! 📚", show_alert=True)


@router.message(Command("profile"))
async def cmd_profile(message: types.Message):
    user_id = message.from_user.id
    if user_id in users_data:
        data = users_data[user_id]
        await message.answer(f"📋 Профиль:\nИмя — {data['name']}\nВозраст — {data['age']}")
    else:
        await message.answer("Вы не зарегистрированы! Нажмите 'Зарегистрироваться'.")


@router.message(F.text == "Зарегистрироваться")
async def start_registration(message: types.Message, state: FSMContext):
    await state.set_state(RegistrationStates.name)
    await message.answer("Шаг 1: Введите ваше имя:", reply_markup=types.ReplyKeyboardRemove())


@router.message(RegistrationStates.name)
async def process_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(RegistrationStates.age)
    await message.answer("Шаг 2: Введите ваш возраст:")


@router.message(RegistrationStates.age)
async def process_age(message: types.Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Ошибка! Введите число:")
        return

    await state.update_data(age=int(message.text))
    data = await state.get_data()
    await message.answer(
        f"Ваши данные:\nИмя — {data['name']}\nВозраст — {data['age']}\n\nВсё верно?", 
        reply_markup=inline
    )


@router.callback_query(F.data == "confirm")
async def process_confirm(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    users_data[callback.from_user.id] = {"name": data["name"], "age": data["age"]}
    await callback.answer("Успешно!")
    await callback.message.answer(
        "Регистрация завершена! 🎉\nТеперь выберите язык программирования для изучения:", 
        reply_markup=kb_languages
    )
    await state.clear()


@router.callback_query(F.data == "restart")
async def process_restart(callback: types.CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_state(RegistrationStates.name)
    await callback.message.answer("Шаг 1: Введите ваше имя:")


@router.message(F.text == "Python")
async def info_python(message: types.Message):
    await message.answer("🐍 **Python** — популярен, прост для новичков. Используется в бэкенде, AI и создании ботов!")

@router.message(F.text == "JS")
async def info_js(message: types.Message):
    await message.answer("🌐 **JavaScript (JS)** — язык веба. Нужен для фронтенда (сайты) и бэкенда (Node.js).")

@router.message(F.text == "C#")
async def info_csharp(message: types.Message):
    await message.answer("⚡ **C#** — мощный язык от Microsoft. Применяется в enterprise-софте и играх на Unity.")