
import requests
import pandas as pd


def fetch_products():
    """Fetch product data from the DummyJSON API."""

    url = "https://dummyjson.com/products?limit=100"

    response = requests.get(url, timeout=15)

    response.raise_for_status()

    data = response.json()

    products = data["products"]

    df = pd.DataFrame(products)

    return df
