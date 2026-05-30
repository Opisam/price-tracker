import sqlite3

conn = sqlite3.connect("data/database/products.db")
cursor = conn.cursor()

cursor.execute("""
    SELECT title, price
    FROM product_snapshots
    LIMIT 10
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()