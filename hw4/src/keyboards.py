from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def get_quiz_keyboard():
    """Создает кнопку для старта викторины"""
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Начать квиз 🚀")]
        ],
        resize_keyboard=True
    )
    return keyboard