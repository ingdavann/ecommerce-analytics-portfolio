from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "reports"
OUT.mkdir(exist_ok=True)

orders = pd.read_csv(RAW / "orders.csv", parse_dates=["order_date"])
customers = pd.read_csv(RAW / "customers.csv", parse_dates=["signup_date"])
products = pd.read_csv(RAW / "products.csv")

# Quality checks and cleaning
orders = orders.drop_duplicates(subset=["order_id"]).copy()
orders["quantity"] = orders["quantity"].fillna(1).clip(lower=1)
orders["discount_pct"] = orders["discount_pct"].fillna(0).clip(0, .8)
orders = orders.merge(customers[["customer_id","region","segment"]], on="customer_id", how="left")
orders = orders.merge(products[["product_id","product_name","category"]], on="product_id", how="left")
orders["net_sales"] = orders["quantity"] * orders["unit_price"] * (1 - orders["discount_pct"])
orders["estimated_profit"] = orders["net_sales"] - orders["estimated_cost"]
orders["month"] = orders["order_date"].dt.to_period("M").astype(str)

valid = orders[orders["order_status"] != "Cancelled"].copy()
completed = orders[orders["order_status"] == "Completed"].copy()

monthly = completed.groupby("month", as_index=False).agg(
    revenue=("net_sales","sum"), orders=("order_id","nunique"),
    profit=("estimated_profit","sum")
)
category = completed.groupby("category", as_index=False).agg(
    revenue=("net_sales","sum"), profit=("estimated_profit","sum"),
    units=("quantity","sum")
).sort_values("revenue", ascending=False)
region = completed.groupby("region", as_index=False).agg(
    revenue=("net_sales","sum"), orders=("order_id","nunique")
).sort_values("revenue", ascending=False)
segment = completed.groupby("segment", as_index=False).agg(
    revenue=("net_sales","sum"), customers=("customer_id","nunique")
).sort_values("revenue", ascending=False)

kpis = {
    "total_revenue": round(completed["net_sales"].sum(),2),
    "total_orders": int(completed["order_id"].nunique()),
    "average_order_value": round(completed["net_sales"].sum()/max(completed["order_id"].nunique(),1),2),
    "estimated_profit": round(completed["estimated_profit"].sum(),2),
    "return_rate_pct": round((orders["order_status"].eq("Returned").sum()/max(valid.shape[0],1))*100,2),
    "cancelled_orders": int(orders["order_status"].eq("Cancelled").sum())
}
pd.DataFrame([kpis]).to_csv(OUT/"kpis.csv", index=False)
monthly.to_csv(OUT/"monthly_performance.csv", index=False)
category.to_csv(OUT/"category_performance.csv", index=False)
region.to_csv(OUT/"regional_performance.csv", index=False)
segment.to_csv(OUT/"segment_performance.csv", index=False)
print("Analysis complete. KPI summary:")
for key, value in kpis.items():
    print(f"  {key}: {value}")
