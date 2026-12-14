USE olist_ecommerce;

CREATE TABLE fact_order_items AS
SELECT
     oi.order_id
    ,oi.order_item_id
    ,o.customer_id
    ,o.order_status
    ,oi.product_id
    ,oi.seller_id
    ,DATE(o.order_purchase_timestamp) AS purchase_date
    ,oi.price
    ,oi.freight_value
    ,o.delivery_days
    ,o.delay_days
    ,o.is_delayed
    ,CASE
        WHEN o.order_id IS NULL THEN 1
        ELSE 0
     END AS is_missing_order_info
FROM
    olist_ecommerce.stg_order_items oi
LEFT JOIN
    olist_ecommerce.stg_orders o
        ON oi.order_id = o.order_id;

CREATE TABLE fact_payments AS
SELECT
     p.order_id
    ,o.customer_id
    ,o.order_status
    ,DATE(o.order_purchase_timestamp) AS date_key
    ,p.payment_sequential
    ,p.payment_type
    ,p.payment_installments
    ,p.payment_value
    ,CASE
        WHEN o.order_id IS NULL THEN 1
        ELSE 0
     END AS is_missing_order_info
FROM
    olist_ecommerce.stg_payments p
LEFT JOIN
    olist_ecommerce.stg_orders o
        ON p.order_id = o.order_id;

CREATE TABLE fact_reviews AS
SELECT
     r.review_id
    ,r.order_id
    ,o.customer_id
    ,o.order_status
    ,DATE(o.order_purchase_timestamp) AS date_key
    ,r.review_score
    ,r.review_comment_title
    ,r.review_comment_message
    ,r.review_creation_date
    ,r.review_answer_timestamp
    ,CASE
        WHEN o.order_id IS NULL THEN 1
        ELSE 0
     END AS is_missing_order_info
FROM
    olist_ecommerce.stg_reviews r
LEFT JOIN
    olist_ecommerce.stg_orders o
        ON r.order_id COLLATE utf8mb4_0900_ai_ci = o.order_id COLLATE utf8mb4_0900_ai_ci;
