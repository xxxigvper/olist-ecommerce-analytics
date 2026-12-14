# 03 · MySQL warehouse

[Mermaid ER diagram](model/README.md#entity-relationships) · [Data dictionary](data_dictionary.md) · [Portfolio](../README.md)

**7 staging tables → 4 dimensions and 3 facts → 6 reporting marts**

Items, payments and reviews share customer and purchase date dimensions. Only items link to products and sellers. This design forms a fact constellation.

## Data quality findings

I compared the cleaned CSVs with MySQL by key and field. The initial import was missing rows in three tables. **All seven tables matched after reloading.** Import logs would be needed to identify the cause.

| Entity | Previous rows | Current rows | Restored |
|---|---:|---:|---:|
| Orders | 96,461 | 99,441 | 2,980 |
| Products | 32,340 | 32,951 | 611 |
| Sellers | 309 | 3,095 | 2,786 |

Reloading the data and applying the delivered-order filter raised product sales by **R$2,452.43**. The seller reload restored geographic coverage for 99,508 item lines.

<details>
<summary>How the corrections affected Q1–Q4</summary>

The previous filter included six canceled orders and missed 23 delivered orders. Restoring R$3,098.61 in delivered sales and excluding R$646.18 in cancellations changed sales from R$13,219,045.68 to R$13,221,498.11.

Q1–Q4 do not use seller geography. Q2 groups blank and missing translations as `unknown`. Q3 uses customer state. Q4 gained ten eligible buyers and retained 905 repeat buyers. No unmatched order headers, duplicate fact key pairs or missing dimension matches remained.

</details>

## Build order

Use an empty MySQL 8 instance for a fresh build. The scripts create tables without dropping existing ones. Run the [cleaning notebook](../02_cleaning/README.md) first.

1. Run [01_staging.sql](01_staging.sql) and load the seven UTF-8 CSVs by header name. Preserve quoted multiline reviews and map empty fields to NULL.
2. Run the [read-only audit](verify_staging.py) from the repository root. Replace `olist_reader` with your MySQL login path. Resolve missing, extra or changed records before proceeding.

   ```sh
   MYSQL_LOGIN_PATH=olist_reader python3 03_warehouse/verify_staging.py
   ```

3. Build [dimensions](02_dimensions.sql), [facts](03_facts.sql) and [marts](04_marts.sql) in that order.
4. Run [05_checks.sql](05_checks.sql) before [extracting results](../04_extraction/01_sql/). Reconcile differences before replacing existing exports.

<details>
<summary>CSV mapping and import rules</summary>

| Clean file | Staging table | Downstream use |
|---|---|---|
| orders_clean.csv | stg_orders | Purchase calendar and header attributes for all three facts |
| order_items_clean.csv | stg_order_items | Item prices, freight, product and seller IDs |
| customers_clean.csv | stg_customers | Buyer identity and customer location |
| products_clean.csv | stg_products | Product attributes and translated categories |
| sellers_clean.csv | stg_sellers | Seller geography |
| payments_clean.csv | stg_payments | Payment type, sequence, installments and value |
| reviews_clean.csv | stg_reviews | Scores, comments and review timestamps |

Keep the 19 order columns, including nullable dates and late flags. Preserve the original spellings `product_name_lenght` and `product_description_lenght`. Each fact uses a left join to the order header and flags missing matches.

Fresh builds normalize category labels in the dimension step. For a warehouse built before that change, run the [one-time update](migrations/normalize_categories.sql) with write access and then [verify the data](05_checks.sql). Both final mismatch counts should equal zero. The update preserves physical measurements and staging. The original marts already grouped blank labels as unknown. See the [data dictionary](data_dictionary.md#missing-category-policy) for scope.

</details>

<details>
<summary>Table grain and safe joins</summary>

| Table | What one row represents | Key or join rule | Rows |
|---|---|---|---:|
| dim_customer | A customer record associated with an order | customer_id is the PK. Use customer_unique_id for repeat buyers. | 99,441 |
| dim_date | An observed purchase day | date_key is the PK. Days without purchases may be absent. | 634 |
| dim_product | A product and its category attributes | product_id | 32,951 |
| dim_seller | A seller and its location | seller_id | 3,095 |
| fact_order_items | One item line | (order_id, order_item_id) | 112,650 |
| fact_payments | One payment sequence within an order | (order_id, payment_sequential) | 103,886 |
| fact_reviews | One order and review pair | (order_id, review_id). Review ID alone repeats. | 99,224 |

The key pairs uniquely identify fact rows in this snapshot. MySQL enforces primary keys on the four dimensions only. All links to `dim_date` use purchase day. Use `review_creation_date` for review timing.

An order with three items and two payment sequences produces six rows in a direct join. Sum item prices and payment values separately by order_id before combining them. For review comparisons, define one review per order or keep the analysis at review grain and exclude additive sales measures. The review mart aggregates items by order and selects one review by creation date, answer timestamp and review ID.

</details>

<details>
<summary>Six reporting marts and their groupings</summary>

| Mart | Grouping | Interpretation |
|---|---|---|
| mart_sales_monthly | Purchase year and month | Q1 sales and freight. Customer counts use customer_unique_id. |
| mart_category_performance | English category | Orders can span categories. Q2 uses item detail to compare periods. |
| mart_customer_performance | Buyer, city and state | The same buyer can have multiple locations. |
| mart_delivery_performance | Customer state and category | Average delays weight each item line equally. |
| mart_seller_performance | Seller ID, city and state | Revenue retains sellers with missing location attributes. |
| mart_review_performance | Review score | One latest review per delivered order with items and reviews. |

The marts use delivered orders. Delay averages exclude missing observations.

</details>
