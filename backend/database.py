import sqlite3

def init_db():
    conn = sqlite3.connect("stocks.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        stock TEXT,
        degree INTEGER,
        mse REAL
    )
    """)

    conn.commit()
    conn.close()


def save_prediction(stock, degree, mse):
    conn = sqlite3.connect("stocks.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO predictions (stock, degree, mse) VALUES (?, ?, ?)",
        (stock, degree, mse)
    )

    conn.commit()
    conn.close()