import sqlite3
from pathlib import Path
from werkzeug.security import generate_password_hash, check_password_hash

DB_PATH = Path(__file__).with_name("lifewise.db")


def connect():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con


def init_db():
    with connect() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS profiles (
            user_id INTEGER PRIMARY KEY,
            category TEXT NOT NULL,
            answers TEXT NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        );

        CREATE TABLE IF NOT EXISTS plans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            plan_id INTEGER,
            task TEXT NOT NULL,
            time TEXT,
            completed INTEGER DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            role TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """)


def register_user(name, email, password):
    try:
        with connect() as con:
            con.execute(
                "INSERT INTO users(name,email,password) VALUES(?,?,?)",
                (name, email, generate_password_hash(password))
            )
        return True
    except sqlite3.IntegrityError:
        return False


def login_user(email, password):
    with connect() as con:
        user = con.execute(
            "SELECT * FROM users WHERE email=?", (email,)
        ).fetchone()

    if user and check_password_hash(user["password"], password):
        return dict(user)
    return None


def save_profile(user_id, category, answers):
    import json

    with connect() as con:
        con.execute("""
        INSERT INTO profiles(user_id,category,answers)
        VALUES(?,?,?)
        ON CONFLICT(user_id) DO UPDATE SET
        category=excluded.category,
        answers=excluded.answers
        """, (user_id, category, json.dumps(answers)))


def get_profile(user_id):
    import json

    with connect() as con:
        row = con.execute(
            "SELECT * FROM profiles WHERE user_id=?", (user_id,)
        ).fetchone()

    if not row:
        return None

    return {
        "category": row["category"],
        "answers": json.loads(row["answers"])
    }


def save_plan(user_id, title, content, tasks):
    import json

    with connect() as con:
        cur = con.execute(
            "INSERT INTO plans(user_id,title,content) VALUES(?,?,?)",
            (user_id, title, json.dumps(content))
        )
        plan_id = cur.lastrowid

        for item in tasks:
            con.execute("""
            INSERT INTO tasks(user_id,plan_id,task,time)
            VALUES(?,?,?,?)
            """, (user_id, plan_id, item["task"], item.get("time", "")))

    return plan_id


def get_plans(user_id):
    import json

    with connect() as con:
        rows = con.execute(
            "SELECT * FROM plans WHERE user_id=? ORDER BY id DESC",
            (user_id,)
        ).fetchall()

    return [{
        "id": r["id"],
        "title": r["title"],
        "content": json.loads(r["content"]),
        "created_at": r["created_at"]
    } for r in rows]


def get_tasks(user_id):
    with connect() as con:
        rows = con.execute(
            "SELECT * FROM tasks WHERE user_id=? ORDER BY id DESC",
            (user_id,)
        ).fetchall()

    return [dict(r) for r in rows]


def update_task(user_id, task_id, completed):
    with connect() as con:
        con.execute("""
        UPDATE tasks SET completed=?
        WHERE id=? AND user_id=?
        """, (1 if completed else 0, task_id, user_id))


def save_chat(user_id, role, message):
    with connect() as con:
        con.execute(
            "INSERT INTO chats(user_id,role,message) VALUES(?,?,?)",
            (user_id, role, message)
        )


def get_chat_history(user_id):
    with connect() as con:
        rows = con.execute("""
        SELECT role,message FROM chats
        WHERE user_id=? ORDER BY id DESC LIMIT 30
        """, (user_id,)).fetchall()

    return [dict(r) for r in reversed(rows)]