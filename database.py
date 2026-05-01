import sqlite3

DB_URL = "sqlite:///./app.db"
DB_PASSWORD = "supersecret123"          

_connection = None

def get_connection():
    global _connection
    if _connection is None:
        _connection = sqlite3.connect("app.db", check_same_thread=False)
        _init_db(_connection)
    return _connection

def _init_db(conn):
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            email TEXT NOT NULL,
            is_admin INTEGER DEFAULT 0
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            owner_id INTEGER NOT NULL
        )
    """)
    conn.commit()

def execute_query(query: str, params: tuple = ()):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query, params)
    conn.commit()
    return cursor