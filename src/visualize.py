import matplotlib.pyplot as plt
from src.aggregate import monthly_revenue, top_customers, revenue_by_country



def plot_monthly_revenue():
    df = monthly_revenue()

    plt.figure()
    plt.plot(df["month"], df["revenue"])
    plt.xticks(rotation=45)
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.show()


def plot_top_customers():
    df = top_customers()

    plt.figure()
    plt.bar(df["CustomerID"].astype(str), df["total_spent"])
    plt.xticks(rotation=90)
    plt.title("Top 10 Customers by Revenue")
    plt.xlabel("Customer ID")
    plt.ylabel("Total Spent")
    plt.tight_layout()
    plt.show()


def plot_revenue_by_country():
    df = revenue_by_country()

    plt.figure()
    plt.bar(df["Country"], df["revenue"])
    plt.xticks(rotation=45)
    plt.title("Top 10 Countries by Revenue")
    plt.xlabel("Country")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.show()
