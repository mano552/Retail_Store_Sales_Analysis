"""
====================================================
Retail Store Sales & Customer Behavior Analysis
Configuration File
Author : Minahil Samreen
====================================================
"""

# ---------------------------------------------
# Number of Records
# ---------------------------------------------

NUM_CUSTOMERS = 500
NUM_TRANSACTIONS = 2000

# ---------------------------------------------
# Customer Cities
# ---------------------------------------------

CITIES = [
    "Lahore",
    "Karachi",
    "Islamabad",
    "Rawalpindi",
    "Faisalabad",
    "Multan",
    "Peshawar",
    "Quetta",
    "Sialkot",
    "Gujranwala"
]

# ---------------------------------------------
# Customer Types
# ---------------------------------------------

CUSTOMER_TYPES = [
    "New",
    "Regular",
    "Premium"
]

# ---------------------------------------------
# Gender
# ---------------------------------------------

GENDERS = [
    "Male",
    "Female"
]

# ---------------------------------------------
# Payment Methods
# ---------------------------------------------

PAYMENT_METHODS = [
    "Cash",
    "Credit Card",
    "Debit Card",
    "JazzCash",
    "EasyPaisa",
    "Bank Transfer"
]

# ---------------------------------------------
# Product Catalog
# ---------------------------------------------

PRODUCTS = {

    "Electronics": {

        "Laptop":120000,
        "Mouse":2500,
        "Keyboard":4500,
        "Monitor":35000,
        "Printer":28000

    },

    "Grocery": {

        "Rice (5kg)":1800,
        "Sugar (5kg)":900,
        "Tea":1200,
        "Cooking Oil":3200,
        "Milk Pack":350

    },

    "Clothing": {

        "T-Shirt":1800,
        "Jeans":4200,
        "Jacket":6500,
        "Shoes":7200,
        "Shirt":2500

    },

    "Furniture": {

        "Chair":7500,
        "Table":15000,
        "Sofa":80000,
        "Bed":95000,
        "Cabinet":40000

    },

    "Beauty": {

        "Perfume":6500,
        "Lipstick":1200,
        "Face Wash":850,
        "Cream":1100,
        "Shampoo":950

    }

}

# ---------------------------------------------
# Profit Margin
# ---------------------------------------------

PROFIT_MARGIN = {

    "Electronics":0.25,

    "Grocery":0.12,

    "Clothing":0.30,

    "Furniture":0.28,

    "Beauty":0.35

}