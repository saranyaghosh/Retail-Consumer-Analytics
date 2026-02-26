import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Plot style
sns.set(style="whitegrid")

# Base folder for saving figures
BASE_FIG_PATH = os.path.join("outputs", "figures", "eda_fig")
os.makedirs(BASE_FIG_PATH, exist_ok=True)


# ---------------------------------------------------
# 1. Top-Selling Products
# ---------------------------------------------------
def top_selling_products(df: pd.DataFrame):

    print("Generating Top Selling Products Plot...")

    top_products = (
        df.groupby("Description")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure(figsize=(10, 6))
    top_products.sort_values().plot(kind="barh")

    plt.title("Top 10 Best-Selling Products", fontsize=14, fontweight="bold")
    plt.xlabel("Total Quantity Sold")
    plt.ylabel("Product")

    file_path = os.path.join(BASE_FIG_PATH, "top_products.png")

    plt.tight_layout()
    plt.savefig(file_path, dpi=300, bbox_inches="tight")
    plt.close()


# ---------------------------------------------------
# 2. Monthly Revenue Trend
# ---------------------------------------------------
def monthly_revenue_trend(df: pd.DataFrame):

    print("Generating Monthly Revenue Trend Plot...")

    df["Month"] = df["InvoiceDate"].dt.to_period("M")
    monthly_revenue = df.groupby("Month")["TotalPrice"].sum()

    plt.figure(figsize=(14, 6))
    monthly_revenue.plot(marker="o")

    plt.title("Monthly Revenue Trend", fontsize=14, fontweight="bold")
    plt.xlabel("Month")
    plt.ylabel("Revenue (£)")
    plt.xticks(rotation=45)

    file_path = os.path.join(BASE_FIG_PATH, "Monthly_Revenue_Trend.png")

    plt.tight_layout()
    plt.savefig(file_path, dpi=300, bbox_inches="tight")
    plt.close()


# ---------------------------------------------------
# 3. Daily Revenue Trend
# ---------------------------------------------------
def daily_revenue_trend(df: pd.DataFrame):

    print("Generating Daily Revenue Trend Plot...")

    df["Daily"] = df["InvoiceDate"].dt.date
    daily_revenue = df.groupby("Daily")["TotalPrice"].sum()

    plt.figure(figsize=(14, 6))
    daily_revenue.plot(label="Daily Revenue", alpha=0.5)
    daily_revenue.rolling(7).mean().plot(label="7-Day Rolling Avg")

    plt.title("Daily Revenue Trend", fontsize=14, fontweight="bold")
    plt.xlabel("Date")
    plt.ylabel("Revenue")
    plt.legend()

    file_path = os.path.join(BASE_FIG_PATH, "Daily_Revenue_Trend.png")

    plt.tight_layout()
    plt.savefig(file_path, dpi=300, bbox_inches="tight")
    plt.close()


# ---------------------------------------------------
# 4. Hourly Revenue Trend
# ---------------------------------------------------
def hourly_revenue_trend(df: pd.DataFrame):

    print("Generating Hourly Revenue Plot...")

    df["Hour"] = df["InvoiceDate"].dt.hour
    hourly_sales = df.groupby("Hour")["TotalPrice"].sum()

    plt.figure(figsize=(12, 6))
    sns.barplot(x=hourly_sales.index, y=hourly_sales.values)

    plt.title("Revenue by Hour of Day", fontsize=14, fontweight="bold")
    plt.xlabel("Hour")
    plt.ylabel("Total Revenue")

    file_path = os.path.join(BASE_FIG_PATH, "revenue_by_hour.png")

    plt.tight_layout()
    plt.savefig(file_path, dpi=300, bbox_inches="tight")
    plt.close()


# ---------------------------------------------------
# 5. Revenue by Country
# ---------------------------------------------------
def revenue_by_country(df: pd.DataFrame):

    print("Generating Revenue by Country Plot...")

    country_revenue = (
        df.groupby("Country")["TotalPrice"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure(figsize=(12, 6))
    country_revenue.plot(kind="bar")

    plt.title("Top 10 Countries by Revenue", fontsize=14, fontweight="bold")
    plt.xlabel("Country")
    plt.ylabel("Total Revenue")
    plt.xticks(rotation=45)

    file_path = os.path.join(BASE_FIG_PATH, "revenue_by_country.png")

    plt.tight_layout()
    plt.savefig(file_path, dpi=300, bbox_inches="tight")
    plt.close()


# ---------------------------------------------------
# Run All EDA
# ---------------------------------------------------
def run_eda(df: pd.DataFrame):

    print("Running Full EDA...")

    top_selling_products(df)
    monthly_revenue_trend(df)
    daily_revenue_trend(df)
    hourly_revenue_trend(df)
    revenue_by_country(df)

    print("EDA Completed Successfully.")