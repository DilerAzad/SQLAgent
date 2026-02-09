import sqlite3
from app.config import DB_PATH


def run_sql_query(query):

    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    except Exception as e:
        return f"SQL Error: {str(e)}"
