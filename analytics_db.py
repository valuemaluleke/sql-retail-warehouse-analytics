import sqlite3
import pandas as pd

conn = sqlite3.connect("retail_analytics.db")
cursor = conn.cursor()

# 1. Create Normalized Relational Schema & Indexes
cursor.executescript("""
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS products;

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    full_name TEXT NOT NULL,
    province TEXT NOT NULL,
    segment TEXT NOT NULL
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    unit_price REAL NOT NULL
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    order_date TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

CREATE INDEX idx_orders_customer ON orders(customer_id);
CREATE INDEX idx_orders_product ON orders(product_id);
CREATE INDEX idx_orders_date ON orders(order_date);
""")

# 2. Populate Sample Records
customers = [
    (1, "Thabo Mokoena", "Gauteng", "Enterprise"),
    (2, "Naledi Khumalo", "KwaZulu-Natal", "SME"),
    (3, "Sipho Ndlovu", "Gauteng", "Retail"),
    (4, "Lerato Molefe", "Western Cape", "Enterprise"),
    (5, "Zanele Dlamini", "KwaZulu-Natal", "Retail")
]
products = [
    (101, "Cloud Server Node", "Infrastructure", 12500.00),
    (102, "BI Analytics License", "Software", 4200.00),
    (103, "Security Audit Pack", "Cybersecurity", 8900.00),
    (104, "Managed SQL Storage", "Infrastructure", 6100.00)
]
orders = [
    (1001, 1, 101, "2026-08-05", 2),
    (1002, 2, 102, "2026-08-12", 5),
    (1003, 1, 103, "2026-09-01", 1),
    (1004, 4, 101, "2026-09-14", 3),
    (1005, 3, 104, "2026-10-03", 4),
    (1006, 5, 102, "2026-10-19", 2),
    (1007, 4, 103, "2026-11-02", 2),
    (1008, 2, 104, "2026-11-15", 3)
]

cursor.executemany("INSERT INTO customers VALUES (?, ?, ?, ?)", customers)
cursor.executemany("INSERT INTO products VALUES (?, ?, ?, ?)", products)
cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", orders)
conn.commit()

# 3. Execute Analytical SQL Queries
query_province = """
WITH OrderTotals AS (
    SELECT 
        c.province,
        c.segment,
        p.category,
        (o.quantity * p.unit_price) AS line_revenue
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    JOIN products p ON o.product_id = p.product_id
)
SELECT 
    province,
    COUNT(*) AS total_orders,
    SUM(line_revenue) AS total_revenue_zar,
    ROUND(AVG(line_revenue), 2) AS avg_order_value_zar,
    RANK() OVER (ORDER BY SUM(line_revenue) DESC) AS revenue_rank
FROM OrderTotals
GROUP BY province;
"""

query_segment = """
SELECT 
    c.segment,
    p.category,
    SUM(o.quantity) AS units_sold,
    SUM(o.quantity * p.unit_price) AS category_revenue_zar
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN products p ON o.product_id = p.product_id
GROUP BY c.segment, p.category
ORDER BY category_revenue_zar DESC;
"""

df_province = pd.read_sql_query(query_province, conn)
df_segment = pd.read_sql_query(query_segment, conn)

with open("SQL_ANALYSIS_OUTPUT.md", "w", encoding="utf-8") as f:
    f.write("# Relational SQL Analytics Results\n\n")
    f.write("## 1. Revenue by Province (CTE & Window Function)\n\n")
    f.write(df_province.to_markdown(index=False) + "\n\n")
    f.write("## 2. Category Revenue by Customer Segment\n\n")
    f.write(df_segment.to_markdown(index=False) + "\n")

conn.close()
print("Database built and SQL_ANALYSIS_OUTPUT.md generated successfully!")