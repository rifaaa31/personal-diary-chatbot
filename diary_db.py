# diary_db.py
import sqlite3

DB_NAME = "diary.db"

def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS diary_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            date TEXT,
            text TEXT,
            mood TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_entry(user_id: str, date: str, text: str, mood: str):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO diary_entries (user_id, date, text, mood)
        VALUES (?, ?, ?, ?)
    """, (user_id, date, text, mood))
    conn.commit()
    conn.close()

def get_all_entries(user_id: str):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT id, date, text, mood
        FROM diary_entries
        WHERE user_id = ?
        ORDER BY date DESC
    """, (user_id,))
    rows = cur.fetchall()
    conn.close()
    return rows

def get_mood_summary(user_id: str):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT mood, COUNT(*)
        FROM diary_entries
        WHERE user_id = ?
        GROUP BY mood
    """, (user_id,))
    rows = cur.fetchall()
    conn.close()
    return rows
