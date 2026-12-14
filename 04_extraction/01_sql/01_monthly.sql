-- One row per observed month. Daily detail locates spikes within each month.
WITH daily AS (
    SELECT purchase_date, SUM(price) AS day_sales
    FROM olist_ecommerce.fact_order_items
    WHERE is_missing_order_info = 0 AND order_status = 'delivered'
    GROUP BY purchase_date
), peaks AS (
    SELECT *, ROW_NUMBER() OVER (
        PARTITION BY YEAR(purchase_date), MONTH(purchase_date)
        ORDER BY day_sales DESC, purchase_date
    ) AS rn
    FROM daily
), m AS (
    SELECT STR_TO_DATE(CONCAT(year,'-',month,'-01'),'%Y-%m-%d') AS month_start,
           total_orders, total_revenue, total_freight, total_gmv,
           total_revenue / NULLIF(total_orders,0) AS basket
    FROM olist_ecommerce.mart_sales_monthly
)
SELECT m.month_start, m.total_orders, m.total_revenue, m.total_freight, m.total_gmv,
       ROUND(m.basket,2) AS aov_brl,
       ROUND(100*(m.total_revenue / NULLIF(p.total_revenue,0)-1),2) AS mom_pct,
       ROUND(100*(m.total_orders / NULLIF(p.total_orders,0)-1),2) AS orders_mom_pct,
       ROUND(100*(m.basket / NULLIF(p.basket,0)-1),2) AS aov_mom_pct,
       ROUND(100*m.total_freight / NULLIF(m.total_gmv,0),2) AS freight_gmv_pct,
       d.purchase_date AS peak_day, d.day_sales AS peak_sales_brl,
       ROUND(100*d.day_sales / NULLIF(m.total_revenue,0),2) AS peak_share_pct
FROM m
LEFT JOIN m p ON p.month_start = DATE_SUB(m.month_start, INTERVAL 1 MONTH)
JOIN peaks d ON d.rn = 1 AND YEAR(d.purchase_date) = YEAR(m.month_start)
                         AND MONTH(d.purchase_date) = MONTH(m.month_start)
ORDER BY m.month_start;
