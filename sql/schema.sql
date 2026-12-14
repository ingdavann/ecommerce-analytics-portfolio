-- Starter relational schema. Run in PostgreSQL or adapt to your SQL engine.
CREATE TABLE customers (
  customer_id VARCHAR(10) PRIMARY KEY,
  customer_name VARCHAR(100),
  region VARCHAR(80),
  segment VARCHAR(40),
  signup_date DATE
);
CREATE TABLE products (
  product_id VARCHAR(10) PRIMARY KEY,
  product_name VARCHAR(120),
  category VARCHAR(80),
  unit_price NUMERIC(12,2),
  unit_cost NUMERIC(12,2)
);
CREATE TABLE orders (
  order_id VARCHAR(12) PRIMARY KEY,
  order_date DATE,
  customer_id VARCHAR(10) REFERENCES customers(customer_id),
  product_id VARCHAR(10) REFERENCES products(product_id),
  quantity INTEGER,
  discount_pct NUMERIC(5,2),
  order_status VARCHAR(20),
  unit_price NUMERIC(12,2),
  unit_cost NUMERIC(12,2)
);
