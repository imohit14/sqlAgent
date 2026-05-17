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

CREATE TABLE IF NOT EXISTS customers (
    id SERIAL PRIMARY KEY,
    name TEXT,
    region TEXT,
    country TEXT,
    signup_date DATE
);