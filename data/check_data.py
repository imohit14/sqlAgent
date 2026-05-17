import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

cur = conn.cursor()

cur.execute("SELECT COUNT(*) FROM customers;")
print("Customers:", cur.fetchone()[0])

cur.execute("SELECT COUNT(*) FROM sales;")
print("Sales:", cur.fetchone()[0])

cur.close()
conn.close()