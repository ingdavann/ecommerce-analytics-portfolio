# E-Commerce Business Intelligence & Sales Analytics

An end-to-end Data Analytics portfolio project. It demonstrates data generation/ingestion, data quality checks, cleaning, exploratory analysis, SQL analytics, KPI design, and an interactive Streamlit dashboard.

## Architecture
![Architecture](docs/ecommerce_pipeline_aws.png)

## Business scenario
An online retailer wants to understand revenue trends, product performance, customer behavior, and regional sales. The analyst turns transaction-level data into actionable recommendations.

## Technology
- Python, Pandas, NumPy
- SQL (SQLite starter database; SQL scripts are portable with minor changes)
- Plotly and Streamlit
- Git/GitHub

## Quick start
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/generate_data.py
python src/analyze.py
streamlit run app.py
```

Open the local Streamlit URL shown in the terminal.

## Dataset
The included synthetic dataset is reproducible and safe to publish. `generate_data.py` creates:
- `orders.csv`: one row per order line
- `customers.csv`: customer profile and segment
- `products.csv`: product catalog

The synthetic data is intentionally designed for analysis practice; do not present it as real company data.

## Business questions
1. How are revenue and order volume changing over time?
2. Which product categories and products contribute the most revenue?
3. Which regions generate the highest sales?
4. What is the average order value (AOV)?
5. Which customer segments contribute the most revenue?
6. What share of orders are returned or cancelled?
7. What actions should management take?

## Project structure
```text
ecommerce-analytics-portfolio/
├── app.py
├── data/raw/                 # generated CSV files
├── reports/                  # generated summary CSVs
├── sql/
│   ├── schema.sql
│   └── business_queries.sql
├── src/
│   ├── generate_data.py
│   └── analyze.py
├── requirements.txt
└── README.md
```

## Data definitions
- Revenue = quantity × unit price after discount, excluding cancelled orders.
- AOV = revenue / distinct completed orders.
- Return rate = returned orders / all non-cancelled orders.
- Profit is simulated as revenue minus estimated product cost. It is an analytical assumption, not audited financial data.

## Suggested portfolio deliverables
- GitHub repository with clean commits
- Dashboard screenshots
- `reports/` summary outputs
- A 1–2 page executive summary describing findings and recommendations
- Short demo video (3–5 minutes)

## Next improvements
- Replace synthetic data with a documented public dataset.
- Load data into PostgreSQL and orchestrate transformations.
- Add automated tests and data-quality checks.
- Deploy the Streamlit dashboard.
