# Olist warehouse | MySQL 8

[Portfolio](../../README.md) · [Editable diagram source](../../model/olist.dbml) · [Validation queries](05_checks.sql)

## How the tables fit together

The warehouse contains **three stars sharing two dimensions**. This arrangement is a fact constellation. Each order item points directly to the customer, purchase date, product and seller. Payments and reviews reuse the customer and purchase date. City and state stay in the customer and seller dimensions. Product category stays in the product dimension. These attributes would require additional lookup tables in a snowflake design.

The [DBML file](../../model/olist.dbml) includes every column of the seven analytical tables. Paste it into a new [dbdiagram.io](https://dbdiagram.io/d) diagram to explore the model. The four primary keys are enforced in MySQL. The eight relationships describe joins used for analysis. MySQL does not enforce foreign keys here. Missing keys and unmatched dimension rows are possible.

| Table | What one row represents | Key or join rule | Rows |
|---|---|---|---:|
| dim_customer | A customer record associated with an order | customer_id is the PK. Use customer_unique_id for repeat buyers. | 99,441 |
| dim_date | An observed purchase day | date_key is the PK. Days without purchases may be absent. | 634 |
| dim_product | A product and its category attributes | product_id | 32,951 |
| dim_seller | A seller and its location | seller_id | 3,095 |
| fact_order_items | One item line | (order_id, order_item_id) | 112,650 |
| fact_payments | One payment sequence within an order | (order_id, payment_sequential) | 103,886 |
| fact_reviews | One order and review pair | (order_id, review_id). Review ID alone repeats. | 99,224 |

The payment and review pairs are unique in this snapshot. There are no declared fact primary keys. All date relationships refer to purchase day, including the date_key on reviews. Use review_creation_date for review timing.

## Build order

Start with the [Python preparation guide](../../notebook/README.md) to produce the cleaned CSVs. The scripts describe the current warehouse. They create new tables without dropping existing objects. Use an empty MySQL 8 instance for a rebuild. The analysis refresh does not run these scripts.

1. Run [01_staging.sql](01_staging.sql). Import the seven cleaned UTF-8 CSVs with headers into their matching tables. Use column names, preserve quoted multiline review fields, and map empty fields to NULL. The source names product_name_lenght and product_description_lenght retain their spelling.
2. Check the import log. From the repository root, run `MYSQL_LOGIN_PATH=olist_reader python3 sql/warehouse/verify_staging.py` with Python 3.10+ and your own MySQL login path. The [read-only check](verify_staging.py) compares every row by key and reports missing, extra and changed records. Resolve differences before step 3. The orders CSV includes 19 columns. Keep missing dates and delivery flags as NULL.
3. Run [02_dimensions.sql](02_dimensions.sql), [03_facts.sql](03_facts.sql) and [04_marts.sql](04_marts.sql) in order. Each fact uses a left join to the staged order header and flags missing matches.
4. Run [05_checks.sql](05_checks.sql) before using the [analysis queries](../analysis). A complete source reload can produce different totals from the historical extracts. Reconcile the differences before replacing those extracts.

| Clean file | Staging table | Downstream use |
|---|---|---|
| orders_clean.csv | stg_orders | Purchase calendar and header attributes for all three facts |
| order_items_clean.csv | stg_order_items | Item prices, freight, product and seller IDs |
| customers_clean.csv | stg_customers | Buyer identity and customer location |
| products_clean.csv | stg_products | Product attributes and translated categories |
| sellers_clean.csv | stg_sellers | Seller geography |
| payments_clean.csv | stg_payments | Payment type, sequence, installments and value |
| reviews_clean.csv | stg_reviews | Scores, comments and review timestamps |

## Reporting tables

| Mart | Grouping | Interpretation |
|---|---|---|
| mart_sales_monthly | Purchase year and month | Q1 sales and freight. Customer counts use customer_unique_id. |
| mart_category_performance | English category | Orders can span categories. Q2 uses item detail to compare periods. |
| mart_customer_performance | Buyer, city and state | The same buyer can have multiple locations. |
| mart_delivery_performance | Customer state and category | Average delays weight each item line equally. |
| mart_seller_performance | Seller ID, city and state | Revenue retains sellers with missing location attributes. |
| mart_review_performance | Review score | One latest review per delivered order with items and reviews. |

### Joining facts safely

An order with three items and two payment sequences produces six rows in a direct join. Sum item prices and payment values separately by order_id before combining them. For review comparisons, define one review per order or keep the analysis at review grain and exclude additive sales measures. The review mart aggregates items by order and selects one review by creation date, answer timestamp and review ID.

## Data quality findings

All seven staging tables matched the cleaned exports by key and field after the refresh. The original staging gaps were absent from the downloaded files. The import logs would be needed to identify the precise cause.

| Entity | Previous rows | Current rows | Restored |
|---|---:|---:|---:|
| Orders | 96,461 | 99,441 | 2,980 |
| Products | 32,340 | 32,951 | 611 |
| Sellers | 309 | 3,095 | 2,786 |

All three facts retain every source row and include order status. No unmatched headers, duplicate composite keys or missing dimension matches remain. The six marts and Q1–Q4 restrict sales to delivered orders. Delay averages exclude missing observations.

### Impact on published results

The old matched-header filter included six canceled orders and missed 23 delivered orders. Restoring R$3,098.61 in delivered sales and excluding R$646.18 in cancellations raised product revenue by R$2,452.43, from R$13,219,045.68 to R$13,221,498.11. Applying only the old filter after reloading would also count pending and canceled sales.

Seller location was missing on 99,508 previously matched lines. The seller correction restores geographic coverage. The Q1–Q4 queries do not join seller geography. Q2 now combines blank and missing translations into a single unknown group. Q3 uses customer state. The Q4 denominator rose by ten buyers while the 90-day return count stayed at 905.

## Category normalization

Fresh builds normalize category labels in the dimension step. For a warehouse built before that change, run the [one-time update](migrations/normalize_categories.sql) with write access and then [verify the data](05_checks.sql). Both final mismatch counts should equal zero. The update preserves physical measurements and staging. The original marts already grouped blank labels as unknown. See the [data dictionary](../../docs/dictionaries/data_dictionary.md#missing-category-policy) for scope.
