-- One order per row. Separate mixed tender, multiple payment rows and unknown schedules.
WITH baskets AS (
    SELECT order_id, SUM(price) AS revenue,
           IF(COUNT(DISTINCT COALESCE(p.product_category_name_english,'unknown'))=1,
              NULLIF(MAX(p.product_category_name_english),'unknown'),NULL) AS category
    FROM fact_order_items f LEFT JOIN dim_product p USING (product_id)
    WHERE f.order_status='delivered' GROUP BY order_id
), payments AS (
    SELECT order_id, COUNT(*) AS n, SUM(payment_type='credit_card') AS cards,
           MAX(payment_installments) AS installments
    FROM fact_payments WHERE order_status='delivered' GROUP BY order_id
)
SELECT CASE WHEN n IS NULL THEN 'Missing payment'
            WHEN cards=0 THEN 'No credit card'
            WHEN n>1 THEN 'Multiple rows with card'
            WHEN installments IS NULL OR installments<1 THEN 'Invalid schedule'
            ELSE 'Single credit card' END AS scope,
       IF(n=1 AND cards=1 AND installments>0, installments, NULL) AS terms,
       revenue, category
FROM baskets LEFT JOIN payments USING (order_id);
