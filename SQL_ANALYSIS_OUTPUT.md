# Relational SQL Analytics Results

## 1. Revenue by Province (CTE & Window Function)

| province      |   total_orders |   total_revenue_zar |   avg_order_value_zar |   revenue_rank |
|:--------------|---------------:|--------------------:|----------------------:|---------------:|
| Gauteng       |              3 |               58300 |               19433.3 |              1 |
| Western Cape  |              2 |               55300 |               27650   |              2 |
| KwaZulu-Natal |              3 |               47700 |               15900   |              3 |

## 2. Category Revenue by Customer Segment

| segment    | category       |   units_sold |   category_revenue_zar |
|:-----------|:---------------|-------------:|-----------------------:|
| Enterprise | Infrastructure |            5 |                  62500 |
| Enterprise | Cybersecurity  |            3 |                  26700 |
| Retail     | Infrastructure |            4 |                  24400 |
| SME        | Software       |            5 |                  21000 |
| SME        | Infrastructure |            3 |                  18300 |
| Retail     | Software       |            2 |                   8400 |
