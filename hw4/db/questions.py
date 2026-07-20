import sqlite3
from db.queries import CREATE_QUESTIONS_TABLE, INSERT_QUESTION, SELECT_ALL_QUESTIONS, DELETE_QUESTION

DB_NAME = "quiz.db"

def init_db():
    """Создает таблицу вопросов при старте бота, если её еще нет"""
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute(CREATE_QUESTIONS_TABLE)
        conn.commit()

def add_question(text: str, answer: str):
    """Добавляет новый вопрос в базу данных"""
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute(INSERT_QUESTION, (text, answer))
        conn.commit()

def get_all_questions():
    """Возвращает список всех вопросов из базы для команды /list"""
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(SELECT_ALL_QUESTIONS)
        return cursor.fetchall()

def delete_question(question_id: int):
    """Удаляет вопрос по его ID"""
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute(DELETE_QUESTION, (question_id,))
        conn.commit()