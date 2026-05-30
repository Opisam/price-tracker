import sqlite3
import pandas as pd

DB_PATH = "data/database/products.db"


def load_data():
    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        """
        SELECT product_id, title, price, rating, availability, scraped_at
        FROM product_snapshots
        """,
        conn
    )

    conn.close()
    return df

#Basic Market Insights
def basic_insights(df):
    print("\n=== BASIC MARKET INSIGHTS ===")

    print(f"Total products: {len(df)}")
    print(f"Average price: {df['price'].mean():.2f}")
    print(f"Max price: {df['price'].max():.2f}")
    print(f"Min price: {df['price'].min():.2f}")

    print("\nRating distribution:")
    print(df["rating"].value_counts().sort_index())

#Top Expensive Products
def top_expensive(df, n=10):
    print("\n=== TOP EXPENSIVE PRODUCTS ===")

    top = df.sort_values(
        by="price",
        ascending=False
    ).head(n)

    print(
        top[["title", "price"]]
    )

#Cheapest Products
def cheapest_products(df, n=10):
    print("\n=== CHEAPEST PRODUCTS ===")

    low = df.sort_values(
        by="price",
        ascending=True
    ).head(n)

    print(
        low[["title", "price"]]
    )

#Price Distribution by Rating
def price_by_rating(df):
    print("\n=== PRICE BY RATING ===")

    grouped = df.groupby("rating")["price"].mean()

    print(grouped)

#Detect Overpriced Products

#We define:

#Overpriced = price > average + 1 standard deviation
def detect_overpriced(df):
    print("\n=== OVERPRICED PRODUCTS ===")

    mean_price = df["price"].mean()
    std_price = df["price"].std()

    threshold = mean_price + std_price

    overpriced = df[df["price"] > threshold]

    print(f"Threshold: {threshold:.2f}")
    print(overpriced[["title", "price"]].head(10))

#Detect Underpriced Products
def detect_underpriced(df):
    print("\n=== UNDERPRICED PRODUCTS ===")

    mean_price = df["price"].mean()
    std_price = df["price"].std()

    threshold = mean_price - std_price

    underpriced = df[df["price"] < threshold]

    print(f"Threshold: {threshold:.2f}")
    print(underpriced[["title", "price"]].head(10))

#Full Analytics Runner
def run_analytics():
    df = load_data()

    basic_insights(df)
    top_expensive(df)
    cheapest_products(df)
    price_by_rating(df)
    detect_overpriced(df)
    detect_underpriced(df)


if __name__ == "__main__":
    run_analytics()