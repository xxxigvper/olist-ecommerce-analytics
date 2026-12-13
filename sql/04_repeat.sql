-- Q4. Repeat purchases on distinct dates, with 90 days of follow-up.
WITH visits AS (
    SELECT DISTINCT c.customer_unique_id, f.purchase_date
    FROM olist_ecommerce.fact_order_items f
    JOIN olist_ecommerce.dim_customer c USING (customer_id)
    WHERE f.is_missing_order_info = 0 AND f.order_status = 'delivered'
      AND f.purchase_date <= '2018-07-31'
), ranked AS (
    SELECT customer_unique_id, purchase_date,
           ROW_NUMBER() OVER (
               PARTITION BY customer_unique_id ORDER BY purchase_date
           ) AS rn
    FROM visits
), buyers AS (
    SELECT customer_unique_id,
           MIN(purchase_date) AS first_date,
           MAX(CASE WHEN rn = 2 THEN purchase_date END) AS second_date
    FROM ranked
    GROUP BY customer_unique_id
), periods AS (
    SELECT 30 AS days_after_first UNION ALL SELECT 60 UNION ALL SELECT 90
)
SELECT days_after_first, COUNT(*) AS eligible_buyers,
       COUNT(CASE WHEN DATEDIFF(second_date, first_date) <= days_after_first THEN 1 END) AS repeat_buyers,
       ROUND(100 * AVG(IF(DATEDIFF(second_date, first_date) <= days_after_first, 1, 0)), 2) AS repeat_pct
FROM buyers CROSS JOIN periods
WHERE first_date <= DATE_SUB('2018-07-31', INTERVAL 90 DAY)
GROUP BY days_after_first
ORDER BY days_after_first;
