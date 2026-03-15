import psycopg2
from psycopg2.extras import RealDictCursor

DB_CONFIG = {
    "dbname": "schemeshield",
    "user": "postgres",
    "password": "drowssap",
    "host": "localhost",
    "port": 5432
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)


def execute_query(query, params=None, fetch=False):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        cursor.execute(query, params)

        if fetch:
            result = cursor.fetchall()
        else:
            result = None
        conn.commit()
        cursor.close()
        return result
    except Exception as e:
        print("Database error:", e)
        if conn:
            conn.rollback()
        return None
    finally:
        if conn:
            conn.close()