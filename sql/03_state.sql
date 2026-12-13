-- One row per customer state. Buyers are distinct within a state and half-year.
WITH sales AS (
    SELECT c.customer_state AS state_code, YEAR(f.purchase_date) AS yr,
           COUNT(DISTINCT f.order_id) AS orders,
           COUNT(DISTINCT c.customer_unique_id) AS buyers,
           SUM(f.price) AS revenue
    FROM olist_ecommerce.fact_order_items f
    JOIN olist_ecommerce.dim_customer c USING (customer_id)
    WHERE f.is_missing_order_info = 0 AND f.order_status = 'delivered'
      AND YEAR(f.purchase_date) IN (2017, 2018)
      AND MONTH(f.purchase_date) <= 6
    GROUP BY c.customer_state, YEAR(f.purchase_date)
), comparison AS (
    SELECT state_code,
           SUM(IF(yr=2017,orders,0)) AS orders_17,
           SUM(IF(yr=2018,orders,0)) AS orders_18,
           SUM(IF(yr=2017,revenue,0)) AS revenue_17,
           SUM(IF(yr=2018,revenue,0)) AS revenue_18,
           SUM(IF(yr=2017,buyers,0)) AS buyers_17,
           SUM(IF(yr=2018,buyers,0)) AS buyers_18
    FROM sales GROUP BY state_code
)
SELECT state_code, orders_17, orders_18, revenue_17, revenue_18,
       revenue_18 - revenue_17 AS growth_brl,
       ROUND(100*(revenue_18-revenue_17) /
             NULLIF(SUM(revenue_18-revenue_17) OVER (),0),2) AS growth_share_pct,
       ROUND(revenue_17 / NULLIF(orders_17,0),2) AS aov_17,
       ROUND(revenue_18 / NULLIF(orders_18,0),2) AS aov_18,
       buyers_17, buyers_18,
       ROUND(orders_17 / NULLIF(buyers_17,0),4) AS frequency_17,
       ROUND(orders_18 / NULLIF(buyers_18,0),4) AS frequency_18,
       ROUND(revenue_17 / NULLIF(buyers_17,0),2) AS spend_17,
       ROUND(revenue_18 / NULLIF(buyers_18,0),2) AS spend_18,
       ROUND(100*revenue_17 / SUM(revenue_17) OVER (),2) AS share_17_pct,
       ROUND(100*revenue_18 / SUM(revenue_18) OVER (),2) AS share_18_pct
FROM comparison ORDER BY growth_brl DESC, state_code;
