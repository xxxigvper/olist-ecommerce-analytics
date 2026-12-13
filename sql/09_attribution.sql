-- How much seller revenue can be associated with a single seller's order reviews?
-- Output one row per seller. Keep the multi-seller balance for reconciliation with Q8.
WITH attribution AS (
    SELECT order_id, COUNT(DISTINCT seller_id) AS sellers
    FROM fact_order_items WHERE order_status = 'delivered'
    GROUP BY order_id
)
SELECT f.seller_id AS seller,
       SUM(IF(a.sellers = 1, f.price, 0)) AS single_sales,
       SUM(IF(a.sellers > 1, f.price, 0)) AS shared_sales
FROM fact_order_items f JOIN attribution a USING (order_id)
WHERE f.order_status = 'delivered'
GROUP BY f.seller_id;
