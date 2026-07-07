"""
=========================================================
Retail Store Sales & Customer Behavior Analysis
Dataset Generator

Author : Minahil Samreen
=========================================================
"""

import random
import pandas as pd
import numpy as np

from faker import Faker

from datetime import datetime

from config import *
import os

fake = Faker()
# Current file location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Dataset folder path
DATASET_FOLDER = os.path.join(BASE_DIR, "..", "dataset")

# Create folder if it doesn't exist
os.makedirs(DATASET_FOLDER, exist_ok=True)

random.seed(42)
np.random.seed(42)
Faker.seed(42)
def generate_customers():

    customers = []

    for i in range(1, NUM_CUSTOMERS + 1):

        customer = {

            "Customer_ID": f"C{i:04d}",

            "Customer_Name": fake.name(),

            "Gender": random.choice(GENDERS),

            "Age": random.randint(18,65),

            "Customer_Type": random.choices(

                CUSTOMER_TYPES,

                weights=[25,55,20]

            )[0],

            "City": random.choice(CITIES)

        }

        customers.append(customer)

    return pd.DataFrame(customers)

def generate_products():

    products = []

    product_number = 1

    for category in PRODUCTS:

        for product_name, price in PRODUCTS[category].items():

            products.append({

                "Product_ID": f"P{product_number:03d}",

                "Category": category,

                "Product_Name": product_name,

                "Unit_Price": price,

                "Profit_Margin": PROFIT_MARGIN[category]

            })

            product_number += 1

    return pd.DataFrame(products)

def generate_stores():

    stores = []

    for i, city in enumerate(CITIES, start=1):

        stores.append({

            "Store_ID": f"S{i:03d}",

            "Store_Name": f"Smart Retail {city}",

            "City": city

        })

    return pd.DataFrame(stores)

def generate_quantity(category):

    quantity = {

        "Electronics": random.randint(1,2),

        "Furniture": random.randint(1,2),

        "Clothing": random.randint(1,5),

        "Beauty": random.randint(1,4),

        "Grocery": random.randint(2,10)

    }

    return quantity[category]

def generate_discount():

    return random.choice([0,5,10,15,20])

def generate_purchase_date():

    month = random.choices(

        population=list(range(1,13)),

        weights=[6,6,9,9,7,7,7,7,8,10,12,15]

    )[0]

    day = random.randint(1,28)

    return datetime(2025,month,day)

def generate_payment():

    return random.choices(

        PAYMENT_METHODS,

        weights=[30,15,12,20,18,5]

    )[0]

def generate_transactions(customers,
                          products,
                          stores):

    transactions=[]

    for i in range(1,NUM_TRANSACTIONS+1):

        customer=customers.sample(1).iloc[0]

        product=products.sample(1).iloc[0]

        store=stores.sample(1).iloc[0]

        quantity=generate_quantity(
            product["Category"]
        )

        price=product["Unit_Price"]

        subtotal=quantity*price

        discount=generate_discount()

        discount_amount=subtotal*(discount/100)

        total=subtotal-discount_amount

        profit=total*product["Profit_Margin"]

        transactions.append({

            "Transaction_ID":f"T{i:05d}",

            "Customer_ID":customer["Customer_ID"],

            "Product_ID":product["Product_ID"],

            "Store_ID":store["Store_ID"],

            "Purchase_Date":generate_purchase_date(),

            "Quantity":quantity,

            "Unit_Price":price,

            "Discount (%)":discount,

            "Discount_Amount":round(discount_amount,2),

            "Total_Amount":round(total,2),

            "Profit":round(profit,2),

            "Payment_Method":generate_payment()

        })

    return pd.DataFrame(transactions)

customers=generate_customers()

products=generate_products()

stores=generate_stores()

transactions=generate_transactions(
    customers,
    products,
    stores
)

# ---------------------------------------------------
# Introduce Duplicate Records
# ---------------------------------------------------

duplicate_rows = transactions.sample(30, random_state=42)

transactions = pd.concat(
    [transactions, duplicate_rows],
    ignore_index=True
)

# ---------------------------------------------------
# Missing Payment Methods
# ---------------------------------------------------

payment_index = transactions.sample(
    20,
    random_state=1
).index

transactions.loc[
    payment_index,
    "Payment_Method"
] = np.nan

# ---------------------------------------------------
# Missing Discount
# ---------------------------------------------------

discount_index = transactions.sample(
    15,
    random_state=2
).index

transactions.loc[
    discount_index,
    "Discount (%)"
] = np.nan

# ---------------------------------------------------
# Missing Quantity
# ---------------------------------------------------

quantity_index = transactions.sample(
    15,
    random_state=3
).index

transactions.loc[
    quantity_index,
    "Quantity"
] = np.nan

age_index = customers.sample(
    15,
    random_state=4
).index

customers.loc[
    age_index,
    "Age"
] = np.nan

city_index = customers.sample(
    20,
    random_state=5
).index

wrong_city = [

    "lahore",

    "LAHORE",

    " karachi ",

    "ISLAMABAD",

    "multan "

]

customers.loc[
    city_index,
    "City"
] = np.random.choice(
    wrong_city,
    len(city_index)
)

missing_city = customers.sample(
    10,
    random_state=6
).index

customers.loc[
    missing_city,
    "City"
] = np.nan

gender_index = customers.sample(
    10,
    random_state=7
).index

customers.loc[
    gender_index,
    "Gender"
] = np.random.choice(
    ["male","FEMALE"],
    len(gender_index)
)


customers.to_csv(
    os.path.join(DATASET_FOLDER, "customers.csv"),
    index=False
)

products.to_csv(
    os.path.join(DATASET_FOLDER, "products.csv"),
    index=False
)

stores.to_csv(
    os.path.join(DATASET_FOLDER, "stores.csv"),
    index=False
)

transactions.to_csv(
    os.path.join(DATASET_FOLDER, "transactions_raw.csv"),
    index=False
)

# stores.to_csv(
#     os.path.join(DATASET_FOLDER, "stores.csv"),
#     index=False
# )

# transactions.to_csv(
#     os.path.join(DATASET_FOLDER, "transactions_raw.csv"),
#     index=False
# )

print("="*60)
print("Dataset Generated Successfully")
print("="*60)

print()

print(f"Customers : {len(customers)}")

print(f"Products : {len(products)}")

print(f"Stores : {len(stores)}")

print(f"Transactions : {len(transactions)}")