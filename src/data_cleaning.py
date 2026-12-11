
import pandas as pd


def clean_products(df):
    """Clean and validate product data."""

    df = df.copy()

    # 1. Handle missing brand values
    df["brand"] = df["brand"].fillna("Unknown")

    # 2. Remove duplicate product IDs
    df = df.drop_duplicates(subset=["id"])

    # 3. Remove invalid prices
    df = df[df["price"] > 0]

    # 4. Remove invalid stock values
    df = df[df["stock"] >= 0]

    # 5. Calculate Original MRP
    df["original_mrp"] = (
        df["price"] / (1 - df["discountPercentage"] / 100)
    ).round(2)

    # 6. Reset row indexes
    df = df.reset_index(drop=True)

    return df
