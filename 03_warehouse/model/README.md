# Olist warehouse model

[Portfolio](../../README.md) · [Warehouse guide](../README.md) · [Data dictionary](../data_dictionary.md) · [Mermaid source](olist.mmd)

Three star schemas share the customer and purchase date dimensions. Together they form a **fact constellation**. Product and seller describe individual order items.

## Entity relationships

Read each line from a dimension to a fact. A dimension row can match many fact rows. A fact row can match zero or one row in each linked dimension. MySQL enforces the four primary keys. The eight dotted lines show logical joins without enforced foreign keys.

```mermaid
erDiagram
    dim_customer |o..o{ fact_order_items : "customer_id"
    dim_date |o..o{ fact_order_items : "purchase_date"
    dim_product |o..o{ fact_order_items : "product_id"
    dim_seller |o..o{ fact_order_items : "seller_id"
    dim_customer |o..o{ fact_payments : "customer_id"
    dim_date |o..o{ fact_payments : "date_key"
    dim_customer |o..o{ fact_reviews : "customer_id"
    dim_date |o..o{ fact_reviews : "date_key"

    dim_customer {
        varchar(50) customer_id PK
        varchar(50) customer_unique_id
        int customer_zip_code_prefix
        varchar(100) customer_city
        varchar(10) customer_state
    }

    dim_date {
        date date_key PK
        year year
        int quarter
        int month
        varchar(9) month_name
        int day
        varchar(9) weekday_name
        int week_of_year
    }

    dim_product {
        varchar(50) product_id PK
        varchar(100) product_category_name
        varchar(100) product_category_name_english
        int product_weight_g
        int product_length_cm
        int product_height_cm
        int product_width_cm
    }

    dim_seller {
        varchar(50) seller_id PK
        int seller_zip_code_prefix
        varchar(100) seller_city
        varchar(10) seller_state
    }

    fact_order_items {
        varchar(50) order_id
        int order_item_id
        varchar(50) customer_id
        varchar(50) order_status
        varchar(50) product_id
        varchar(50) seller_id
        date purchase_date "joins dim_date.date_key"
        decimal price "DECIMAL(12,2)"
        decimal freight_value "DECIMAL(12,2)"
        int delivery_days
        int delay_days
        int is_delayed
        int is_missing_order_info "NOT NULL"
    }

    fact_payments {
        varchar(50) order_id
        varchar(50) customer_id
        varchar(50) order_status
        date date_key
        int payment_sequential
        varchar(50) payment_type
        int payment_installments
        decimal payment_value "DECIMAL(12,2)"
        int is_missing_order_info "NOT NULL"
    }

    fact_reviews {
        varchar(50) review_id
        varchar(50) order_id
        varchar(50) customer_id
        varchar(50) order_status
        date date_key
        int review_score
        text review_comment_title
        text review_comment_message
        datetime review_creation_date
        datetime review_answer_timestamp
        int is_missing_order_info "NOT NULL"
    }
```

## Choosing the right table

| Question | Fact table | One row per | Columns identifying a row in this snapshot |
|---|---|---|---|
| What sold and who fulfilled it? | `fact_order_items` | Item line | `order_id`, `order_item_id` |
| How did customers pay? | `fact_payments` | Payment sequence | `order_id`, `payment_sequential` |
| How did customers rate orders? | `fact_reviews` | Order and review pair | `order_id`, `review_id` |

**Avoid double counting.** An order with three items and two payments produces six rows in a direct join on `order_id`. Aggregate each fact to one row per order before combining totals.

**Choose the right date and customer.** All three links to `dim_date` use the purchase date. Use `review_creation_date` for review timing and `dim_customer.customer_unique_id` to track buyers across purchases.

[Dimension SQL](../02_dimensions.sql) · [Fact SQL](../03_facts.sql) · [Reporting marts](../04_marts.sql) · [Validation queries](../05_checks.sql)
