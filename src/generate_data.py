from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(42)
n_customers, n_products, n_orders = 500, 45, 2400

regions = ["Phnom Penh", "Siem Reap", "Battambang", "Kampong Cham", "Sihanoukville"]
segments = ["Consumer", "Corporate", "Small Business"]
categories = {
    "Electronics": ["Wireless Mouse", "Keyboard", "Headphones", "Monitor", "Webcam"],
    "Home & Living": ["Desk Lamp", "Storage Box", "Water Bottle", "Pillow", "Chair"],
    "Fashion": ["T-Shirt", "Backpack", "Sneakers", "Cap", "Jacket"],
    "Office Supplies": ["Notebook", "Pen Set", "Printer Paper", "Stapler", "File Organizer"],
}
customers = pd.DataFrame({
    "customer_id": [f"C{i:04d}" for i in range(1, n_customers+1)],
    "customer_name": [f"Customer {i:04d}" for i in range(1, n_customers+1)],
    "region": rng.choice(regions, n_customers, p=[.42,.18,.15,.13,.12]),
    "segment": rng.choice(segments, n_customers, p=[.62,.23,.15]),
    "signup_date": pd.to_datetime("2023-01-01") + pd.to_timedelta(rng.integers(0, 1000, n_customers), unit="D")
})
products_list = []
for category, names in categories.items():
    for name in names:
        products_list.append((f"P{len(products_list)+1:03d}", name, category,
                              round(float(rng.uniform(5, 350)), 2)))
products = pd.DataFrame(products_list, columns=["product_id","product_name","category","unit_price"])
products["unit_cost"] = (products["unit_price"] * rng.uniform(.45,.78,len(products))).round(2)

dates = pd.to_datetime("2024-01-01") + pd.to_timedelta(rng.integers(0, 730, n_orders), unit="D")
order_customers = rng.choice(customers["customer_id"], n_orders)
order_products = rng.choice(products["product_id"], n_orders)
qty = rng.integers(1, 5, n_orders)
discount = rng.choice([0, .05, .10, .15, .20], n_orders, p=[.48,.18,.20,.10,.04])
status = rng.choice(["Completed","Returned","Cancelled"], n_orders, p=[.88,.08,.04])
orders = pd.DataFrame({
    "order_id": [f"O{i:06d}" for i in range(1,n_orders+1)],
    "order_date": dates,
    "customer_id": order_customers,
    "product_id": order_products,
    "quantity": qty,
    "discount_pct": discount,
    "order_status": status,
})
orders = orders.merge(products[["product_id","unit_price","unit_cost"]], on="product_id", how="left")
orders["gross_sales"] = orders["quantity"] * orders["unit_price"]
orders["discount_amount"] = (orders["gross_sales"] * orders["discount_pct"]).round(2)
orders["net_sales"] = (orders["gross_sales"] - orders["discount_amount"]).round(2)
orders["estimated_cost"] = (orders["quantity"] * orders["unit_cost"]).round(2)
orders["estimated_profit"] = (orders["net_sales"] - orders["estimated_cost"]).round(2)

# Introduce a small number of realistic quality issues for cleaning practice.
bad_idx = rng.choice(orders.index, 12, replace=False)
orders.loc[bad_idx[:6], "discount_pct"] = np.nan
orders.loc[bad_idx[6:], "quantity"] = np.nan
orders.to_csv(RAW / "orders.csv", index=False)
customers.to_csv(RAW / "customers.csv", index=False, date_format="%Y-%m-%d")
products.to_csv(RAW / "products.csv", index=False)
print(f"Generated {len(orders):,} order lines, {len(customers):,} customers, {len(products):,} products in {RAW}")
