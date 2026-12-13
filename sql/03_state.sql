WITH sales AS (
    SELECT c.customer_state AS state_code,
           YEAR(f.purchase_date) AS yr,
           COUNT(DISTINCT f.order_id) AS orders,
           SUM(f.price) AS revenue
    FROM olist_ecommerce.fact_order_items f
    LEFT JOIN olist_ecommerce.dim_customer c USING (customer_id)
    WHERE f.is_missing_order_info = 0
      AND YEAR(f.purchase_date) IN (2017, 2018)
      AND MONTH(f.purchase_date) <= 6
    GROUP BY c.customer_state, YEAR(f.purchase_date)
), comparison AS (
    SELECT state_code,
           SUM(IF(yr = 2017, orders, 0)) AS orders_17,
           SUM(IF(yr = 2018, orders, 0)) AS orders_18,
           SUM(IF(yr = 2017, revenue, 0)) AS revenue_17,
           SUM(IF(yr = 2018, revenue, 0)) AS revenue_18
    FROM sales GROUP BY state_code
)
SELECT *,
       revenue_18 - revenue_17 AS growth_brl,
       ROUND(100 * (revenue_18 - revenue_17) /
             NULLIF(SUM(revenue_18 - revenue_17) OVER (), 0), 2) AS growth_share_pct,
       ROUND(revenue_17 / NULLIF(orders_17, 0), 2) AS aov_17,
       ROUND(revenue_18 / NULLIF(orders_18, 0), 2) AS aov_18
FROM comparison
ORDER BY growth_brl DESC, state_code;
