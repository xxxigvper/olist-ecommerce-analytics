-- MySQL 8. Run against the existing project mart for the Q1 reporting scope.
SELECT category, total_orders, total_products, total_sellers,
       ROUND(total_revenue, 2) AS total_revenue,
       ROUND(total_gmv, 2) AS total_gmv,
       ROUND(avg_item_price, 2) AS avg_item_price,
       ROUND(100 * total_revenue / NULLIF(SUM(total_revenue) OVER (), 0), 2)
           AS revenue_contribution_pct
FROM olist_ecommerce.mart_category_performance
ORDER BY total_revenue DESC, category;
