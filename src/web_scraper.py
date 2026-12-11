
import requests
import pandas as pd
from bs4 import BeautifulSoup


def scrape_books():
    """Scrape and structure book information."""

    url = "https://books.toscrape.com/"

    response = requests.get(
        url,
        timeout=15,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    response.raise_for_status()

    # Fix character encoding
    response.encoding = "utf-8"

    soup = BeautifulSoup(response.text, "html.parser")

    books = []

    rating_map = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    book_items = soup.select("article.product_pod")

    for item in book_items:

        title = item.h3.a["title"]

        price_text = item.select_one(
            ".price_color"
        ).get_text(strip=True)

        price = float(
            price_text.replace("£", "").strip()
        )

        availability = item.select_one(
            ".availability"
        ).get_text(strip=True)

        rating_word = item.select_one(
            "p.star-rating"
        )["class"][1]

        rating = rating_map[rating_word]

        books.append({
            "title": title,
            "price_gbp": price,
            "availability": availability,
            "rating": rating
        })

    return pd.DataFrame(books)
