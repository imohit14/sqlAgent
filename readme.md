# 🚀 NL SQL Agent – Local Setup Guide

This guide will help you set up the project **from scratch using a local PostgreSQL database** and run the full application (backend + frontend).

---

# 📦 1. Prerequisites

Make sure you have installed:

* Python 3.10+
* PostgreSQL (via Homebrew or installer)
* pip / virtualenv
* Git (optional)

---

# 🛠️ 2. Start PostgreSQL (Mac)

```bash
brew services start postgresql
```

Verify:

```bash
psql postgres
```

---

# 🗄️ 3. Create Database

Inside psql:

```sql
CREATE DATABASE nl_sql_agent;
\c nl_sql_agent
```

---

# 📂 4. Run Schema File

Exit psql:

```bash
\q
```

Run schema:

```bash
psql -U imac -d nl_sql_agent -f /Users/imac/Desktop/SQLAgents/nl_sql_agent/data/schema.sql
```

Verify tables:

```bash
psql -U imac -d nl_sql_agent
\dt
```

---

# 📊 5. Load CSV Data

Inside psql:

```sql
\copy sales FROM '/Users/imac/Desktop/SQLAgents/nl_sql_agent/sales.csv' DELIMITER ',' CSV HEADER;
```

Verify:

```sql
SELECT COUNT(*) FROM sales;
SELECT * FROM sales LIMIT 5;
```

---

# ⚙️ 6. Configure Environment Variables

Update `.env` file:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=nl_sql_agent
DB_USER=imac
DB_PASSWORD=
```

---

# 🧠 7. Install Dependencies

### Backend

```bash
cd backend
pip install -r requirements.txt
```

### Frontend

```bash
cd frontend
pip install -r requirements.txt
```

---

# 🚀 8. Run Backend Server (IMPORTANT)

```bash
cd backend
uvicorn main:app --reload
```

Check:

```
http://127.0.0.1:8000/docs
```

---

# 💻 9. Run Frontend (Streamlit)

Open new terminal:

```bash
cd frontend
streamlit run app.py
```

App will open at:

```
http://localhost:8501
```

---

# 🔁 Application Flow

```
User → Streamlit UI → FastAPI Backend → PostgreSQL DB
```

---

# 🧪 10. Test Queries

Try queries like:

* "Total revenue"
* "Top 5 products by revenue"
* "Revenue by region"
* "Sales in 2025"

---

# ❗ Troubleshooting

## 🔴 Connection Refused (127.0.0.1:8000)

👉 Backend not running
✔ Start with:

```bash
uvicorn main:app --reload
```

---

## 🔴 Database Connection Error

👉 Check `.env` values
👉 Ensure PostgreSQL is running

---

## 🔴 CSV Load Error

👉 Use correct path
👉 Ensure column names match schema

---

## 🔴 Table Not Found

👉 Run schema.sql again

---

# ✅ Final Checklist

* [x] PostgreSQL running
* [x] Database created
* [x] Schema executed
* [x] CSV loaded (25,000 rows)
* [x] `.env` configured
* [x] Backend running (port 8000)
* [x] Frontend running (port 8501)

---

# 🎯 You're Ready!

Your NL → SQL Agent is now fully functional with a local database 🚀

---

