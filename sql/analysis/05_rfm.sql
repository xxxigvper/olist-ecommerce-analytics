-- One row per buyer. Use the day after the last observed delivered purchase.
WITH buyers AS (
    SELECT c.customer_unique_id, MAX(f.purchase_date) AS last_visit,
           COUNT(DISTINCT f.purchase_date) AS visits,
           SUM(f.price) AS revenue
    FROM fact_order_items f JOIN dim_customer c USING (customer_id)
    WHERE f.order_status = 'delivered'
    GROUP BY c.customer_unique_id
)
SELECT DATEDIFF(MAX(last_visit) OVER (), last_visit) + 1 AS recency_days,
       visits, revenue FROM buyers;
