import sqlite3
import pandas as pd

DB_NAME = "database/ecommerce.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def get_schema():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    schema = {}

    for table in tables:
        table_name = table[0]

        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = cursor.fetchall()

        schema[table_name] = [
            {
                "column": column[1],
                "type": column[2]
            }
            for column in columns
        ]

    conn.close()
    return schema


def execute_query(query):
    conn = get_connection()

    try:
        first_word = query.strip().split()[0].upper()

        if first_word == "SELECT":
            df = pd.read_sql_query(query, conn)
            conn.close()
            return df

        else:
            cursor = conn.cursor()
            cursor.executescript(query)
            conn.commit()
            conn.close()

            return "Query executed successfully."

    except Exception as e:
        conn.close()
        return str(e)
    conn = get_connection()

    try:
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df
    except Exception as e:
        conn.close()
        return str(e)