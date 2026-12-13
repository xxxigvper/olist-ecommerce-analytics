USE olist_ecommerce;

-- Counts before and after each left join. Missing headers remain flagged.

SELECT 'fact_order_items' AS fact_table, (SELECT COUNT(*) FROM stg_order_items) AS source_rows,
       COUNT(*) AS fact_rows, SUM(is_missing_order_info) AS missing_headers
FROM fact_order_items
UNION ALL
SELECT 'fact_payments' AS fact_table, (SELECT COUNT(*) FROM stg_payments) AS source_rows,
       COUNT(*) AS fact_rows, SUM(is_missing_order_info) AS missing_headers
FROM fact_payments
UNION ALL
SELECT 'fact_reviews' AS fact_table, (SELECT COUNT(*) FROM stg_reviews) AS source_rows,
       COUNT(*) AS fact_rows, SUM(is_missing_order_info) AS missing_headers
FROM fact_reviews;

-- Check key coverage even when an order header is missing.

SELECT 'fact_order_items.customer_id' AS fact_key, 'dim_customer' AS dimension_table,
       SUM(f.customer_id IS NULL) AS null_keys,
       COUNT(DISTINCT IF(d.customer_id IS NULL, f.customer_id, NULL)) AS unmatched_ids,
       SUM(f.customer_id IS NOT NULL AND d.customer_id IS NULL) AS unmatched_rows
FROM fact_order_items f LEFT JOIN dim_customer d ON f.customer_id = d.customer_id
UNION ALL
SELECT 'fact_order_items.purchase_date' AS fact_key, 'dim_date' AS dimension_table,
       SUM(f.purchase_date IS NULL) AS null_keys,
       COUNT(DISTINCT IF(d.date_key IS NULL, f.purchase_date, NULL)) AS unmatched_ids,
       SUM(f.purchase_date IS NOT NULL AND d.date_key IS NULL) AS unmatched_rows
FROM fact_order_items f LEFT JOIN dim_date d ON f.purchase_date = d.date_key
UNION ALL
SELECT 'fact_order_items.product_id' AS fact_key, 'dim_product' AS dimension_table,
       SUM(f.product_id IS NULL) AS null_keys,
       COUNT(DISTINCT IF(d.product_id IS NULL, f.product_id, NULL)) AS unmatched_ids,
       SUM(f.product_id IS NOT NULL AND d.product_id IS NULL) AS unmatched_rows
FROM fact_order_items f LEFT JOIN dim_product d ON f.product_id = d.product_id
UNION ALL
SELECT 'fact_order_items.seller_id' AS fact_key, 'dim_seller' AS dimension_table,
       SUM(f.seller_id IS NULL) AS null_keys,
       COUNT(DISTINCT IF(d.seller_id IS NULL, f.seller_id, NULL)) AS unmatched_ids,
       SUM(f.seller_id IS NOT NULL AND d.seller_id IS NULL) AS unmatched_rows
FROM fact_order_items f LEFT JOIN dim_seller d ON f.seller_id = d.seller_id
UNION ALL
SELECT 'fact_payments.customer_id' AS fact_key, 'dim_customer' AS dimension_table,
       SUM(f.customer_id IS NULL) AS null_keys,
       COUNT(DISTINCT IF(d.customer_id IS NULL, f.customer_id, NULL)) AS unmatched_ids,
       SUM(f.customer_id IS NOT NULL AND d.customer_id IS NULL) AS unmatched_rows
FROM fact_payments f LEFT JOIN dim_customer d ON f.customer_id = d.customer_id
UNION ALL
SELECT 'fact_payments.date_key' AS fact_key, 'dim_date' AS dimension_table,
       SUM(f.date_key IS NULL) AS null_keys,
       COUNT(DISTINCT IF(d.date_key IS NULL, f.date_key, NULL)) AS unmatched_ids,
       SUM(f.date_key IS NOT NULL AND d.date_key IS NULL) AS unmatched_rows
