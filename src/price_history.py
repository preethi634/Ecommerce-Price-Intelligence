import sqlite3
import pandas as pd


DB_PATH = "data/retail_live.db"


def get_price_history(product_id):
    """Retrieve historical prices for a product."""

    connection = sqlite3.connect(DB_PATH)

    try:
        query = """
            SELECT
                id,
                title,
                price,
                fetched_at
            FROM products
            WHERE id = ?
            ORDER BY fetched_at ASC
        """

        history = pd.read_sql_query(
            query,
            connection,
            params=(product_id,)
        )

    finally:
        connection.close()

    return history

# ADD THE NEW FUNCTION BELOW THIS LINE

def analyze_price_changes(product_id):
    """Analyze price changes across snapshots."""

    history = get_price_history(product_id)

    if len(history) < 2:
        return None

    first_price = history["price"].iloc[0]
    latest_price = history["price"].iloc[-1]

    change = latest_price - first_price

    change_pct = (
        (change / first_price) * 100
        if first_price != 0 else 0
    )

    return {
        "first_price": first_price,
        "latest_price": latest_price,
        "price_change": round(change, 2),
        "price_change_pct": round(change_pct, 2)
    }