from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from db.users import create_user, get_user
from db.tasks import (
    add_task, get_user_tasks, check_task_owner, 
    mark_task_done, remove_task, get_user_stats, get_all_quiz_questions
)
from src.keyboards import inline, get_tasks_keyboard, kb_play_again

router = Router()


class TaskFSM(StatesGroup):
    waiting_title = State()
    waiting_done_id = State()
    waiting_delete_id = State()

class QuizFSM(StatesGroup):
    waiting_quiz_answer = State()



@router.message(CommandStart())
async def cmd_start(message: Message):
    create_user(
        telegram_id=message.from_user.id,
        username=message.from_user.username or "Аноним"
    )
    await message.answer(f"Привет, {message.from_user.first_name}! Я твой бот.")

@router.message(Command('help'))
async def cmd_help(message: Message):
    await message.answer('/start - Старт\n/game - Меню квиза\n/add - Добавить задачу\n/tasks - Список задач\n/done - Закрыть задачу\n/delete - Удалить задачу\n/stats - Статистика')

@router.message(Command('game'))
async def cmd_game(message: Message):
    await message.answer("Выбери один из пунктов меню:", reply_markup=inline)



@router.message(Command("add"))
async def cmd_add(message: Message, state: FSMContext):
    await state.set_state(TaskFSM.waiting_title)
    await message.answer("Введите название задачи:")

@router.message(TaskFSM.waiting_title)
async def process_add(message: Message, state: FSMContext):
    user = get_user(message.from_user.id)
    if not user:
        await message.answer("Сначала напишите /start")
        await state.clear()
        return
    add_task(user['id'], message.text.strip())
    await message.answer(f"Задача «{message.text.strip()}» сохранена!")
    await state.clear()

@router.message(Command("tasks"))
async def cmd_tasks(message: Message):
    tasks = get_user_tasks(message.from_user.id)
    if not tasks:
        await message.answer("У вас нет задач.")
        return
    text = "📋 Ваши задачи:\n\n"
    for index, task in enumerate(tasks, start=1):
        status = "✅ выполнена" if task['is_done'] == 1 else "⬜ не выполнена"
        text += f"{index}. {task['title']} — {status} (ID для ввода: {task['id']})\n"
    await message.answer(text, reply_markup=get_tasks_keyboard(tasks))

@router.message(Command("done"))
async def cmd_done(message: Message, state: FSMContext):
    await state.set_state(TaskFSM.waiting_done_id)
    await message.answer("Введите ID задачи (число в скобках из /tasks):")

@router.message(TaskFSM.waiting_done_id)
async def process_done(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Ошибка! Введите число.")
        return
    task_id = int(message.text)
    if not check_task_owner(task_id, message.from_user.id):
        await message.answer("Ошибка: задача не найдена или принадлежит не вам!")
    else:
        mark_task_done(task_id)
        await message.answer(f"Задача ID {task_id} выполнена!")
    await state.clear()

@router.callback_query(F.data.startswith("done_"))
async def call_done(callback: CallbackQuery):
    task_id = int(callback.data.split("_")[1])
    mark_task_done(task_id)
    await callback.answer("Выполнено!", show_alert=True)
    await callback.message.answer(f"Задача ID {task_id} закрыта! Проверьте /tasks")

@router.message(Command("delete"))
async def cmd_delete(message: Message, state: FSMContext):
    await state.set_state(TaskFSM.waiting_delete_id)
    await message.answer("Введите ID задачи для удаления:")

@router.message(TaskFSM.waiting_delete_id)
async def process_delete(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Ошибка! Введите число.")
        return
    task_id = int(message.text)
    if not check_task_owner(task_id, message.from_user.id):
        await message.answer("Ошибка: задача не найдена или принадлежит не вам!")
    else:
        remove_task(task_id)
        await message.answer(f"Задача ID {task_id} удалена.")
    await state.clear()

@router.message(Command("stats"))
async def cmd_stats(message: Message):
    stats = get_user_stats(message.from_user.id)
    if not stats or stats['total'] == 0:
        await message.answer("У вас еще нет задач.")
        return
    await message.answer(
        f"📊 Статистика:\n\nВсего задач: {stats['total']}\n"
        f"Выполнено: {stats['done'] or 0} ✅\n"
        f"Не выполнено: {stats['not_done'] or 0} ⬜"
    )


@router.callback_query(F.data == 'quiz_start')
async def start_quiz(callback: CallbackQuery, state: FSMContext):
    await callback.answer('Начинаем викторину!')
    questions = get_all_quiz_questions()
    if not questions:
        await callback.message.answer("Вопросов нет в базе...")
        return
    await state.update_data(quiz_questions=questions, q_index=0, quiz_score=0)
    await state.set_state(QuizFSM.waiting_quiz_answer)
    await callback.message.answer(f"Вопрос 1: {questions[0]['question_text']}")

@router.message(QuizFSM.waiting_quiz_answer)
async def handle_quiz_answer(message: Message, state: FSMContext):
    data = await state.get_data()
    questions = data['quiz_questions']
    index = data['q_index']
    score = data['quiz_score']
    
    current_q = questions[index]
    is_correct = message.text.lower().strip() == current_q['correct_answer'].lower().strip()

    if is_correct:
        score += 1
        await message.answer("🟢 Правильно! +1")
    else:
        await message.answer(f"🔴 Неверно. Правильный ответ: {current_q['correct_answer']}")

    index += 1
    if index >= len(questions):
        await message.answer(f"🏆 Конец! Ваш счёт: {score}/{len(questions)}", reply_markup=kb_play_again)
        await state.clear() # КРИТИЧЕСКИ ВАЖНО: сброс состояния
    else:
        await state.update_data(q_index=index, quiz_score=score)
        await message.answer(f"Вопрос {index + 1}: {questions[index]['question_text']}")

@router.callback_query(F.data == "my_score")
async def cmd_score(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer("Квиз пройден успешно, статистика обновляется в конце викторины!")