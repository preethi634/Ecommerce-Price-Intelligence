
import sqlite3
import pandas as pd
import json
from datetime import datetime


DB_PATH = "data/retail_live.db"


def get_sqlite_type(series):
    """Determine the appropriate SQLite column type."""

    if pd.api.types.is_bool_dtype(series):
        return "INTEGER"
    elif pd.api.types.is_integer_dtype(series):
        return "INTEGER"
    elif pd.api.types.is_float_dtype(series):
        return "REAL"
    else:
        return "TEXT"


def save_products(df):
    """Save product snapshots into SQLite and update the table schema."""

    df = df.copy()
    df["fetched_at"] = datetime.now().isoformat()

    # Convert lists and dictionaries into JSON text
    for column in df.columns:
        df[column] = df[column].map(
            lambda value: json.dumps(value, ensure_ascii=False)
            if isinstance(value, (list, dict))
            else value
        )

    connection = sqlite3.connect(DB_PATH)

    try:
        # Check whether the products table already exists
        table_exists = connection.execute(
            """
            SELECT name
            FROM sqlite_master
            WHERE type='table' AND name='products'
            """
        ).fetchone()

        if table_exists:
            # Get existing database columns
            existing_columns = {
                row[1]
                for row in connection.execute(
                    "PRAGMA table_info(products)"
                ).fetchall()
            }

            # Add any new DataFrame columns to the table
            for column in df.columns:
                if column not in existing_columns:
                    column_type = get_sqlite_type(df[column])
                    safe_column = column.replace('"', '""')

                    connection.execute(
                        f'ALTER TABLE products ADD COLUMN "{safe_column}" {column_type}'
                    )

        # Append the new snapshot
        df.to_sql(
            "products",
            connection,
            if_exists="append",
            index=False
        )

        connection.commit()

    finally:
        connection.close()


def get_products():
    """Retrieve all stored product snapshots from SQLite."""

    connection = sqlite3.connect(DB_PATH)

    try:
        df = pd.read_sql_query(
            "SELECT * FROM products",
            connection
        )
    finally:
        connection.close()

    return df

def save_books(df):
    """Save scraped book snapshots into a separate SQLite table."""

    df = df.copy()
    df["fetched_at"] = datetime.now().isoformat()

    connection = sqlite3.connect(DB_PATH)

    try:
        df.to_sql(
            "books",
            connection,
            if_exists="append",
            index=False
        )

        connection.commit()

    finally:
        connection.close()


def get_books():
    """Retrieve all stored book snapshots from SQLite."""

    connection = sqlite3.connect(DB_PATH)

    try:
        df = pd.read_sql_query(
            "SELECT * FROM books ORDER BY fetched_at ASC",
            connection
        )

    finally:
        connection.close()

    return df
def save_books(df):
    """Save scraped book snapshots into SQLite."""

    df = df.copy()
    df["fetched_at"] = datetime.now().isoformat()

    connection = sqlite3.connect(DB_PATH)

    try:
        df.to_sql(
            "books",
            connection,
            if_exists="append",
            index=False
        )

        connection.commit()

    finally:
        connection.close()


def get_books():
    """Retrieve all stored book snapshots from SQLite."""

    connection = sqlite3.connect(DB_PATH)

    try:
        df = pd.read_sql_query(
            "SELECT * FROM books ORDER BY fetched_at ASC",
            connection
        )

    finally:
        connection.close()

    return df
