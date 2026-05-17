import psycopg2
import os
from dotenv import load_dotenv
import random
from datetime import datetime, timedelta

load_dotenv()

# -------------------------
# DB CONNECTION
# -------------------------
conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

cur = conn.cursor()

# -------------------------
# CREATE TABLES
# -------------------------
cur.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id SERIAL PRIMARY KEY,
    name TEXT,
    region TEXT,
    country TEXT,
    signup_date DATE
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id SERIAL PRIMARY KEY,
    region TEXT,
    country TEXT,
    product TEXT,
    category TEXT,
    revenue NUMERIC,
    quantity INT,
    order_date DATE,
    customer_id INT
);
""")

cur.execute("""CREATE INDEX idx_sales_region ON sales(region);""")
cur.execute("""CREATE INDEX idx_sales_product ON sales(product);""")
cur.execute("""CREATE INDEX idx_sales_date ON sales(order_date);""")

conn.commit()
print("✅ Tables created")

# -------------------------
# DATA CONFIG
# -------------------------
regions = {
    "APAC": ["India", "China", "Japan"],
    "EMEA": ["Germany", "France", "UK"],
    "NA": ["USA", "Canada"],
    "LATAM": ["Brazil", "Mexico"]
}

products = [
    ("Laptop", "Electronics"),
    ("Phone", "Electronics"),
    ("Tablet", "Electronics"),
    ("Headphones", "Accessories"),
    ("Monitor", "Electronics"),
]

# =========================
# INSERT CUSTOMERS (25K)
# =========================
# print("Inserting customers...")

# batch_size = 500
# total_customers = 25000   # 🔥 CHANGE THIS LATER IF NEEDED

# for i in range(0, total_customers, batch_size):
#     records = []

#     for _ in range(batch_size):
#         region = random.choice(list(regions.keys()))
#         country = random.choice(regions[region])

#         name = f"User_{random.randint(100000, 999999)}"
#         signup_date = datetime.now() - timedelta(days=random.randint(0, 730))

#         records.append((name, region, country, signup_date))

#     cur.executemany("""
#         INSERT INTO customers (name, region, country, signup_date)
#         VALUES (%s, %s, %s, %s)
#     """, records)

#     conn.commit()
#     print(f"Inserted customers: {i + batch_size}")

# =========================
# INSERT SALES (25K)
# =========================
print("Inserting sales...")

batch_size = 500
total_rows = 25000   # 🔥 MAIN CONTROL FOR SCALE

num_batches = total_rows // batch_size

for batch in range(num_batches):
    records = []

    for _ in range(batch_size):
        region = random.choice(list(regions.keys()))
        country = random.choice(regions[region])
        product, category = random.choice(products)

        revenue = round(random.uniform(50, 2000), 2)
        quantity = random.randint(1, 5)

        order_date = datetime.now() - timedelta(days=random.randint(0, 730))

        # IMPORTANT: match customers count
        customer_id = random.randint(1, 25000)

        records.append((
            region,
            country,
            product,
            category,
            revenue,
            quantity,
            order_date,
            customer_id
        ))

    cur.executemany("""
        INSERT INTO sales (
            region, country, product, category,
            revenue, quantity, order_date, customer_id
        )
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """, records)

    conn.commit()

    print(f"Inserted sales batch {batch+1}/{num_batches} → Total: {(batch+1)*batch_size}")

# -------------------------
# CLOSE CONNECTION
# -------------------------
cur.close()
conn.close()

print("✅ Data generation complete!")