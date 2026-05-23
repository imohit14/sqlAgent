import os
import requests
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.set_page_config(page_title="AI Dashboard", layout="wide")

st.title("📊 AI Business Dashboard")

query = st.text_input(
    "Ask your question:",
    placeholder="e.g. Revenue by region"
)

# ---------------------------------------------------
# BACKEND URL
# ---------------------------------------------------
BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "http://127.0.0.1:8000"
)

# ---------------------------------------------------
# FORMATTER
# ---------------------------------------------------
def format_number(x):
    try:
        if isinstance(x, (int, float)):
            if x >= 1_000_000:
                return f"₹{x/1_000_000:.1f}M"
            elif x >= 1_000:
                return f"₹{x/1_000:.1f}K"
            else:
                return f"₹{x:.0f}"
        return x
    except:
        return x

# ---------------------------------------------------
# DRAW CHART
# ---------------------------------------------------
def draw_chart(df):

    try:

        if df.empty:
            st.warning("No data to visualize")
            return

        num_cols = len(df.columns)

        # ---------------------------------------------------
        # KPI
        # ---------------------------------------------------
        if num_cols == 1:

            value = df.iloc[0, 0]

            st.metric(
                label=df.columns[0],
                value=format_number(value)
            )

            return

        # ---------------------------------------------------
        # 2 COLUMN CHARTS
        # ---------------------------------------------------
        if num_cols == 2:

            x_col = df.columns[0]
            y_col = df.columns[1]

            fig, ax = plt.subplots(figsize=(8, 4))

            # ---------------------------------------------------
            # LINE CHART (DATE)
            # ---------------------------------------------------
            if (
                "date" in x_col.lower()
                or "month" in x_col.lower()
            ):

                df[x_col] = pd.to_datetime(df[x_col])

                df = df.sort_values(x_col)

                ax.plot(
                    df[x_col],
                    df[y_col],
                    marker="o"
                )

                plt.xticks(rotation=45)

            # ---------------------------------------------------
            # BAR CHART
            # ---------------------------------------------------
            else:

                ax.bar(df[x_col], df[y_col])

                plt.xticks(rotation=30)

            ax.set_xlabel(x_col)
            ax.set_ylabel(y_col)

            plt.tight_layout()

            st.pyplot(fig)

            return

        # ---------------------------------------------------
        # MULTI COLUMN
        # ---------------------------------------------------
        st.info("Complex data detected. Showing table.")

        st.dataframe(df)

    except Exception as e:

        st.error(f"Visualization Error: {str(e)}")

# ---------------------------------------------------
# MAIN ACTION
# ---------------------------------------------------
if st.button("Run"):

    if not query.strip():

        st.warning("Please enter a question.")

    else:

        with st.spinner("Analyzing... 🤖"):

            try:

                response = requests.post(
                    f"{BACKEND_URL}/query",
                    json={"query": query},
                    timeout=120
                )

                # ---------------------------------------------------
                # API ERROR
                # ---------------------------------------------------
                if response.status_code != 200:

                    st.error(
                        f"Backend Error: {response.status_code}"
                    )

                    st.text(response.text)

                else:

                    data = response.json()

                    # ---------------------------------------------------
                    # SQL
                    # ---------------------------------------------------
                    st.subheader("🧠 SQL Query")

                    st.code(
                        data.get("sql_query", ""),
                        language="sql"
                    )

                    # ---------------------------------------------------
                    # RESULTS
                    # ---------------------------------------------------
                    result = data.get("result", [])

                    if not result:

                        st.warning("No data found.")

                    else:

                        df = pd.DataFrame(result)

                        # formatted dataframe
                        formatted_df = df.copy()

                        for col in formatted_df.columns:

                            if pd.api.types.is_numeric_dtype(
                                formatted_df[col]
                            ):

                                formatted_df[col] = (
                                    formatted_df[col]
                                    .apply(format_number)
                                )

                        # ---------------------------------------------------
                        # TABLE
                        # ---------------------------------------------------
                        st.subheader("📄 Data")

                        st.dataframe(
                            formatted_df,
                            use_container_width=True
                        )

                        # ---------------------------------------------------
                        # CHART
                        # ---------------------------------------------------
                        st.subheader("📊 Visualization")

                        draw_chart(df)

            except requests.exceptions.ConnectionError:

                st.error(
                    "Cannot connect to backend API."
                )

                st.info(
                    f"Expected backend at: {BACKEND_URL}"
                )

            except requests.exceptions.Timeout:

                st.error(
                    "Backend request timed out."
                )

            except Exception as e:

                st.error(f"Unexpected Error: {str(e)}")