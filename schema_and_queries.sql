-- 1. Normalized Relational Schema (3NF)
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

-- Indexes for Join & Filter Optimization
CREATE INDEX idx_orders_customer ON orders(customer_id);
CREATE INDEX idx_orders_product ON orders(product_id);
CREATE INDEX idx_orders_date ON orders(order_date);

-- 2. Analytical Query: Provincial Revenue Ranking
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

-- 3. Analytical Query: Category Performance by Customer Segment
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