import plotly.express as px

from src.price_history import get_price_history


def create_price_history_chart(product_id):
    """Create a historical price trend chart."""

    history = get_price_history(product_id)

    if history.empty:
        return None

    history["fetched_at"] = (
        history["fetched_at"].astype(str)
    )

    fig = px.line(
        history,
        x="fetched_at",
        y="price",
        markers=True,
        title="Historical Product Price Trend",
        labels={
            "fetched_at": "Fetch Date & Time",
            "price": "Product Price"
        }
    )

    fig.update_layout(
        xaxis_title="Fetch Date & Time",
        yaxis_title="Price",
        template="plotly_white"
    )

    return fig