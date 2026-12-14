-- Collapse item lines before assigning an order to a route.
WITH routes AS (
    SELECT f.order_id, COUNT(DISTINCT f.seller_id) AS sellers,
           MAX(s.seller_state) AS origin, MAX(c.customer_state) AS destination
    FROM fact_order_items f
    JOIN dim_customer c USING (customer_id)
    JOIN dim_seller s USING (seller_id)
    WHERE f.order_status = 'delivered'
    GROUP BY f.order_id
)
SELECT CASE WHEN sellers > 1 THEN 'Multi-seller'
            WHEN origin = destination THEN 'Same state' ELSE 'Interstate' END AS route,
       TIMESTAMPDIFF(SECOND,order_purchase_timestamp,order_delivered_customer_date)/86400.0 AS days,
       DATEDIFF(order_estimated_delivery_date, order_purchase_timestamp) AS promised,
       is_delayed AS late
FROM routes JOIN stg_orders USING (order_id);
