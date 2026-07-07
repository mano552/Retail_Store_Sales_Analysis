"""
=========================================================
Retail Store Sales & Customer Behavior Analysis
Data Cleaning Script

Author : Minahil Samreen
=========================================================
"""

import pandas as pd
import numpy as np
import os

from config import *

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_FOLDER = os.path.join(BASE_DIR, "..", "dataset")

customers = pd.read_csv(
    os.path.join(DATASET_FOLDER, "customers.csv")
)

products = pd.read_csv(
    os.path.join(DATASET_FOLDER, "products.csv")
)

stores = pd.read_csv(
    os.path.join(DATASET_FOLDER, "stores.csv")
)

transactions = pd.read_csv(
    os.path.join(DATASET_FOLDER, "transactions_raw.csv")
)

print("="*60)
print("DATASET INFORMATION")
print("="*60)

print()

print("Customers")
print(customers.info())

print()

print("Products")
print(products.info())

print()

print("Stores")
print(stores.info())

print()

print("Transactions")
print(transactions.info())

print()

print("="*60)

print("MISSING VALUES")

print("="*60)

print()

print(customers.isnull().sum())

print()

print(products.isnull().sum())

print()

print(stores.isnull().sum())

print()

print(transactions.isnull().sum())

print()

print("="*60)

print("DUPLICATE RECORDS")

print("="*60)

print()

print("Customers :", customers.duplicated().sum())

print("Products :", products.duplicated().sum())

print("Stores :", stores.duplicated().sum())

print("Transactions :", transactions.duplicated().sum())

customer_before = len(customers)
product_before = len(products)
store_before = len(stores)
transaction_before = len(transactions)

customers.drop_duplicates(inplace=True)
products.drop_duplicates(inplace=True)
stores.drop_duplicates(inplace=True)
transactions.drop_duplicates(inplace=True)

customer_after = len(customers)
product_after = len(products)
store_after = len(stores)
transaction_after = len(transactions)

customers["City"] = customers["City"].fillna(
    customers["City"].mode()[0]
)

customers["City"] = (
    customers["City"]
        .str.strip()
        .str.title()
)

customers["Gender"] = (
    customers["Gender"]
        .str.strip()
        .str.title()
)

customers["Customer_Type"] = (
    customers["Customer_Type"]
        .str.strip()
        .str.title()
)



stores["City"] = stores["City"].str.title()

customers["Age"] = (
    customers["Age"]
        .fillna(customers["Age"].median())
        .round()
        .astype(int)
)

customers["City"] = customers["City"].fillna(
    customers["City"].mode()[0]
)
transactions["Quantity"] = (
    transactions["Quantity"]
        .fillna(transactions["Quantity"].median())
        .round()
        .astype(int)
)

transactions["Discount (%)"] = transactions["Discount (%)"].fillna(0)

transactions["Payment_Method"] = transactions["Payment_Method"].fillna(
    transactions["Payment_Method"].mode()[0]
)




transactions["Payment_Method"] = (
    transactions["Payment_Method"]
        .str.strip()
        .str.title()
)

transactions["Purchase_Date"] = pd.to_datetime(
    transactions["Purchase_Date"]
)




print()

print("="*60)

print("FINAL DATA TYPES")

print("="*60)

print()

print(transactions.dtypes)

print()

print("="*60)

print("CLEANING SUMMARY")

print("="*60)

print(f"Customers Before : {customer_before}")

print(f"Customers After : {customer_after}")

print()

print(f"Transactions Before : {transaction_before}")

print(f"Transactions After : {transaction_after}")

print()


print("="*60)

print("DATA CLEANING COMPLETED SUCCESSFULLY")

print("="*60)

print("\nAFTER CLEANING\n")

print(customers.isnull().sum())

print()

print(transactions.isnull().sum())

customers.to_csv(
    os.path.join(DATASET_FOLDER, "customers_cleaned.csv"),
    index=False
)

products.to_csv(
    os.path.join(DATASET_FOLDER, "products_cleaned.csv"),
    index=False
)

stores.to_csv(
    os.path.join(DATASET_FOLDER, "stores_cleaned.csv"),
    index=False
)

transactions.to_csv(
    os.path.join(DATASET_FOLDER, "transactions_cleaned.csv"),
    index=False
)

