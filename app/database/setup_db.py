import sqlite3
from app.config import DB_PATH

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    quantity INTEGER,
    price REAL
)
""")

cursor.executemany("""
INSERT INTO sales (product, quantity, price)
VALUES (?, ?, ?)
""", [
    ("Laptop", 5, 800),
    ("Phone", 10, 500),
    ("Tablet", 7, 300),
    ("Monitor", 4, 200)
])

conn.commit()
conn.close()

print("✅ Database ready")
