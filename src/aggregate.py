import sqlite3
import pandas as pd

DB_PATH = "db/warehouse.db"

def monthly_revenue():
    conn = sqlite3.connect(DB_PATH)

    query = """
    SELECT
        strftime('%Y-%m', InvoiceDate) AS month,
        ROUND(SUM(TotalAmount), 2) AS revenue
    FROM retail_sales
    GROUP BY month
    ORDER BY month;
    """

    df = pd.read_sql(query, conn)
    conn.close()
    return df


def top_customers(limit=10):
    conn = sqlite3.connect(DB_PATH)

    query = f"""
    SELECT
        CustomerID,
        ROUND(SUM(TotalAmount), 2) AS total_spent
    FROM retail_sales
    GROUP BY CustomerID
    ORDER BY total_spent DESC
    LIMIT {limit};
    """

    df = pd.read_sql(query, conn)
    conn.close()
    return df


def revenue_by_country(limit=10):
    conn = sqlite3.connect(DB_PATH)

    query = f"""
    SELECT
        Country,
        ROUND(SUM(TotalAmount), 2) AS revenue
    FROM retail_sales
    GROUP BY Country
    ORDER BY revenue DESC
    LIMIT {limit};
    """

    df = pd.read_sql(query, conn)
    conn.close()
    return df
