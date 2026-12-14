-- Existing Olist warehouse only. Source labels remain available in stg_products.
-- LIMIT covers the entire table and allows this scoped update in safe-update mode.
UPDATE olist_ecommerce.dim_product
SET product_category_name = COALESCE(NULLIF(TRIM(product_category_name), ''), 'unknown'),
    product_category_name_english = COALESCE(NULLIF(TRIM(product_category_name_english), ''), 'unknown')
WHERE NULLIF(TRIM(product_category_name), '') IS NULL
   OR NULLIF(TRIM(product_category_name_english), '') IS NULL
   OR LENGTH(product_category_name) <> LENGTH(TRIM(product_category_name))
   OR LENGTH(product_category_name_english) <> LENGTH(TRIM(product_category_name_english))
LIMIT 4294967295;

SELECT COUNT(*) AS products, SUM(product_category_name='unknown') AS unknown_pt,
       SUM(product_category_name_english='unknown') AS unknown_en
FROM olist_ecommerce.dim_product;
