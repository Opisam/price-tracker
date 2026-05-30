import streamlit as st
import pandas as pd
import sqlite3

DB_PATH = "data/database/products.db"


def load_data():
    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        "SELECT * FROM product_snapshots",
        conn
    )

    conn.close()
    return df


st.set_page_config(
    page_title="Price Tracker",
    layout="wide"
)

st.title("📊 E-commerce Price Tracker")

df = load_data()

st.sidebar.header("Filters")

min_price = st.sidebar.number_input(
    "Min Price",
    float(df["price"].min())
)

max_price = st.sidebar.number_input(
    "Max Price",
    float(df["price"].max())
)

rating_filter = st.sidebar.selectbox(
    "Min Rating",
    [1, 2, 3, 4, 5]
)

filtered_df = df[
    (df["price"] >= min_price) &
    (df["price"] <= max_price) &
    (df["rating"] >= rating_filter)
]

st.subheader("Overview Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Products", len(filtered_df))
col2.metric("Avg Price", round(filtered_df["price"].mean(), 2))
col3.metric("Max Price", round(filtered_df["price"].max(), 2))

st.subheader("Products")
st.dataframe(filtered_df)

st.subheader("Top Expensive Products")
st.dataframe(
    filtered_df.sort_values("price", ascending=False).head(10)
)

st.subheader("Price Distribution")
st.bar_chart(filtered_df["price"])