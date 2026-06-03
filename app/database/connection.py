import sqlite3
from app.config.settings import DATABASE_FILE

def get_connection():
    conn = sqlite3.connect(DATABASE_FILE)
    conn.row_factory = sqlite3.Row
    return conn