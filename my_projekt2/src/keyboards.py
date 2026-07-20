from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


inline = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Начать квиз 🎮", callback_data="quiz_start")],
    [InlineKeyboardButton(text="Мой счёт 📊", callback_data="my_score")]
])


def get_tasks_keyboard(tasks_list: list) -> InlineKeyboardMarkup:
    buttons = []
    for index, task in enumerate(tasks_list, start=1):
        task_id, title, is_done = task['id'], task['title'], task['is_done']
        if not is_done:
            buttons.append([InlineKeyboardButton(text=f"Выполнить №{index} ✅", callback_data=f"done_{task_id}")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


kb_play_again = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Сыграть заново 🔄", callback_data="quiz_start")]
])