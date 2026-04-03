import sqlite3
from datetime import datetime
def get_connection():
    return sqlite3.connect("database.db")


def init_db():
    conn = get_connection()  
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        num1 REAL,
        num2 REAL,
        operation TEXT,
        result REAL,
        timestamps TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_to_db(num1, num2, operation, result,):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO history (num1, num2, operation, result, timestamps)
    VALUES (?, ?, ?, ?, ?)
    """, (num1, num2, operation, result, datetime.now()))

    conn.commit()
    conn.close()


def get_all_history():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT num1, num2, operation, result, timestamps FROM history ORDER BY id DESC LIMIT 5")
    rows = cursor.fetchall()

    conn.close()

    return [
        {
            "num1": r[0],
            "num2": r[1],
            "operation": r[2],
            "result": r[3],
            "timestamps": r[4]
        }
        for r in rows
    ]

def get_history_by_operation(op):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT num1, num2, operation, result, timestamp
    FROM history
    WHERE operation = ?
    """, (op,))

    rows = cursor.fetchall()
    conn.close()

    return rows

def clear_history_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM history")

    conn.commit()
    conn.close()