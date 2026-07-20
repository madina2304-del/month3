from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


inline = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Начать квиз 🎮", callback_data="quiz_start")],
    [InlineKeyboardButton(text="Мой счёт 📊", callback_data="my_score")]
])


kb_play_again = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Сыграть заново 🔄", callback_data="quiz_start")]
])