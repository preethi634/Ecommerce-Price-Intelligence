
import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

from src.api_extractor import fetch_products
from src.data_cleaning import clean_products
from src.pricing_engine import calculate_pricing
from src.analytics import (generate_summary, get_category_analysis, get_price_segmentation)
from src.database import save_products, get_products, save_books, get_books
from src.price_history import get_price_history, analyze_price_changes
from src.price_visualization import create_price_history_chart
from src.web_scraper import scrape_books


# Page configuration
st.set_page_config(
    page_title="E-Commerce Price Intelligence",
    page_icon="📊",
    layout="wide"
)

st.title("📊 E-Commerce Competitor Price Intelligence")
st.caption("Product pricing, stock analysis and dynamic pricing recommendations")



# Fetch product data
@st.cache_data(ttl=300)
def load_data():
    raw_data = fetch_products()
    cleaned_data = clean_products(raw_data)
    priced_data = calculate_pricing(cleaned_data)
    segmented_data = get_price_segmentation(priced_data)
    return segmented_data



# Sidebar
st.sidebar.header("Dashboard Controls")

if st.sidebar.button("🔄 Fetch Latest Products"):
    with st.spinner("Fetching and saving latest products..."):
        raw_data = fetch_products()
        cleaned_data = clean_products(raw_data)

        save_products(cleaned_data)

        st.cache_data.clear()
        st.success("Latest products saved to database!")
        st.rerun()


# Load data
with st.spinner("Fetching and analyzing products..."):
    df = load_data()

summary = generate_summary(df)


# KPI metrics
st.subheader("Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Products", summary["total_products"])
col2.metric("Average Price", f"{summary['average_price']:.2f}")
col3.metric("Low Stock Products", summary["low_stock_products"])
col4.metric("Price Increases", summary["price_increase_products"])


# SQLite Snapshot History
st.subheader("🗄️ Database Snapshot History")

history_df = get_products()

if not history_df.empty:
    snapshot_summary = (
        history_df.groupby("fetched_at")
        .size()
        .reset_index(name="Products Stored")
        .sort_values("fetched_at", ascending=False)
    )

    total_snapshots = len(snapshot_summary)
    latest_snapshot = snapshot_summary.iloc[0]["fetched_at"]
    latest_count = snapshot_summary.iloc[0]["Products Stored"]

    snap_col1, snap_col2, snap_col3 = st.columns(3)

    snap_col1.metric("Total Snapshots", total_snapshots)
    snap_col2.metric("Latest Snapshot Products", latest_count)
    snap_col3.metric("Total Stored Records", len(history_df))

    st.caption(f"Last fetched: {latest_snapshot}")

    st.dataframe(
        snapshot_summary,
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No database snapshots available yet.")


# Price Segmentation
st.subheader("Product Price Segmentation")

segment_counts = df["price_segment"].value_counts().reindex(
    ["Budget", "Mid-Range", "Premium"], fill_value=0
)

fig_segment = px.pie(
    names=segment_counts.index,
    values=segment_counts.values,
    title="Products by Price Segment",
    hole=0.4
)

st.plotly_chart(fig_segment, use_container_width=True)


# Dynamic Pricing Decision Summary
st.subheader("Dynamic Pricing Decision Summary")

bucket_counts = df["pricing_bucket"].value_counts()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Margin Opportunity",
    int(bucket_counts.get("Margin Opportunity", 0))
)

col2.metric(
    "Overpriced Risk",
    int(bucket_counts.get("Overpriced Risk", 0))
)

col3.metric(
    "Competitive Match",
    int(bucket_counts.get("Competitive Match", 0))
)


# Pricing Bucket Distribution Chart
st.subheader("📊 Pricing Bucket Distribution")

bucket_summary = (
    df["pricing_bucket"]
    .value_counts()
    .rename_axis("pricing_bucket")
    .reset_index(name="product_count")
)

fig = px.pie(
    bucket_summary,
    names="pricing_bucket",
    values="product_count",
    title="Product Distribution by Pricing Category",
    hole=0.4
)

st.plotly_chart(
    fig,
    use_container_width=True
)



# Product table
st.subheader("Product Pricing Recommendations")

st.dataframe(
    df[
        [
            "title",
            "category",
            "price",
            "stock",
            "rating",
            "recommended_price",
            "price_change_pct",
            "pricing_bucket",
            "price_index"
        ]
    ],
    use_container_width=True
)


# Category analysis
st.subheader("Category Analysis")

category_df = get_category_analysis(df)

st.dataframe(
    category_df,
    use_container_width=True
)
# Product Price Distribution
st.subheader("📊 Product Price Distribution")

