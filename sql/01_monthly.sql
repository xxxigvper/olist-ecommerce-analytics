WITH m AS (
 SELECT STR_TO_DATE(CONCAT(year,'-',month,'-01'),'%Y-%m-%d') AS month_start,
        total_orders, total_revenue, total_freight, total_gmv,
        ROUND(aov,2) AS aov_brl
 FROM olist_ecommerce.mart_sales_monthly
)
SELECT m.*, ROUND(100*(m.total_revenue / NULLIF(p.total_revenue,0)-1),2) AS mom_pct
FROM m LEFT JOIN m p ON p.month_start = DATE_SUB(m.month_start, INTERVAL 1 MONTH)
ORDER BY m.month_start;
