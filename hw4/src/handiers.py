from aiogram import Router, types, F
from aiogram.filters import Command, CommandObject
from db.questions import add_question, get_all_questions, delete_question
from src.keyboards import get_quiz_keyboard

router = Router()



@router.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        f"Привет, {message.from_user.full_name}! Добро пожаловать в обновленный Quiz Bot.\n\n"
        "🎮 **Для игроков:**\n"
        "Нажмите кнопку ниже или используйте команду /quiz, чтобы начать игру.\n\n"
        "🛠 **Для админов (ДЗ-5):**\n"
        "/list — Показать все вопросы\n"
        "/add [вопрос? ответ] — Добавить новый вопрос\n"
        "/del [ID] — Удалить вопрос по ID",
        reply_markup=get_quiz_keyboard()
    )

@router.message(Command("quiz"))
@router.message(F.text == "Начать квиз 🚀")
async def cmd_quiz(message: types.Message):
    await message.answer_poll(
        question="Сколько планет в Солнечной системе?",
        options=["7", "8", "9", "10"],
        type="quiz",
        correct_option_id=1,
        is_anonymous=False
    )


@router.message(Command("list"))
async def cmd_list(message: types.Message):
    questions = get_all_questions()
    
    if not questions:
        await message.answer("В базе данных пока нет вопросов.")
        return

 
    lines = ["<b>Список вопросов в базе данных:</b>\n"]
    for q in questions:
        q_id, q_text, q_answer = q
        lines.append(f"{q_id}. Вопрос: {q_text} | Ответ: {q_answer}")

    response_text = "\n".join(lines)
    await message.answer(response_text, parse_mode="HTML")



@router.message(Command("add"))
async def cmd_add(message: types.Message, command: CommandObject):
    if not command.args:
        await message.answer("Пример использования:\n<code>/add Столица Кыргызстана? Бишкек</code>")
        return

    try:
        if "?" in command.args:
            parts = command.args.split("?", 1)
            text = parts[0].strip() + "?"
            answer = parts[1].strip()
        else:
            text, answer = command.args.split(maxsplit=1)
        
        if not text or not answer:
            raise ValueError

        add_question(text, answer)
        await message.answer(f"✅ Вопрос успешно добавлен!\n<b>В:</b> {text}\n<b>О:</b> {answer}", parse_mode="HTML")

    except ValueError:
        await message.answer("Ошибка! Не удалось разделить вопрос и ответ. Используйте формат:\n<code>/add Зимой и летом одним цветом? елка</code>")



@router.message(Command("del"))
async def cmd_del(message: types.Message, command: CommandObject):
    if not command.args:
        await message.answer("Укажите ID вопроса для удаления.\nПример: <code>/del 3</code>")
        return

    if not command.args.isdigit():
        await message.answer("ID вопроса должен быть числом!")
        return

    question_id = int(command.args)
    delete_question(question_id)
    await message.answer(f" Вопрос с ID {question_id} удален (если он существовал в базе).")