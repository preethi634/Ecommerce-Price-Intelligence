
import pandas as pd


def calculate_pricing(df):
    """Generate rule-based dynamic pricing recommendations."""

    df = df.copy()

    # Business rule: high stock threshold
    HIGH_STOCK_THRESHOLD = 80

    # Calculate category median price
    df["category_median_price"] = (
        df.groupby("category")["price"].transform("median")
    )

    # Calculate price index
    df["price_index"] = (
        df["price"] / df["category_median_price"]
    )

    # Classify products and recommend prices
    def recommend_price(row):

        current_price = row["price"]
        stock = row["stock"]
        rating = row["rating"]
        price_index = row["price_index"]

        # Bucket 1: Margin Opportunity
        if price_index < 0.85 and rating >= 4.2:
            return pd.Series([
                "Margin Opportunity",
                round(current_price * 1.05, 2)
            ])

        # Bucket 2: Overpriced Risk
        elif (
            price_index > 1.15
            and stock > HIGH_STOCK_THRESHOLD
        ):
            return pd.Series([
                "Overpriced Risk",
                round(current_price * 0.90, 2)
            ])

        # Bucket 3: Competitive Match
        else:
            return pd.Series([
                "Competitive Match",
                current_price
            ])

    df[["pricing_bucket", "recommended_price"]] = df.apply(
        recommend_price,
        axis=1
    )

    # Calculate price adjustment percentage
    df["price_change_pct"] = (
        (df["recommended_price"] - df["price"])
        / df["price"]
    ) * 100

    return df
