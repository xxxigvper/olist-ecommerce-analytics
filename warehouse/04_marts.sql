USE olist_ecommerce;

CREATE TABLE mart_category_performance AS
SELECT
     COALESCE(NULLIF(TRIM(dp.product_category_name_english), ''), 'unknown') AS category
    ,COUNT(DISTINCT foi.order_id) AS total_orders
    ,COUNT(DISTINCT foi.product_id) AS total_products
    ,COUNT(DISTINCT foi.seller_id) AS total_sellers
    ,SUM(foi.price) AS total_revenue
    ,SUM(foi.freight_value) AS total_freight
    ,SUM(foi.price + foi.freight_value) AS total_gmv
    ,AVG(foi.price) AS avg_item_price
    ,AVG(foi.delivery_days) AS avg_delivery_days
    ,AVG(foi.is_delayed) AS delay_rate
FROM
    olist_ecommerce.fact_order_items foi
LEFT JOIN
    olist_ecommerce.dim_product dp
        ON foi.product_id = dp.product_id
WHERE foi.is_missing_order_info = 0 AND foi.order_status = 'delivered'
GROUP BY
    COALESCE(NULLIF(TRIM(dp.product_category_name_english), ''), 'unknown');

CREATE TABLE mart_customer_performance AS
SELECT
     dc.customer_unique_id
    ,dc.customer_city
    ,dc.customer_state
    ,COUNT(DISTINCT foi.order_id) AS total_orders
    ,SUM(foi.price) AS total_revenue
    ,SUM(foi.freight_value) AS total_freight
    ,SUM(foi.price + foi.freight_value) AS total_gmv
    ,MIN(foi.purchase_date) AS first_purchase_date
    ,MAX(foi.purchase_date) AS last_purchase_date
FROM
    olist_ecommerce.fact_order_items foi
LEFT JOIN
    olist_ecommerce.dim_customer dc
        ON foi.customer_id = dc.customer_id
WHERE foi.is_missing_order_info = 0 AND foi.order_status = 'delivered'
GROUP BY
     dc.customer_unique_id
    ,dc.customer_city
    ,dc.customer_state;

CREATE TABLE mart_delivery_performance AS
SELECT
     dc.customer_state
    ,COALESCE(NULLIF(TRIM(dp.product_category_name_english), ''), 'unknown') AS category
    ,COUNT(DISTINCT foi.order_id) AS total_orders
    ,AVG(foi.delivery_days) AS avg_delivery_days
    ,AVG(foi.delay_days) AS avg_delay_days
    ,AVG(foi.is_delayed) AS delay_rate
    ,SUM(foi.freight_value) AS total_freight
    ,SUM(foi.price) AS total_revenue
    ,SUM(foi.freight_value) / NULLIF(SUM(foi.price), 0) AS freight_to_revenue_ratio
FROM
    olist_ecommerce.fact_order_items foi
LEFT JOIN
    olist_ecommerce.dim_customer dc
        ON foi.customer_id = dc.customer_id
LEFT JOIN
    olist_ecommerce.dim_product dp
        ON foi.product_id = dp.product_id
WHERE foi.is_missing_order_info = 0 AND foi.order_status = 'delivered'
GROUP BY
     dc.customer_state
    ,COALESCE(NULLIF(TRIM(dp.product_category_name_english), ''), 'unknown');

CREATE TABLE mart_review_performance AS
WITH ranked AS (
    SELECT order_id, review_score,
           ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY review_creation_date DESC,
                              review_answer_timestamp DESC, review_id) AS rn
    FROM olist_ecommerce.fact_reviews
    WHERE order_status = 'delivered'
), sales AS (
    SELECT order_id, SUM(price) AS revenue, MAX(delivery_days) AS delivery_days,
           MAX(delay_days) AS delay_days, MAX(is_delayed) AS is_delayed
    FROM olist_ecommerce.fact_order_items
    WHERE order_status = 'delivered'
    GROUP BY order_id
)
SELECT r.review_score, COUNT(*) AS total_reviews,
       AVG(s.delivery_days) AS avg_delivery_days, AVG(s.delay_days) AS avg_delay_days,
       AVG(s.is_delayed) AS delay_rate, SUM(s.revenue) AS total_revenue
FROM ranked r JOIN sales s ON r.order_id COLLATE utf8mb4_0900_ai_ci = s.order_id
WHERE r.rn = 1
GROUP BY r.review_score;

CREATE TABLE mart_sales_monthly AS
SELECT
     d.year
    ,d.month
    ,d.month_name
    ,COUNT(DISTINCT foi.order_id) AS total_orders
    ,COUNT(DISTINCT dc.customer_unique_id) AS total_customers
    ,COUNT(DISTINCT foi.seller_id) AS total_sellers
    ,SUM(foi.price) AS total_revenue
    ,SUM(foi.freight_value) AS total_freight
    ,SUM(foi.price + foi.freight_value) AS total_gmv
    ,AVG(foi.price) AS avg_item_price
    ,SUM(foi.price) / COUNT(DISTINCT foi.order_id) AS aov
    ,SUM(foi.freight_value) / NULLIF(SUM(foi.price), 0) AS freight_to_revenue_ratio
FROM
    olist_ecommerce.fact_order_items foi
LEFT JOIN
    olist_ecommerce.dim_customer dc ON foi.customer_id = dc.customer_id
LEFT JOIN
    olist_ecommerce.dim_date d
        ON foi.purchase_date = d.date_key
WHERE foi.is_missing_order_info = 0 AND foi.order_status = 'delivered'
GROUP BY d.year , d.month , d.month_name;

CREATE TABLE mart_seller_performance AS
SELECT
     foi.seller_id
    ,ds.seller_city
    ,ds.seller_state
    ,COUNT(DISTINCT foi.order_id) AS total_orders
    ,COUNT(DISTINCT foi.product_id) AS total_products
    ,SUM(foi.price) AS total_revenue
    ,SUM(foi.freight_value) AS total_freight
    ,SUM(foi.price + foi.freight_value) AS total_gmv
    ,AVG(foi.delivery_days) AS avg_delivery_days
    ,AVG(foi.is_delayed) AS delay_rate
FROM
    olist_ecommerce.fact_order_items foi
LEFT JOIN
    olist_ecommerce.dim_seller ds
        ON foi.seller_id = ds.seller_id
WHERE foi.is_missing_order_info = 0 AND foi.order_status = 'delivered'
GROUP BY
     foi.seller_id
    ,ds.seller_city
    ,ds.seller_state;
