import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Dashboard", layout="wide")

st.title("📊 AI Business Dashboard")

query = st.text_input("Ask your question:", placeholder="e.g. Revenue by region")

# -----------------------------
# FORMATTER (₹, %, K, M)
# -----------------------------
def format_number(x):
    if isinstance(x, (int, float)):
        if x > 1_000_000:
            return f"₹{x/1_000_000:.1f}M"
        elif x > 1_000:
            return f"₹{x/1_000:.1f}K"
        else:
            return f"₹{x:.0f}"
    return x

# -----------------------------
# AUTO CHART DETECTOR
# -----------------------------
def detect_chart(df):
    if "date" in df.columns[0].lower():
        return "line"
    elif len(df) <= 5:
        return "pie"
    else:
        return "bar"

# -----------------------------
# DRAW CHART
# -----------------------------
def draw_chart(df):
    try:
        num_cols = len(df.columns)

        # -----------------------------
        # CASE 1: KPI (single value)
        # -----------------------------
        if num_cols == 1:
            value = df.iloc[0, 0]
            st.metric("Result", f"{value}")
            return

        # -----------------------------
        # CASE 2: Standard (2 columns)
        # -----------------------------
        if num_cols == 2:
            col1, col2 = df.columns

            fig, ax = plt.subplots(figsize=(6, 4))

            # Detect chart type
            if "date" in col1.lower() or "month" in col1.lower():
                df[col1] = pd.to_datetime(df[col1])
                df[col1] = df[col1].dt.strftime('%b %Y')

                fig, ax = plt.subplots(figsize=(6, 4))

                ax.plot(df[col1], df[col2], marker='o')

                # reduce clutter
                step = max(1, len(df)//8)
                ax.set_xticks(range(0, len(df[col1]), step))

                ax.set_xlabel("Month")
                ax.set_ylabel("Revenue")

                plt.xticks(rotation=30)
                plt.tight_layout()

                st.pyplot(fig)
                return

        # -----------------------------
        # CASE 3: Multiple columns (>2)
        # -----------------------------
        st.info("Complex data detected. Showing table instead.")
        st.dataframe(df)

    except Exception as e:
        st.error(f"Visualization error: {str(e)}")
# -----------------------------
# MAIN ACTION
# -----------------------------
if st.button("Run"):
    with st.spinner("Analyzing... 🤖"):

        res = requests.post(
            "http://127.0.0.1:8000/query",
            json={"query": query}
        )

        data = res.json()

        st.subheader("🧠 SQL")
        st.code(data.get("sql_query", ""), language="sql")

        result = data.get("result", [])

        if not result:
            st.warning("No data found")
        else:
            df = pd.DataFrame(result)

            # Format numbers
            for col in df.columns:
                if df[col].dtype != "object":
                    df[col] = df[col].apply(format_number)

            st.subheader("📄 Data")
            st.dataframe(df)

            st.subheader("📊 Visualization")
            draw_chart(pd.DataFrame(result))  # raw for plotting