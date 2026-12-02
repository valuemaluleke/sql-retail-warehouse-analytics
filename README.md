# Relational Database & SQL Warehouse Analytics

A normalized relational database implementation and analytical SQL reporting engine built with **SQLite** and **Python (Pandas)**.

## Database Architecture & SQL Techniques
- **Normalized Schema (3NF):** Designed `customers`, `products`, and `orders` tables with enforced `PRIMARY KEY` and `FOREIGN KEY` constraints.
- **Query Optimization:** Created B-tree indexes on foreign keys and date columns (`idx_orders_customer`, `idx_orders_product`, `idx_orders_date`).
- **Analytical SQL:** Implemented multi-table `JOIN`s, Common Table Expressions (`WITH`), aggregate functions (`SUM`, `COUNT`, `AVG`), and window functions (`RANK() OVER`) to rank provincial revenue and segment performance.

## Files
- `schema_and_queries.sql`: Standalone DDL schema definitions and analytical SQL queries.
- `analytics_db.py`: Python script that builds `retail_analytics.db`, seeds records, executes analytical queries, and exports results.
- `SQL_ANALYSIS_OUTPUT.md`: Generated analytical summary tables.

## How to Run
```bash
pip install pandas tabulate
python analytics_db.py