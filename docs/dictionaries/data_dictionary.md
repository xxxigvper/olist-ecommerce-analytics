# Data dictionary

[Portfolio](../../README.md) · [KPI dictionary](kpi_dictionary.md) · [Model](../../model/olist.dbml) · [Warehouse guide](../../sql/warehouse/README.md)

The [Olist source](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) contains nine files. The [notebook](../../notebook/data_cleansing.ipynb) merges the category lookup into products. Geolocation remains a separate local export because joining repeated coordinates by ZIP prefix would multiply sales. The other seven exports populate staging. All money is in BRL. Timestamps retain source clock time.

## Staging and source fields

[SQL types and column order](../../sql/warehouse/01_staging.sql) · [CSV checks](../../sql/warehouse/verify_staging.py)

| Table | One row per | Key | Fields and meaning |
|---|---|---|---|
| stg_orders | Order | order_id | customer_id links to an order-specific customer record. order_status records the final observed status. Dates and derived fields are defined below. |
| stg_order_items | Line within an order | order_id + order_item_id | product_id and seller_id identify the listing and seller. price is product value, freight_value is allocated shipping, shipping_limit_date is the seller dispatch deadline. |
| stg_customers | Customer record | customer_id | customer_unique_id links purchases to a buyer. customer_city, customer_state and customer_zip_code_prefix describe the destination. |
| stg_sellers | Seller | seller_id | seller_city, seller_state and seller_zip_code_prefix describe the seller location. A ZIP prefix is a geographic code, stored as an integer without leading zeros. |
| stg_products | Product | product_id | product_category_name is Portuguese. product_category_name_english comes from the translation lookup. product_name_lenght and product_description_lenght retain the source spelling. product_photos_qty counts images. product_weight_g is grams, product_length_cm, product_width_cm and product_height_cm are centimetres. |
| stg_payments | Payment entry | order_id + payment_sequential | payment_type is the method, payment_installments counts scheduled payments, payment_value is the value of this payment entry. |
| stg_reviews | Review linked to an order | order_id + review_id | review_score is 1–5 stars. review_comment_title and review_comment_message are optional. review_creation_date records survey creation and review_answer_timestamp records the response. |

### Order dates

| Fields | Definition |
|---|---|
| order_purchase_timestamp, order_approved_at | Purchase and approval times |
| order_delivered_carrier_date, order_delivered_customer_date | Carrier handoff and actual customer receipt |
| order_estimated_delivery_date | Promised delivery date |
| purchase_date, purchase_year, purchase_quarter, purchase_month, purchase_day, purchase_weekday, purchase_hour | Calendar values from purchase time. Day is day of month and hour is 0–23. |
| delivery_days, estimated_delivery_days | Whole 24-hour periods from purchase to receipt or estimate. Q6 recomputes fractional days from timestamps. |
| delay_days, is_delayed | Actual calendar date minus promised date. Positive means late (1), zero or negative means on time (0). Missing timing leaves both measures NULL. |

## Dimensions and facts

| Table | Key and use |
|---|---|
| dim_customer | customer_id is unique. Count customer_unique_id across orders for buyer metrics. |
| dim_date | date_key is an observed purchase date. year, quarter, month, month_name, day, weekday_name and week_of_year come from MySQL calendar functions. Missing dates do not represent zero demand. |
| dim_product | product_id is unique. Trim both category labels and replace NULL or empty labels with `unknown`. Keep missing measurements NULL. |
| dim_seller | seller_id is unique. Use seller_state with customer_state for route comparisons. |
| fact_order_items | One order_id and order_item_id pair. Links directly to all four dimensions via customer_id, purchase_date, product_id and seller_id. |
| fact_payments | One order_id and payment_sequential pair. date_key refers to purchase. |
| fact_reviews | One order_id and review_id pair. date_key refers to purchase. Q7 and Q9 select one review per order. |

All three facts retain all statuses. is_missing_order_info equals 1 if the staged order header is absent. Aggregate facts to order level before combining payments, reviews and sales. The eight model links are logical joins. [Validation SQL](../../sql/warehouse/05_checks.sql) checks coverage.

### Missing category policy

Staging preserves 610 missing Portuguese labels. A further 13 products lack translations, giving 623 missing English labels. These counts overlap. Q2 keeps all sales in the denominator and uses one unknown group. Q10 requires one known category for its within-category comparison. Two products lack physical measurements. Replacing them with zero would bias averages.

## Reporting marts

All six marts use delivered orders. For metric formulas see the [KPI dictionary](kpi_dictionary.md).

| Table | Grain | Interpretation |
|---|---|---|
| mart_sales_monthly | Purchase year × month | Sales, GMV, distinct orders, buyers and sellers. Monthly unique counts cannot be summed to annual uniques. |
| mart_category_performance | English category | Orders spanning categories count in each. Sales are additive. |
| mart_customer_performance | Buyer × city × state | A buyer can appear in several locations. |
| mart_delivery_performance | Customer state × category | Delay and lead-time averages weight item lines. |
| mart_review_performance | Latest review score | One reviewed order per observation after item aggregation. |
| mart_seller_performance | Seller × seller location | Each seller receives its own item sales. Averages weight lines. |

The [analysis guide](../../README.md#analysis-guide) maps each question to its SQL and exported tables. Order-level and buyer-level intermediate records stay local.
