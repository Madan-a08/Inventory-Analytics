import pandas as pd
import random
from datetime import datetime, timedelta
import os

num_rows = 800

products = ["Laptop", "Shoes", "Chair", "Watch", "Phone", "Bag"]
categories = ["Electronics", "Fashion", "Furniture"]
suppliers = ["ABC Corp", "SupplyHub", "Global Traders"]
locations = ["Bangalore", "Mumbai", "Delhi"]

data = []

for i in range(num_rows):
    stock = random.randint(0, 500)
    reorder = random.randint(20, 100)

    data.append({
        "product_id": i + 1,
        "product_name": random.choice(products),
        "category": random.choice(categories),
        "supplier": random.choice(suppliers),
        "stock_quantity": stock,
        "reorder_level": reorder,
        "price": random.randint(500, 5000),
        "monthly_demand": random.randint(10, 200),
        "last_restock_date": datetime.now() - timedelta(days=random.randint(1, 60)),
        "warehouse_location": random.choice(locations)
    })

df = pd.DataFrame(data)

file_path = os.path.join(os.path.dirname(__file__), "../data/inventory_data.csv")
df.to_csv(file_path, index=False)

print("✅ Inventory dataset created:", file_path)