FROM fact_payments f LEFT JOIN dim_date d ON f.date_key = d.date_key
UNION ALL
SELECT 'fact_reviews.customer_id' AS fact_key, 'dim_customer' AS dimension_table,
       SUM(f.customer_id IS NULL) AS null_keys,
       COUNT(DISTINCT IF(d.customer_id IS NULL, f.customer_id, NULL)) AS unmatched_ids,
       SUM(f.customer_id IS NOT NULL AND d.customer_id IS NULL) AS unmatched_rows
FROM fact_reviews f LEFT JOIN dim_customer d ON f.customer_id = d.customer_id
UNION ALL
SELECT 'fact_reviews.date_key' AS fact_key, 'dim_date' AS dimension_table,
       SUM(f.date_key IS NULL) AS null_keys,
       COUNT(DISTINCT IF(d.date_key IS NULL, f.date_key, NULL)) AS unmatched_ids,
       SUM(f.date_key IS NOT NULL AND d.date_key IS NULL) AS unmatched_rows
FROM fact_reviews f LEFT JOIN dim_date d ON f.date_key = d.date_key;

-- Check item sequence in staging and facts. NULL keys also fail these checks.

SELECT 'stg_orders' AS source_table, COUNT(*) - COUNT(DISTINCT order_id) AS excess_or_null_keys FROM stg_orders
UNION ALL
SELECT 'stg_order_items' AS source_table, COUNT(*) - COUNT(DISTINCT order_id, order_item_id) AS excess_or_null_keys FROM stg_order_items
UNION ALL
SELECT 'fact_order_items', COUNT(*) - COUNT(DISTINCT order_id, order_item_id) FROM fact_order_items
UNION ALL
SELECT 'fact_payments' AS source_table, COUNT(*) - COUNT(DISTINCT order_id, payment_sequential) AS excess_or_null_keys FROM fact_payments
UNION ALL
SELECT 'fact_reviews' AS source_table, COUNT(*) - COUNT(DISTINCT order_id, review_id) AS excess_or_null_keys FROM fact_reviews;

-- Measure the impact on the Q1-Q3 sales population.
SELECT COUNT(*) AS eligible_lines,
       SUM(p.product_id IS NULL) AS missing_product_lines,
       SUM(s.seller_id IS NULL) AS missing_seller_lines,
       SUM(IF(s.seller_id IS NULL, f.price, 0)) AS revenue_without_seller_attributes
FROM fact_order_items f
LEFT JOIN dim_product p USING (product_id)
LEFT JOIN dim_seller s USING (seller_id)
WHERE f.is_missing_order_info = 0 AND f.order_status = 'delivered';

-- Compare these counts with distinct IDs from the corresponding cleaned files.
SELECT 'orders' AS entity, COUNT(*) AS staged_rows, COUNT(DISTINCT order_id) AS distinct_ids FROM stg_orders
UNION ALL
SELECT 'products', COUNT(*), COUNT(DISTINCT product_id) FROM stg_products
UNION ALL
SELECT 'sellers', COUNT(*), COUNT(DISTINCT seller_id) FROM stg_sellers;

-- Both counts should be zero. Preserve physical measurements as observed.
SELECT SUM(NOT (d.product_category_name <=> COALESCE(NULLIF(TRIM(p.product_category_name),''),'unknown'))
        OR NOT (d.product_category_name_english <=> COALESCE(NULLIF(TRIM(p.product_category_name_english),''),'unknown'))) AS category_mismatches,
       SUM(NOT (d.product_weight_g <=> p.product_weight_g)
        OR NOT (d.product_length_cm <=> p.product_length_cm)
        OR NOT (d.product_height_cm <=> p.product_height_cm)
        OR NOT (d.product_width_cm <=> p.product_width_cm)) AS measurement_mismatches
FROM stg_products p JOIN dim_product d USING (product_id);
