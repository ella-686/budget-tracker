import sqlite3

def create_connection():
    return sqlite3.connect("budget.db")


def add_transaction(category, amount, date, description):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions (category, amount, date, description)
        VALUES (?, ?, ?, ?)
    """, (category, amount, date, description))

    conn.commit()
    conn.close()


def view_transactions():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM transactions")
    rows = cursor.fetchall()

    for row in rows:
        amount = row[2]
        formatted_amount = f"${abs(amount)}" if amount >= 0 else f"-${abs(amount)}"
        print(f"ID: {row[0]} | {row[1]} | {formatted_amount} | {row[3]} | {row[4]}")

    conn.close()


def get_balance():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM transactions")
    total = cursor.fetchone()[0]

    conn.close()

    if total is None:
        total = 0

    formatted_total = f"${abs(total)}" if total >= 0 else f"-${abs(total)}"
    print(f"\nTotal Balance: {formatted_total}")