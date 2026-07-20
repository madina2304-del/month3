import sqlite3
from db.queries import CREATE_USERS_TABLE, CREATE_TASKS_TABLE, CREATE_QUIZ_TABLE, INSERT_QUIZ_QUESTION
from src.questions import QUESTIONS_DATA

def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    
  
    cursor.execute(CREATE_USERS_TABLE)
    cursor.execute(CREATE_TASKS_TABLE)
    cursor.execute(CREATE_QUIZ_TABLE)
 
    for q in QUESTIONS_DATA:
        cursor.execute(INSERT_QUIZ_QUESTION, (q["text"], q["answer"]))
        
    conn.commit()
    conn.close()

def get_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn