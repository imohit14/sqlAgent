import psycopg2
from app.config import DB_CONFIG

def execute_query(sql_query: str):
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()

        cur.execute(sql_query)

        rows = cur.fetchall()
        colnames = [desc[0] for desc in cur.description]

        result = [dict(zip(colnames, row)) for row in rows]

        cur.close()
        conn.close()

        return result

    except Exception as e:
        return {"error": str(e)}