-- Q8 and Q9. Each seller receives only the price of its own items.
WITH sellers AS (
    SELECT seller_id AS seller, SUM(price) AS revenue
    FROM fact_order_items WHERE order_status = 'delivered' GROUP BY seller_id
)
SELECT seller, revenue, ROW_NUMBER() OVER (ORDER BY revenue DESC, seller) AS position_no,
       SUM(revenue) OVER (ORDER BY revenue DESC, seller ROWS UNBOUNDED PRECEDING) AS cumulative
FROM sellers ORDER BY position_no;
