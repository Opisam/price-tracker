import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from datetime import datetime
import re

BASE_URL = "https://books.toscrape.com/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; PriceTrackerBot/1.0)"
}

# Convert rating words to numbers
RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def get_soup(url: str) -> BeautifulSoup:
    """
    Download a page and return a BeautifulSoup object.
    """
    response = requests.get(
        url,
        headers=HEADERS,
        timeout=10
    )
    response.raise_for_status()

    return BeautifulSoup(
        response.text,
        "lxml"
    )


def parse_price(price_text: str) -> float:
    """
    Convert '£51.77' to 51.77.
    """
    # Remove any non-numeric characters except the decimal point
    cleaned = re.sub(r"[^0-9.]", "", price_text)
    return float(cleaned)


def extract_book_data(book, scraped_at: str) -> dict:
    """
    Extract product data from a single book card.
    """
    # Title
    title = book.select_one(
        "h3 a"
    )["title"]

    # Relative product URL
    relative_url = book.select_one(
        "h3 a"
    )["href"]

    # Absolute product URL
    product_url = urljoin(
        BASE_URL,
        relative_url
    )

    # Stable identifier
    product_id = product_url

    # Price
    price_text = book.select_one(
        ".price_color"
    ).get_text(strip=True)
    price = parse_price(price_text)

    # Rating
    rating_classes = book.select_one(
        "p.star-rating"
    )["class"]
    rating_word = rating_classes[-1]
    rating = RATING_MAP.get(rating_word)

    # Availability
    availability = book.select_one(
        ".availability"
    ).get_text(" ", strip=True)

    return {
        "product_id": product_id,
        "title": title,
        "price": price,
        "rating": rating,
        "availability": availability,
        "product_url": product_url,
        "scraped_at": scraped_at,
    }


def scrape_all_products() -> list[dict]:
    """
    Scrape all pages and return a list of product dictionaries.
    """
    all_products = []
    next_url = BASE_URL
    scraped_at = datetime.now().isoformat(
        timespec="seconds"
    )

    while next_url:
        print(f"Scraping: {next_url}")

        soup = get_soup(next_url)

        # Extract books on the current page
        books = soup.select(
            "article.product_pod"
        )

        for book in books:
            product = extract_book_data(
                book,
                scraped_at
            )
            all_products.append(product)

        # Find next page link
        next_link = soup.select_one(
            "li.next a"
        )

        if next_link:
            relative_next = next_link["href"]
            next_url = urljoin(
                next_url,
                relative_next
            )
        else:
            next_url = None

    return all_products