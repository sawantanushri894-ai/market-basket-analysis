import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Product catalog with prices (in INR)
products = {
    "Milk": 60, "Bread": 45, "Butter": 55, "Eggs": 80, "Cheese": 120,
    "Coffee": 250, "Tea": 180, "Sugar": 50, "Cookies": 40,
    "Pasta": 95, "Pasta Sauce": 140, "Olive Oil": 450,
    "Chips": 30, "Soda": 40, "Dip": 85, "Chocolate": 65,
    "Shampoo": 220, "Conditioner": 240, "Soap": 45, "Toothpaste": 90,
    "Rice": 110, "Lentils": 130, "Spices": 75, "Cooking Oil": 190
}

# Realistic shopping combos to create strong association rules
combos = [
    ["Bread", "Butter", "Milk"],
    ["Bread", "Eggs", "Milk"],
    ["Coffee", "Sugar", "Cookies"],
    ["Tea", "Sugar", "Cookies"],
    ["Pasta", "Pasta Sauce", "Cheese"],
    ["Chips", "Soda", "Dip"],
    ["Shampoo", "Conditioner", "Soap"],
    ["Rice", "Lentils", "Spices", "Cooking Oil"],
    ["Milk", "Chocolate", "Cookies"],
    ["Bread", "Cheese", "Butter"]
]

all_items = list(products.keys())
cities = ["Mumbai", "Pune", "Bengaluru", "Delhi", "Hyderabad"]
payment_methods = ["UPI", "Credit Card", "Debit Card", "Cash"]

rows = []
start_date = datetime(2026, 1, 1)

# Generate 1,500 transactions
for tx_num in range(1, 1501):
    tx_id = f"TXN{tx_num:04d}"
    tx_date = start_date + timedelta(days=random.randint(0, 330))
    customer_id = f"CUST{random.randint(100, 450)}"
    city = random.choice(cities)
    payment = random.choice(payment_methods)

    # 75% chance to pick a realistic combo + 0-2 extra random items
    if random.random() < 0.75:
        basket = list(random.choice(combos))
        extra_count = random.randint(0, 2)
        extras = random.sample(all_items, extra_count)
        basket = list(set(basket + extras))
    else:
        # Random basket of 2 to 5 items
        basket = random.sample(all_items, random.randint(2, 5))

    for item in basket:
        qty = random.randint(1, 3)
        price = products[item]
        rows.append({
            "Transaction_ID": tx_id,
            "Date": tx_date.strftime("%Y-%m-%d"),
            "Customer_ID": customer_id,
            "Item": item,
            "Quantity": qty,
            "Unit_Price": price,
            "Total_Price": qty * price,
            "City": city,
            "Payment_Method": payment
        })

df = pd.DataFrame(rows)

# Intentionally add a few messy records for Step 2 (Data Cleaning)
# 1. Add 15 duplicate rows
duplicates = df.sample(15, random_state=42)
df = pd.concat([df, duplicates], ignore_index=True)

# 2. Add a few missing Item values and extra whitespace
missing_idx = np.random.choice(df.index, size=10, replace=False)
df.loc[missing_idx, "Item"] = np.nan
df.loc[df.sample(20, random_state=7).index, "Item"] = "  Milk  "

# Save to data/retail_transactions.csv
output_path = "data/retail_transactions.csv"
df.to_csv(output_path, index=False)

print(f"Dataset created successfully at: {output_path}")
print(f"Total rows: {len(df)}")
print(f"Unique transactions: {df['Transaction_ID'].nunique()}")
print("\nFirst 5 rows:")
print(df.head())