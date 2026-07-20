CREATE_USERS_TABLE = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    telegram_id INTEGER UNIQUE NOT NULL,
    username TEXT NOT NULL
);
"""

CREATE_TASKS_TABLE = """
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    is_done INTEGER DEFAULT 0,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
"""

CREATE_QUIZ_TABLE = """
CREATE TABLE IF NOT EXISTS quiz_questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question_text TEXT UNIQUE NOT NULL,
    correct_answer TEXT NOT NULL
);
"""


INSERT_USER = "INSERT OR IGNORE INTO users (telegram_id, username) VALUES (?, ?);"
SELECT_USER = "SELECT * FROM users WHERE telegram_id = ?;"

INSERT_TASK = "INSERT INTO tasks (user_id, title) VALUES (?, ?);"

SELECT_USER_TASKS = """
SELECT tasks.id, tasks.title, tasks.is_done 
FROM tasks 
INNER JOIN users ON tasks.user_id = users.id 
WHERE users.telegram_id = ?;
"""

SELECT_TASK_BY_ID_AND_USER = """
SELECT tasks.id FROM tasks 
INNER JOIN users ON tasks.user_id = users.id 
WHERE tasks.id = ? AND users.telegram_id = ?;
"""

UPDATE_TASK_DONE = "UPDATE tasks SET is_done = 1 WHERE id = ?;"
DELETE_TASK = "DELETE FROM tasks WHERE id = ?;"

SELECT_USER_STATS = """
SELECT 
    COUNT(tasks.id) as total,
    SUM(CASE WHEN tasks.is_done = 1 THEN 1 ELSE 0 END) as done,
    SUM(CASE WHEN tasks.is_done = 0 THEN 1 ELSE 0 END) as not_done
FROM tasks
INNER JOIN users ON tasks.user_id = users.id
WHERE users.telegram_id = ?
GROUP BY users.id;
"""


INSERT_QUIZ_QUESTION = "INSERT OR IGNORE INTO quiz_questions (question_text, correct_answer) VALUES (?, ?);"
SELECT_ALL_QUIZ_QUESTIONS = "SELECT id, question_text, correct_answer FROM quiz_questions;"