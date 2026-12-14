from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
st.set_page_config(page_title="E-Commerce Analytics", page_icon="📊", layout="wide")

@st.cache_data
def load_data():
    orders = pd.read_csv(RAW/"orders.csv", parse_dates=["order_date"])
    customers = pd.read_csv(RAW/"customers.csv")
    products = pd.read_csv(RAW/"products.csv")
    orders = orders.drop_duplicates("order_id")
    orders["quantity"] = orders["quantity"].fillna(1).clip(lower=1)
    orders["discount_pct"] = orders["discount_pct"].fillna(0).clip(0,.8)
    orders = orders.merge(customers[["customer_id","region","segment"]], on="customer_id", how="left")
    orders = orders.merge(products[["product_id","product_name","category"]], on="product_id", how="left")
    orders["revenue"] = orders["quantity"] * orders["unit_price"] * (1-orders["discount_pct"])
    orders["profit"] = orders["revenue"] - orders["estimated_cost"]
    return orders

st.title("E-Commerce Business Intelligence")
st.caption("Interactive sales, product, customer, and regional performance analysis")
if not (RAW/"orders.csv").exists():
    st.warning("Dataset not found. Run `python src/generate_data.py` first.")
    st.stop()

df = load_data()
df = df[df["order_status"] == "Completed"].copy()
min_date, max_date = df.order_date.min().date(), df.order_date.max().date()
with st.sidebar:
    st.header("Dashboard filters")
    date_range = st.date_input("Order date range", value=(min_date,max_date), min_value=min_date, max_value=max_date)
    regions = st.multiselect("Region", sorted(df.region.dropna().unique()), default=sorted(df.region.dropna().unique()))
    categories = st.multiselect("Category", sorted(df.category.dropna().unique()), default=sorted(df.category.dropna().unique()))

if isinstance(date_range, tuple) and len(date_range)==2:
    df = df[df.order_date.dt.date.between(date_range[0],date_range[1])]
df = df[df.region.isin(regions) & df.category.isin(categories)]
revenue = df.revenue.sum()
order_count = df.order_id.nunique()
aov = revenue/order_count if order_count else 0
profit = df.profit.sum()
margin = profit/revenue*100 if revenue else 0

c1,c2,c3,c4 = st.columns(4)
c1.metric("Revenue", f"${revenue:,.0f}")
c2.metric("Completed orders", f"{order_count:,}")
c3.metric("Average order value", f"${aov:,.2f}")
c4.metric("Estimated profit margin", f"{margin:.1f}%")

monthly = df.assign(month=df.order_date.dt.to_period("M").astype(str)).groupby("month",as_index=False).agg(revenue=("revenue","sum"),orders=("order_id","nunique"))
left,right = st.columns(2)
with left:
    st.subheader("Revenue trend")
    st.plotly_chart(px.line(monthly,x="month",y="revenue",markers=True,title="Monthly revenue"),use_container_width=True)
with right:
    st.subheader("Revenue by category")
    cat = df.groupby("category",as_index=False).revenue.sum().sort_values("revenue",ascending=False)
    st.plotly_chart(px.bar(cat,x="category",y="revenue",color="category",title="Category contribution"),use_container_width=True)

left,right = st.columns(2)
with left:
    st.subheader("Regional performance")
    reg = df.groupby("region",as_index=False).revenue.sum().sort_values("revenue",ascending=False)
    st.plotly_chart(px.bar(reg,x="region",y="revenue",title="Revenue by region"),use_container_width=True)
with right:
    st.subheader("Customer segment")
    seg = df.groupby("segment",as_index=False).revenue.sum()
    st.plotly_chart(px.pie(seg,names="segment",values="revenue",hole=.45,title="Revenue by customer segment"),use_container_width=True)

st.subheader("Top 10 products")
top = df.groupby("product_name",as_index=False).agg(revenue=("revenue","sum"),units=("quantity","sum")).sort_values("revenue",ascending=False).head(10)
st.dataframe(top, use_container_width=True, hide_index=True)
st.download_button("Download filtered data (CSV)", df.to_csv(index=False).encode("utf-8"), "filtered_sales.csv", "text/csv")
