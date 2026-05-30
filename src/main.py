from scraper import scrape_all_products
from database import create_table, insert_products
import pandas as pd
import os


def main():
    print("Starting Price Tracker System...")

    # Step 1: Create DB table
    create_table()

    # Step 2: Scrape data
    products = scrape_all_products()

    print(f"Scraped {len(products)} products.")

    # Step 3: Save to database
    insert_products(products)

    print("Data inserted into database successfully.")

    # Step 4: Also save CSV backup
    df = pd.DataFrame(products)

    os.makedirs("data/exports", exist_ok=True)

    df.to_csv(
        "data/exports/products_latest.csv",
        index=False
    )

    print("CSV export completed.")


if __name__ == "__main__":
    main()