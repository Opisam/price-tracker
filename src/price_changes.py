import sqlite3
import pandas as pd

DB_PATH = "data/database/products.db"


def get_latest_snapshot(conn):
    """
    Get most recent scrape timestamp.
    """
    query = """
        SELECT MAX(scraped_at)
        FROM product_snapshots
    """
    return conn.execute(query).fetchone()[0]


def load_snapshot(conn, scraped_at):
    """
    Load all products from a given snapshot.
    """
    query = """
        SELECT product_id, title, price, scraped_at
        FROM product_snapshots
        WHERE scraped_at = ?
    """
    return pd.read_sql_query(query, conn, params=(scraped_at,))


def detect_price_changes():
    conn = sqlite3.connect(DB_PATH)

    # Step 1: Get all snapshot timestamps
    timestamps = pd.read_sql_query(
        "SELECT DISTINCT scraped_at FROM product_snapshots ORDER BY scraped_at DESC",
        conn
    )["scraped_at"].tolist()

    if len(timestamps) < 2:
        print("Not enough data for comparison (need at least 2 runs).")
        return

    latest = timestamps[0]
    previous = timestamps[1]

    print(f"Comparing:\nLATEST: {latest}\nPREVIOUS: {previous}")

    # Step 2: Load both snapshots
    df_latest = load_snapshot(conn, latest)
    df_previous = load_snapshot(conn, previous)

    # Step 3: Merge datasets on product_id
    merged = df_latest.merge(
        df_previous,
        on="product_id",
        suffixes=("_new", "_old")
    )

    # Step 4: Calculate price difference
    merged["price_change"] = (
        merged["price_new"] - merged["price_old"]
    )

    # Step 5: Classify change
    def classify(change):
        if change > 0:
            return "INCREASE"
        elif change < 0:
            return "DECREASE"
        return "NO CHANGE"

    merged["change_type"] = merged["price_change"].apply(classify)

    # Step 6: Filter meaningful changes
    changes = merged[merged["price_change"] != 0]

    print("\nSummary:")
    print(changes["change_type"].value_counts())

    # Step 7: Save results
    changes.to_csv(
        "data/exports/price_changes.csv",
        index=False
    )

    print("\nSaved: price_changes.csv")

    conn.close()


if __name__ == "__main__":
    detect_price_changes()