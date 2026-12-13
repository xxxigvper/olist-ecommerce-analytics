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
), gaps AS (
    SELECT DATE_FORMAT(first_date,'%Y-%m-01') AS cohort_month,
           DATEDIFF(second_date, first_date) AS gap_days
    FROM buyers
    WHERE first_date <= DATE_SUB('2018-07-31', INTERVAL 90 DAY)
)
SELECT cohort_month, COUNT(*) AS buyers,
       COUNT(IF(gap_days BETWEEN 1 AND 30,1,NULL)) AS days_01_30,
       COUNT(IF(gap_days BETWEEN 31 AND 60,1,NULL)) AS days_31_60,
       COUNT(IF(gap_days BETWEEN 61 AND 90,1,NULL)) AS days_61_90,
       ROUND(100*AVG(IF(gap_days<=90,1,0)),2) AS repeat_90d_pct
FROM gaps GROUP BY cohort_month ORDER BY cohort_month;
