from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup


from src.questions import QUESTIONS
from src.keyboards import inline, kb_play_again

router = Router()

class Quiz(StatesGroup):
    waiting_answer = State()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(f"Привет, {message.from_user.first_name}! Я твой первый бот. Напиши /game, чтобы начать.")
    print(f"Пользователь {message.from_user.full_name}, его ID:{message.from_user.id}")

@router.message(Command('help'))
async def cmd_help(message: Message):
    await message.answer(
        '/start - приветствие\n'
        '/game - открыть игровое меню\n'
        '/help - список команд'
    )

@router.message(Command('game'))
async def cmd_game(message: Message):
    await message.answer("Выбери один из пунктов меню:", reply_markup=inline)

@router.message(F.text.lower() == 'пока')
async def get_goodbye(message: Message):
    await message.answer('Пока, мой создатель!')


@router.callback_query(F.data == 'my_score')
async def cmd_score(callback: CallbackQuery):
    await callback.answer() 
    await callback.message.answer("Пройди викторину через кнопку 'Начать квиз', чтобы увидеть свой результат в конце!")

@router.callback_query(F.data == 'quiz_start')
async def start_quiz(callback: CallbackQuery, state: FSMContext):
    await callback.answer('Начинаем игру!!!')
    await state.update_data(index=0, score=0)
    await state.set_state(Quiz.waiting_answer)
    await callback.message.answer(f"Вопрос 1: {QUESTIONS[0]['q']}")

@router.callback_query(F.data == 'quiz_start')
async def start_quiz(callback: CallbackQuery, state: FSMContext):
    try:
        await callback.answer('Начинаем игру!!!')
        await state.clear()
        await state.update_data(index=0, score=0)
        await state.set_state(Quiz.waiting_answer)
       
        print(f"DEBUG: Первый вопрос из файла: {QUESTIONS[0]}")
      
        await callback.message.answer(f"Вопрос 1: {QUESTIONS[0]['q']}")
        
    except Exception as e:
        print(f"❌ ПРОИЗОШЛА ОШИБКА ПРИ СТАРТЕ: {e}")
        await callback.message.answer("Ой, возникла ошибка при создании вопроса. Загляни в терминал.")



@router.message(Quiz.waiting_answer)  
async def handle_answer(message: Message, state: FSMContext):
    data = await state.get_data()
    index = data.get('index', 0)
    score = data.get('score', 0)

    if message.text.lower().strip() == QUESTIONS[index]['a'].lower().strip():
        score += 1
        await message.answer("🟢 Правильно! +1")
    else:
        await message.answer(f"🔴 Неправильно. Правильный ответ: {QUESTIONS[index]['a']}")
    
    index += 1

    if index >= len(QUESTIONS):
        await message.answer(
            f"🏆 Конец викторины!\nВаш итоговый счет: {score}/{len(QUESTIONS)}",
            reply_markup=kb_play_again
        )
       
        await state.clear()
    else:
        await state.update_data(index=index, score=score)
        await message.answer(f"Вопрос {index+1}: {QUESTIONS[index]['q']}")


