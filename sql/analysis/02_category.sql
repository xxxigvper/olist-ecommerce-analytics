-- Full-history category ranking and comparable Jan-Jun growth in one extract.
WITH items AS (
    SELECT COALESCE(NULLIF(TRIM(p.product_category_name_english),''),'unknown') AS category,
           f.order_id, f.product_id, f.seller_id, f.price, f.freight_value,
           CASE WHEN MONTH(f.purchase_date) <= 6 THEN YEAR(f.purchase_date) END AS h1
    FROM olist_ecommerce.fact_order_items f
    LEFT JOIN olist_ecommerce.dim_product p USING (product_id)
    WHERE f.is_missing_order_info = 0 AND f.order_status = 'delivered'
), sales AS (
    SELECT category, COUNT(DISTINCT order_id) AS total_orders,
           COUNT(DISTINCT product_id) AS total_products,
           COUNT(DISTINCT seller_id) AS total_sellers,
           SUM(price) AS total_revenue, SUM(price + freight_value) AS total_gmv,
           ROUND(AVG(price),2) AS avg_item_price, COUNT(*) AS items_sold,
           COUNT(DISTINCT IF(h1=2017,order_id,NULL)) AS orders_h1_17,
           SUM(IF(h1=2017,price,0)) AS revenue_h1_17,
           SUM(IF(h1=2018,price,0)) AS revenue_h1_18
    FROM items GROUP BY category
), ranked AS (
    SELECT *, revenue_h1_18 - revenue_h1_17 AS growth_brl,
           SUM(total_revenue) OVER () AS all_sales,
           SUM(total_revenue) OVER (ORDER BY total_revenue DESC, category
               ROWS UNBOUNDED PRECEDING) AS running_sales
    FROM sales
)
SELECT category, total_orders, total_products, total_sellers, total_revenue,
       total_gmv, avg_item_price,
       ROUND(100*total_revenue / NULLIF(all_sales,0),2) AS revenue_contribution_pct,
       items_sold, ROUND(100*running_sales / NULLIF(all_sales,0),2) AS cumulative_pct,
       orders_h1_17, revenue_h1_17, revenue_h1_18, growth_brl,
       ROUND(100*growth_brl / NULLIF(revenue_h1_17,0),2) AS yoy_pct,
       ROUND(100*growth_brl / NULLIF(SUM(growth_brl) OVER (),0),2) AS growth_share_pct
FROM ranked ORDER BY total_revenue DESC, category;
