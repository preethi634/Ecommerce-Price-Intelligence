
import pandas as pd


def generate_summary(df):
    """Generate business analytics from pricing data."""

    summary = {
        "total_products": len(df),

        "average_price": round(
            df["price"].mean(), 2
        ),

        "average_discount": round(
            df["discountPercentage"].mean(), 2
        ),

        "low_stock_products": int(
            (df["stock"] < 20).sum()
        ),

        "price_increase_products": int(
            (df["recommended_price"] > df["price"]).sum()
        ),

        "price_decrease_products": int(
            (df["recommended_price"] < df["price"]).sum()
        ),

        "unchanged_price_products": int(
            (df["recommended_price"] == df["price"]).sum()
        )
    }

    return summary


def get_category_analysis(df):
    """Calculate pricing metrics by category."""

    category_data = df.groupby("category").agg(
        total_products=("id", "count"),
        average_price=("price", "mean"),
        average_stock=("stock", "mean"),
        average_rating=("rating", "mean")
    ).reset_index()

    return category_data.round(2)


def get_price_segmentation(df):
    """Segment products into Budget, Mid-Range and Premium groups."""

    df = df.copy()

    df["price_segment"] = pd.qcut(
        df["price"],
        q=3,
        labels=["Budget", "Mid-Range", "Premium"]
    )

    return df