fig = px.histogram(
    df,
    x="price",
    nbins=10,
    title="Distribution of Product Prices",
    labels={
        "price": "Product Price",
        "count": "Number of Products"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
)
# Category-wise Price Distribution
st.subheader("📦 Price Distribution by Category")

fig_category_price = px.box(
    df,
    x="category",
    y="price",
    color="category",
    title="Product Price Distribution Across Categories",
    labels={
        "category": "Product Category",
        "price": "Product Price"
    }
)

st.plotly_chart(
    fig_category_price,
    use_container_width=True
)

# Category vs Discount Depth Heatmap
st.subheader("🔥 Category vs Discount Depth Heatmap")

# Define discount ranges
discount_bins = [-0.01, 5, 10, 15, 20, 100]
discount_labels = [
    "0–5%",
    "5–10%",
    "10–15%",
    "15–20%",
    "20%+"
]

df["discount_range"] = pd.cut(
    df["discountPercentage"],
    bins=discount_bins,
    labels=discount_labels
)

# Count products in each category and discount range
heatmap_data = df.pivot_table(
    index="category",
    columns="discount_range",
    values="id",
    aggfunc="count",
    fill_value=0,
    observed=False
)

# Create heatmap
fig_heatmap, ax = plt.subplots(figsize=(12, 6))

sns.heatmap(
    heatmap_data,
    annot=True,
    fmt=".0f",
    cmap="YlOrRd",
    linewidths=0.5,
    ax=ax
)

ax.set_title("Product Count by Category and Discount Range")
ax.set_xlabel("Discount Depth")
ax.set_ylabel("Product Category")

plt.tight_layout()
st.pyplot(fig_heatmap)
plt.close(fig_heatmap)

# Discount Percentage vs Rating
st.subheader("Discount Percentage vs Product Rating")

fig = px.scatter(
    df,
    x="discountPercentage",
    y="rating",
    title="Discount Percentage vs Product Rating",
    labels={
        "discountPercentage": "Discount Percentage (%)",
        "rating": "Product Rating"
    },
    hover_data=["title", "category"]
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Discount Percentage vs Stock Remaining
st.subheader("Discount Percentage vs Stock Remaining")

fig = px.scatter(
    df,
    x="discountPercentage",
    y="stock",
    title="Discount Percentage vs Stock Remaining",
    labels={
        "discountPercentage": "Discount Percentage (%)",
        "stock": "Stock Remaining"
    },
    hover_data=["title", "category"]
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# Price comparison chart
st.subheader("Current Price vs Recommended Price")

changed_products = df[
    df["recommended_price"] != df["price"]
]

chart_df = changed_products.set_index("title")[
    ["price", "recommended_price"]
]

if not chart_df.empty:
    st.bar_chart(chart_df)
else:
    st.info("No pricing changes recommended.")


# Low-stock products
st.subheader("Low Stock Alerts")

low_stock = df[df["stock"] < 20]

st.dataframe(
    low_stock[["title", "stock", "price"]],
    use_container_width=True
)


# Download recommendations
st.subheader("Download Pricing Recommendations")

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download CSV",
    data=csv_data,
    file_name="repriced_skus.csv",
    mime="text/csv"
)


# Historical Price Tracking
st.subheader("📈 Historical Price Tracking")

product_id = st.selectbox(
    "Select Product ID",
    df["id"].tolist()
)

history = get_price_history(product_id)

if not history.empty:

    st.write("### Price History")

    st.dataframe(history, use_container_width=True)

    price_analysis = analyze_price_changes(product_id)

    if price_analysis:

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "First Recorded Price",
            f"{price_analysis['first_price']:.2f}"
        )

        col2.metric(
            "Latest Recorded Price",
            f"{price_analysis['latest_price']:.2f}"
        )

        col3.metric(
            "Price Change %",
            f"{price_analysis['price_change_pct']:.2f}%"
        )

    price_chart = create_price_history_chart(product_id)

    if price_chart is not None:
        st.plotly_chart(
            price_chart,
            use_container_width=True
        )

else:
    st.info("No historical price records found for this product.")




# Web Scraping - Books to Scrape
st.subheader("📚 Scraped Book Market Data")

if st.button("🔍 Scrape Latest Books"):

    with st.spinner("Scraping book data..."):
        scraped_df = scrape_books()
        save_books(scraped_df)

    st.success(f"Successfully scraped and saved {len(scraped_df)} books!")

# Retrieve all stored book records
books_df = get_books()

if not books_df.empty:

    # Identify latest snapshot
    latest_books_df = books_df[
        books_df["fetched_at"] == books_df["fetched_at"].max()
    ]

    # Book market insights
    st.subheader("📊 Book Market Insights")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Average Book Price (£)",
        f"£{latest_books_df['price_gbp'].mean():.2f}"
    )

    col2.metric(
        "Highest Book Price (£)",
        f"£{latest_books_df['price_gbp'].max():.2f}"
    )

    col3.metric(
        "Lowest Book Price (£)",
        f"£{latest_books_df['price_gbp'].min():.2f}"
    )

    st.metric("Books in Latest Scrape", len(latest_books_df))

    # Book price distribution
    st.subheader("📈 Book Price Distribution")

    fig = px.histogram(
        latest_books_df,
        x="price_gbp",
        nbins=8,
        title="Distribution of Book Prices (£)",
        labels={
            "price_gbp": "Book Price (£)",
            "count": "Number of Books"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

    # Snapshot History Filter
    st.subheader("📚 Scraped Book Records")

    snapshots = sorted(
        books_df["fetched_at"].unique(),
        reverse=True
    )

    selected_snapshot = st.selectbox(
        "Select Scraping Snapshot",
        snapshots
    )

    filtered_books = books_df[
        books_df["fetched_at"] == selected_snapshot
    ]

    st.write(f"Books in this snapshot: {len(filtered_books)}")

    st.dataframe(
        filtered_books,
        use_container_width=True
    )

else:
    st.info("No scraped book records available yet.")

st.success("Dashboard loaded successfully!")
