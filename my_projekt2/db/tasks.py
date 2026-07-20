from db.database import get_connection
from db.queries import (
    INSERT_TASK, SELECT_USER_TASKS, SELECT_TASK_BY_ID_AND_USER, 
    UPDATE_TASK_DONE, DELETE_TASK, SELECT_USER_STATS, SELECT_ALL_QUIZ_QUESTIONS
)

def add_task(user_id: int, title: str):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(INSERT_TASK, (user_id, title))
    conn.commit()
    conn.close()

def get_user_tasks(telegram_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(SELECT_USER_TASKS, (telegram_id,))
    tasks = cursor.fetchall()
    conn.close()
    return tasks

def check_task_owner(task_id: int, telegram_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(SELECT_TASK_BY_ID_AND_USER, (task_id, telegram_id))
    task = cursor.fetchone()
    conn.close()
    return task

def mark_task_done(task_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(UPDATE_TASK_DONE, (task_id,))
    conn.commit()
    conn.close()

def remove_task(task_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(DELETE_TASK, (task_id,))
    conn.commit()
    conn.close()

def get_user_stats(telegram_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(SELECT_USER_STATS, (telegram_id,))
    stats = cursor.fetchone()
    conn.close()
    return stats

def get_all_quiz_questions():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(SELECT_ALL_QUIZ_QUESTIONS)
    questions = cursor.fetchall()
    conn.close()
    return questions