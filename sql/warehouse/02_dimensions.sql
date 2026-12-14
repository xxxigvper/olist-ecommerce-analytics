USE olist_ecommerce;

CREATE TABLE dim_customer AS
SELECT
     customer_id
    ,customer_unique_id
    ,customer_zip_code_prefix
    ,customer_city
    ,customer_state
FROM
    olist_ecommerce.stg_customers;

ALTER TABLE dim_customer ADD PRIMARY KEY (customer_id);

CREATE TABLE dim_date AS
SELECT DISTINCT
     DATE(order_purchase_timestamp) AS date_key
    ,YEAR(order_purchase_timestamp) AS year
    ,QUARTER(order_purchase_timestamp) AS quarter
    ,MONTH(order_purchase_timestamp) AS month
    ,MONTHNAME(order_purchase_timestamp) AS month_name
    ,DAY(order_purchase_timestamp) AS day
    ,DAYNAME(order_purchase_timestamp) AS weekday_name
    ,WEEK(order_purchase_timestamp) AS week_of_year
FROM olist_ecommerce.stg_orders
WHERE order_purchase_timestamp IS NOT NULL;

ALTER TABLE dim_date ADD PRIMARY KEY (date_key);

CREATE TABLE dim_product AS
SELECT
     product_id
    ,COALESCE(NULLIF(TRIM(product_category_name), ''), 'unknown') AS product_category_name
    ,COALESCE(NULLIF(TRIM(product_category_name_english), ''), 'unknown') AS product_category_name_english
    ,product_weight_g
    ,product_length_cm
    ,product_height_cm
    ,product_width_cm
FROM
    olist_ecommerce.stg_products;

ALTER TABLE dim_product ADD PRIMARY KEY (product_id);

CREATE TABLE dim_seller AS
SELECT
     seller_id
    ,seller_zip_code_prefix
    ,seller_city
    ,seller_state
FROM olist_ecommerce.stg_sellers;

ALTER TABLE dim_seller ADD PRIMARY KEY (seller_id);
