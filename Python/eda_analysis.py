"""
=========================================================
Retail Store Sales & Customer Behavior Analysis
Exploratory Data Analysis (EDA)

Author : Minahil Samreen
=========================================================
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_FOLDER = os.path.join(BASE_DIR, "..", "dataset")
CHART_FOLDER = os.path.join(BASE_DIR, "..", "charts")

os.makedirs(CHART_FOLDER, exist_ok=True)

customers = pd.read_csv(
    os.path.join(DATASET_FOLDER, "customers_cleaned.csv")
)

products = pd.read_csv(
    os.path.join(DATASET_FOLDER, "products_cleaned.csv")
)

stores = pd.read_csv(
    os.path.join(DATASET_FOLDER, "stores_cleaned.csv")
)

transactions = pd.read_csv(
    os.path.join(DATASET_FOLDER, "transactions_cleaned.csv")
)

sales = transactions.merge(
    customers,
    on="Customer_ID",
    how="left"
)

sales = sales.merge(
    products,
    on="Product_ID",
    how="left"
)

sales = sales.merge(
    stores,
    on="Store_ID",
    how="left",
    suffixes=("", "_Store")
)

sales["Purchase_Date"] = pd.to_datetime(
    sales["Purchase_Date"]
)

sales["Month"] = sales["Purchase_Date"].dt.month_name()

sales["Year"] = sales["Purchase_Date"].dt.year

print("=" * 60)
print("BUSINESS KPIs")
print("=" * 60)

print(f"Total Revenue : ${sales['Total_Amount'].sum():,.2f}")

print(f"Total Orders : {len(sales)}")

print(f"Total Customers : {sales['Customer_ID'].nunique()}")

print(f"Average Order Value : ${sales['Total_Amount'].mean():.2f}")

print(f"Total Profit : ${sales['Profit'].sum():,.2f}")

monthly_sales = (
    sales.groupby("Month")["Total_Amount"]
    .sum()
)

month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

monthly_sales = monthly_sales.reindex(month_order)

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Sales Trend")

plt.xlabel("Month")

plt.ylabel("Revenue")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_FOLDER, "monthly_sales_trend.png")
)

plt.close()


top_products = (
    sales.groupby("Product_Name")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 6))

plt.bar(
    top_products.index,
    top_products.values
)

plt.xticks(rotation=45, ha="right")

plt.title("Top 10 Selling Products")

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_FOLDER, "top_products.png")
)

plt.close()

category_sales = (
    sales.groupby("Category")["Total_Amount"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8,5))

plt.bar(
    category_sales.index,
    category_sales.values
)

plt.title("Revenue by Category")

plt.xlabel("Category")

plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig(
    os.path.join(
        CHART_FOLDER,
        "revenue_by_category.png"
    )
)

plt.close()

city_sales = (
    sales.groupby("City")["Total_Amount"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10,6))

plt.bar(
    city_sales.index,
    city_sales.values
)

plt.xticks(rotation=45)

plt.title("Revenue by City")

plt.tight_layout()

plt.savefig(
    os.path.join(
        CHART_FOLDER,
        "revenue_by_city.png"
    )
)

plt.close()

payment = (
    sales["Payment_Method"]
    .value_counts()
)

plt.figure(figsize=(7,7))

plt.pie(
    payment.values,
    labels=payment.index,
    autopct="%1.1f%%"
)

plt.title("Payment Method Distribution")

plt.tight_layout()

plt.savefig(
    os.path.join(
        CHART_FOLDER,
        "payment_distribution.png"
    )
)

plt.close()

customer_type = (
    sales["Customer_Type"]
    .value_counts()
)

plt.figure(figsize=(7,5))

plt.bar(
    customer_type.index,
    customer_type.values
)

plt.title("Customer Type")

plt.tight_layout()

plt.savefig(
    os.path.join(
        CHART_FOLDER,
        "customer_type.png"
    )
)

plt.close()

profit = (
    sales.groupby("Category")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8,5))

plt.bar(
    profit.index,
    profit.values
)

plt.title("Profit by Category")

plt.tight_layout()

plt.savefig(
    os.path.join(
        CHART_FOLDER,
        "profit_by_category.png"
    )
)

plt.close()

monthly_profit = (
    sales.groupby("Month")["Profit"]
    .sum()
)

monthly_profit = monthly_profit.reindex(month_order)

plt.figure(figsize=(10,5))

plt.plot(
    monthly_profit.index,
    monthly_profit.values,
    marker="o"
)

plt.xticks(rotation=45)

plt.title("Monthly Profit Trend")

plt.tight_layout()

plt.savefig(
    os.path.join(
        CHART_FOLDER,
        "monthly_profit.png"
    )
)

plt.close()

top_customers = (
    sales.groupby("Customer_Name")["Total_Amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,6))

plt.bar(
    top_customers.index,
    top_customers.values
)

plt.xticks(rotation=70)

plt.title("Top 10 Customers")

plt.tight_layout()

plt.savefig(
    os.path.join(
        CHART_FOLDER,
        "top_customers.png"
    )
)

plt.close()

aov = (
    sales.groupby("City")["Total_Amount"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10,6))

plt.bar(
    aov.index,
    aov.values
)

plt.xticks(rotation=45)

plt.title("Average Order Value by City")

plt.tight_layout()

plt.savefig(
    os.path.join(
        CHART_FOLDER,
        "average_order_value_city.png"
    )
)

plt.close()

sales.to_csv(
    os.path.join(
        DATASET_FOLDER,
        "sales_analysis.csv"
    ),
    index=False
)

print("\n" + "="*60)

print("EDA COMPLETED SUCCESSFULLY")

print("="*60)

print("\nCharts saved inside 'charts' folder.")

print("Merged dataset saved as sales_analysis.csv")

