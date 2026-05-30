import sqlite3
from datetime import datetime


DB_PATH = "data/database/products.db"


def connect():
    """
    Create database connection.
    """
    return sqlite3.connect(DB_PATH)


def create_table():
    """
    Create table for storing product snapshots.
    """
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS product_snapshots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id TEXT,
            title TEXT,
            price REAL,
            rating INTEGER,
            availability TEXT,
            product_url TEXT,
            scraped_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def insert_products(products: list[dict]):
    """
    Insert scraped products into database.
    Each run = one snapshot.
    """
    conn = connect()
    cursor = conn.cursor()

    for p in products:
        cursor.execute("""
            INSERT INTO product_snapshots (
                product_id,
                title,
                price,
                rating,
                availability,
                product_url,
                scraped_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            p["product_id"],
            p["title"],
            p["price"],
            p["rating"],
            p["availability"],
            p["product_url"],
            p["scraped_at"]
        ))

    conn.commit()
    conn.close()