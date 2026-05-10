import sqlite3

def create_database():
    conn = sqlite3.connect("budget.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT,
        amount REAL,
        date TEXT,
        description TEXT
    )
    """)

    conn.commit()
    conn.close()