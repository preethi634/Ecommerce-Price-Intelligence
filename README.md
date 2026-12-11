# E-Commerce Competitor Price & Demand Intelligence Engine

A Python and Streamlit-based analytics dashboard that explores product pricing, competitor price positioning, stock availability, discounts, and historical price changes.

## Project Overview

Businesses can lose potential profit when pricing decisions are made without considering market prices, product ratings, and stock availability.

This project demonstrates a data-driven approach to product price analysis using API-based product data, web scraping, Python analytics, and SQLite storage.

## Key Features

- Product data extraction using the DummyJSON API.
- Book data collection using BeautifulSoup and Books to Scrape.
- Data cleaning and preprocessing with Pandas.
- Dynamic pricing recommendations using category-level price comparisons.
- Product segmentation into Budget, Mid-Range, and Premium.
- Category-wise pricing and discount analysis.
- Interactive charts and visualizations.
- Low-stock product monitoring.
- SQLite database for timestamped product snapshots.
- Historical price tracking and price-change analysis.
- Downloadable pricing recommendations.

## Dashboard Screenshots

### Business Overview
![Business Overview](screenshots/01_business_overview.png)

### Database Snapshot History
![Database Snapshot History](screenshots/02_database_snapshot_history.png)

### Product Price Segmentation
![Product Price Segmentation](screenshots/03_Product_Price_Segmentation.png)

### Dynamic Pricing Decision Summary
![Pricing Decision Summary](screenshots/04_Dynamic_Pricing_Decision_Summary.png)

### Product Pricing Recommendations
![Pricing Recommendations](screenshots/05_Product_Pricing_Recommendations.png)

### Category Analysis
![Category Analysis](screenshots/06_Category_Analysis.png)

### Price Distribution
![Price Distribution](screenshots/07_Product_Price_Distribution.png)

### Price Distribution by Category
![Category Price Distribution](screenshots/08_Price_Distribution_by_Category.png)

### Discount Analysis
![Discount Heatmap](screenshots/09_Category_vs_Discount_Depth_Heatmap.png)

![Discount vs Rating](screenshots/10_Discount_Percentage_vs_Product_Rating.png)

![Discount vs Stock](screenshots/11_Discount_Percentage_vs_Stock_Remaining.png)

### Current vs Recommended Price
![Current vs Recommended Price](screenshots/12_Current_Price_vs_Recommended_Price.png)

### Low Stock Alerts
![Low Stock Alerts](screenshots/13_Low_Stock_Alerts.png)

### Historical Price Tracking
![Historical Price Tracking](screenshots/14_Historical_Price_Tracking.png)

### Book Market Data
![Scraped Book Market Data](screenshots/15_Scraped_Book_Market_Data.png)

![Scraped Book Records](screenshots/16_Scraped_Book_Records.png)

## Technologies Used

- Python
- Pandas and NumPy
- Requests
- BeautifulSoup
- SQLite
- Streamlit
- Plotly
- Matplotlib
- Seaborn

## Data Sources

**1. DummyJSON API**

Used to retrieve sample product information, including prices, ratings, discounts, categories, and stock availability.

**2. Books to Scrape**

Used as a demonstration website for collecting book titles, prices, availability, and ratings through web scraping.

Note: These are demonstration data sources. This project does not currently connect to live Amazon or Flipkart marketplace pricing APIs.

## Pricing Recommendation Logic

The project compares product prices against the median price of their respective categories.

| Condition | Recommendation |
|---|---|
| Price index below 0.85 and rating at least 4.2 | Margin Opportunity: increase suggested price by 5% |
| Price index above 1.15 and stock above 80 | Overpriced Risk: decrease suggested price by 10% |
| Other conditions | Competitive Match |

These are rule-based recommendations created for analytical demonstration, not predictions from a trained machine-learning model.

## Project Structure

```text
Ecommerce_Price_Intelligence/
│
├── data/
│   └── retail_live.db
│
├── screenshots/
│   ├── 01_business_overview.png
│   ├── 02_database_snapshot_history.png
│   └── ... dashboard screenshots
│
├── src/
│   ├── api_extractor.py
│   ├── analytics.py
│   ├── data_cleaning.py
│   ├── database.py
│   ├── price_history.py
│   ├── price_visualization.py
│   ├── pricing_engine.py
│   └── web_scraper.py
│
├── .gitignore
├── pricing_app.py
├── requirements.txt
└── README.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Ecommerce-Price-Intelligence.git
cd Ecommerce-Price-Intelligence
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit dashboard

```bash
streamlit run pricing_app.py
```

Open the local URL displayed in the terminal to view the dashboard.

## Database

The project uses SQLite to store product and book records with collection timestamps. This supports snapshot history and historical price analysis.

## Learning Outcomes

- Working with REST APIs and web scraping.
- Data cleaning and exploratory data analysis.
- SQL and SQLite database management.
- Building interactive dashboards.
- Developing rule-based pricing recommendations.
- Tracking historical data and analyzing price changes.

## Future Improvements

- Integrate verified marketplace APIs for real product prices.
- Add automated data collection and refresh scheduling.
- Explore demand forecasting and price elasticity.
- Deploy the dashboard online.
- Add more advanced pricing intelligence features.

---

Developed as a Data Analytics project using Python, SQL, data extraction, and Streamlit.