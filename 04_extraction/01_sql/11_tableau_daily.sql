-- Tableau input. Return only daily aggregates, never order or customer identifiers.
-- Count every delivered basket once, including mixed-category baskets.
WITH items AS (
    SELECT f.order_id, f.purchase_date, c.customer_unique_id AS buyer,
           c.customer_state AS state, f.seller_id, s.seller_state AS origin,
           COALESCE(NULLIF(TRIM(p.product_category_name_english),''),'unknown') AS category,
           f.price, f.freight_value
    FROM fact_order_items f JOIN dim_customer c USING (customer_id)
    JOIN dim_seller s USING (seller_id) LEFT JOIN dim_product p USING (product_id)
    WHERE f.order_status='delivered' AND f.is_missing_order_info=0
), seller_sales AS (
    -- The first sellers reaching 80% of product sales, including the crossing rank.
    SELECT seller_id, SUM(SUM(price)) OVER (ORDER BY SUM(price) DESC, seller_id) - SUM(price)
                       < 0.8 * SUM(SUM(price)) OVER () AS is_leader
    FROM items GROUP BY seller_id
), baskets AS (
    SELECT i.order_id, i.purchase_date, i.buyer, i.state,
           IF(COUNT(DISTINCT category)>1,'mixed',MIN(category)) AS cat,
           CASE WHEN COUNT(DISTINCT i.seller_id)>1 THEN 'Multi-seller'
                WHEN MAX(origin)=i.state THEN 'Same state' ELSE 'Interstate' END AS route,
           SUM(price) AS sales, SUM(freight_value) AS freight,
           SUM(IF(is_leader, price, 0)) AS leaders,
           IF(COUNT(DISTINCT i.seller_id)=1, MIN(i.seller_id), NULL) AS seller
    FROM items i JOIN seller_sales USING (seller_id)
    GROUP BY i.order_id, i.purchase_date, i.buyer, i.state
), visits AS (
    SELECT DISTINCT buyer,purchase_date FROM baskets
), buyers AS (
    SELECT buyer, MIN(purchase_date) AS first_day, MAX(purchase_date) AS last_day,
           COUNT(*) AS visits, MAX(IF(rn=2,purchase_date,NULL)) AS second_day
    FROM (SELECT buyer,purchase_date,ROW_NUMBER() OVER (PARTITION BY buyer ORDER BY purchase_date) AS rn FROM visits) v
    GROUP BY buyer
), history AS (
    SELECT b.*, ROW_NUMBER() OVER (PARTITION BY b.buyer ORDER BY purchase_date,order_id) AS first_order,
           SUM(sales) OVER (PARTITION BY b.buyer) AS spend
    FROM baskets b
), buyer_bands AS (
    SELECT buyer, MAX(last_day) OVER () AS as_of_day,
           PERCENT_RANK() OVER (ORDER BY spend) AS spend_rank
    FROM history JOIN buyers USING(buyer) WHERE first_order=1
), reviews AS (
    SELECT order_id, review_score,review_answer_timestamp,
           ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY review_creation_date DESC,review_answer_timestamp DESC,review_id) AS rn
    FROM fact_reviews WHERE order_status='delivered'
), payments AS (
    SELECT order_id, IF(COUNT(*)=1 AND MAX(payment_type)='credit_card',MAX(payment_installments),NULL) AS terms
    FROM fact_payments WHERE order_status='delivered' GROUP BY order_id
), rated AS (
    SELECT b.*, o.is_delayed AS late, o.delay_days, r.review_score,
           r.review_answer_timestamp>=o.order_delivered_customer_date AS received
    FROM history b JOIN stg_orders o ON b.order_id=o.order_id
    LEFT JOIN reviews r ON r.order_id COLLATE utf8mb4_0900_ai_ci=b.order_id AND r.rn=1
), seller_sample AS (
    -- Match the Q9 screen over the full history before applying dashboard filters.
    SELECT seller, SUM(sales) AS seller_sales, COUNT(review_score) AS n,
           SUM(IF(review_score<=2,1,0)) AS bad, SUM(IF(received,1,0)) AS post_n,
           SUM(IF(received AND review_score<=2,1,0)) AS post_bad
    FROM rated WHERE seller IS NOT NULL GROUP BY seller HAVING COUNT(review_score)>=50
), benchmarks AS (
    SELECT seller, PERCENT_RANK() OVER (ORDER BY seller_sales) AS sales_rank, n, post_n,
           bad/n AS p, post_bad/NULLIF(post_n,0) AS post_p,
           SUM(bad) OVER ()/SUM(n) OVER () AS pooled,
           SUM(post_bad) OVER ()/SUM(post_n) OVER () AS post_pooled
    FROM seller_sample
), flagged AS (
    -- A Wilson lower bound exceeds the benchmark iff the one-sided score exceeds 1.96.
    SELECT seller FROM benchmarks
    WHERE sales_rank>=0.75 AND post_n>=50
      AND p>pooled+1.959964*SQRT(pooled*(1-pooled)/n)
      AND post_p>post_pooled+1.959964*SQRT(post_pooled*(1-post_pooled)/post_n)
), enriched AS (
    SELECT b.purchase_date AS Purchased, b.state AS State, route AS Route,
           CASE WHEN b.seller IS NULL THEN 'Multi-seller'
                WHEN f.seller IS NOT NULL THEN 'Flagged twice' ELSE 'Other single seller' END AS SellerGroup,
           CASE cat WHEN 'health_beauty' THEN 'Health & beauty' WHEN 'watches_gifts' THEN 'Watches & gifts'
             WHEN 'bed_bath_table' THEN 'Bed, bath & table' WHEN 'sports_leisure' THEN 'Sports & leisure'
             WHEN 'computers_accessories' THEN 'PC accessories' WHEN 'furniture_decor' THEN 'Furniture & decor'
             WHEN 'housewares' THEN 'Housewares' WHEN 'mixed' THEN 'Mixed basket' ELSE 'Other categories' END AS Category,
           CONCAT(IF(DATEDIFF(as_of_day,last_day)+1>90,'Older','Recent'),
                  IF(visits=1,' / Once',' / Repeat'),IF(spend_rank>=0.75,' / High',' / Standard')) AS Segment,
           CASE WHEN terms=1 THEN '1 payment' WHEN terms BETWEEN 2 AND 3 THEN '2-3 payments'
                WHEN terms BETWEEN 4 AND 6 THEN '4-6 payments' WHEN terms BETWEEN 7 AND 12 THEN '7-12 payments'
                WHEN terms>12 THEN '13+ payments' ELSE 'Other payment' END AS Plan,
           CASE WHEN delay_days IS NULL THEN 'Unknown' WHEN delay_days<=0 THEN 'On time'
                WHEN delay_days<=3 THEN '1-3 days late' WHEN delay_days<=7 THEN '4-7 days late' ELSE '8+ days late' END AS DelayBand,
           sales,freight,leaders,first_order=1 AS acquired,first_order=1 AND first_day<='2018-05-02' AS eligible,
           COALESCE(DATEDIFF(second_day,first_day)<=90,0) AS returned90,
           late, IF(delay_days IS NOT NULL,review_score,NULL) AS score, received
    FROM rated b JOIN buyers a USING(buyer) JOIN buyer_bands u USING(buyer)
    LEFT JOIN payments p ON p.order_id=b.order_id
    LEFT JOIN flagged f ON f.seller=b.seller
)
SELECT Purchased,State,Route,SellerGroup,Category,Segment,Plan,DelayBand,COUNT(*) AS Orders,
       SUM(sales) AS Revenue,SUM(freight) AS Freight,SUM(leaders) AS LeaderSales,
       SUM(acquired) AS NewBuyers,SUM(eligible) AS Eligible,SUM(eligible*returned90) AS Returned,
       COUNT(late) AS Measured,SUM(COALESCE(late,0)) AS Misses,COUNT(score) AS Reviews,
       SUM(IF(score<=2,1,0)) AS LowScores,SUM(IF(received AND score IS NOT NULL,1,0)) AS PostReviews,
       SUM(IF(received AND score<=2,1,0)) AS PostLow
FROM enriched GROUP BY Purchased,State,Route,SellerGroup,Category,Segment,Plan,DelayBand
ORDER BY Purchased,State,Route,SellerGroup,Category,Segment,Plan,DelayBand;
