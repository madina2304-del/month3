from db.database import get_connection
from db.queries import INSERT_USER, SELECT_USER

def create_user(telegram_id: int, username: str):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(INSERT_USER, (telegram_id, username))
    conn.commit()
    conn.close()

def get_user(telegram_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(SELECT_USER, (telegram_id,))
    user = cursor.fetchone()
    conn.close()
    return user