-- Q7 and Q9 share one latest review per order. Only attribute single-seller orders.
WITH ranked AS (
    SELECT order_id, review_score, review_answer_timestamp,
           ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY review_creation_date DESC,
                              review_answer_timestamp DESC, review_id) AS rn
    FROM fact_reviews WHERE order_status = 'delivered'
), sales AS (
    SELECT order_id, IF(COUNT(DISTINCT seller_id)=1, MIN(seller_id), NULL) AS seller,
           SUM(price) AS revenue
    FROM fact_order_items WHERE order_status = 'delivered' GROUP BY order_id
)
SELECT s.seller, s.revenue, o.delay_days, r.review_score AS score,
       r.review_answer_timestamp >= o.order_delivered_customer_date AS after_delivery
FROM sales s JOIN stg_orders o USING (order_id)
LEFT JOIN ranked r ON r.order_id COLLATE utf8mb4_0900_ai_ci = o.order_id AND r.rn = 1;
