-- Run once on an empty MySQL 8 schema. Load cleaned CSVs before step 02.

CREATE DATABASE IF NOT EXISTS olist_ecommerce CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;

USE olist_ecommerce;

CREATE TABLE stg_customers (
    `customer_id` varchar(50),
    `customer_unique_id` varchar(50),
    `customer_zip_code_prefix` int,
    `customer_city` varchar(100),
    `customer_state` varchar(10)
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE stg_order_items (
    `order_id` varchar(50),
    `order_item_id` int,
    `product_id` varchar(50),
    `seller_id` varchar(50),
    `shipping_limit_date` datetime,
    `price` decimal(12,2),
    `freight_value` decimal(12,2)
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE stg_orders (
    `order_id` varchar(50),
    `customer_id` varchar(50),
    `order_status` varchar(50),
    `order_purchase_timestamp` datetime,
    `order_approved_at` datetime,
    `order_delivered_carrier_date` datetime,
    `order_delivered_customer_date` datetime,
    `order_estimated_delivery_date` datetime,
    `delivery_days` int,
    `estimated_delivery_days` int,
    `delay_days` int,
    `is_delayed` int,
    `purchase_year` int,
    `purchase_month` int,
    `purchase_date` date,
    `purchase_quarter` int,
    `purchase_day` int,
    `purchase_weekday` varchar(20),
    `purchase_hour` int
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE stg_payments (
    `order_id` varchar(50),
    `payment_sequential` int,
    `payment_type` varchar(50),
    `payment_installments` int,
    `payment_value` decimal(12,2)
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE stg_products (
    `product_id` varchar(50),
    `product_category_name` varchar(100),
    `product_name_lenght` int,
    `product_description_lenght` int,
    `product_photos_qty` int,
    `product_weight_g` int,
    `product_length_cm` int,
    `product_height_cm` int,
    `product_width_cm` int,
    `product_category_name_english` varchar(100)
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE stg_reviews (
    `review_id` varchar(50),
    `order_id` varchar(50),
    `review_score` int,
    `review_comment_title` text,
    `review_comment_message` text,
    `review_creation_date` datetime,
    `review_answer_timestamp` datetime
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE stg_sellers (
    `seller_id` varchar(50),
    `seller_zip_code_prefix` int,
    `seller_city` varchar(100),
    `seller_state` varchar(10)
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
