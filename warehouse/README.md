# Olist warehouse | MySQL 8

[Portfolio](../README.md) · [Editable diagram source](../model/olist.dbml) · [Validation queries](05_checks.sql)

## How the tables fit together

The warehouse contains **three stars sharing two dimensions**. This arrangement is a fact constellation. Each order item points directly to the customer, purchase date, product and seller. Payments and reviews reuse the customer and purchase date. City and state stay in the customer and seller dimensions. Product category stays in the product dimension. These attributes would require additional lookup tables in a snowflake design.

The [DBML file](../model/olist.dbml) includes every column of the seven analytical tables. Paste it into a new [dbdiagram.io](https://dbdiagram.io/d) diagram to explore the model. The four primary keys are enforced in MySQL. The eight relationships describe joins used for analysis. MySQL does not enforce foreign keys here. Missing keys and unmatched dimension rows are possible.

| Table | What one row represents | Key or join rule | Rows |
|---|---|---|---:|
| dim_customer | A customer record associated with an order | customer_id is the PK. Use customer_unique_id for repeat buyers. | 99,441 |
| dim_date | An observed purchase day | date_key is the PK. Days without purchases may be absent. | 612 |
| dim_product | A product and its category attributes | product_id | 32,340 |
| dim_seller | A seller and its location | seller_id | 309 |
| fact_order_items | One item line | Staging has (order_id, order_item_id). The fact omits the sequence. | 112,650 |
| fact_payments | One payment sequence within an order | (order_id, payment_sequential) | 103,886 |
| fact_reviews | One order and review pair | (order_id, review_id). Review ID alone repeats. | 99,224 |

The payment and review pairs are unique in this snapshot. There are no declared fact primary keys. All date relationships refer to purchase day, including the date_key on reviews. Use review_creation_date for review timing.

## Build order

Start with the [Python preparation guide](../notebook/README.md) to produce the cleaned CSVs. The scripts describe the current warehouse. They create new tables without dropping existing objects. Use an empty MySQL 8 instance for a rebuild. The analysis refresh does not run these scripts.

1. Run [01_staging.sql](01_staging.sql). Import the seven cleaned UTF-8 CSVs with headers into their matching tables. Use column names, preserve quoted multiline review fields, and map missing timestamps to NULL. The source names product_name_lenght and product_description_lenght retain their spelling.
2. Check the import log and compare source keys with staged rows before building downstream tables. The orders CSV ends at purchase_date. Derive purchase_quarter, purchase_day, purchase_weekday and purchase_hour from order_purchase_timestamp if needed. The current snapshot leaves purchase_hour empty.
3. Run [02_dimensions.sql](02_dimensions.sql), [03_facts.sql](03_facts.sql) and [04_marts.sql](04_marts.sql) in order. Each fact uses a left join to the staged order header and flags missing matches.
4. Run [05_checks.sql](05_checks.sql) before using the [analysis queries](../sql/). A complete source reload can produce different totals from the historical extracts. Reconcile the differences before replacing those extracts.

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
| mart_sales_monthly | Purchase year and month | Q1 sales and freight. Customer counts use customer_id. |
| mart_category_performance | English category | Orders can span categories. Q2 uses item detail to compare periods. |
| mart_customer_performance | Buyer, city and state | The same buyer can have multiple locations. |
| mart_delivery_performance | Customer state and category | Average delays weight each item line equally. |
| mart_seller_performance | Seller ID, city and state | Revenue retains sellers with missing location attributes. |
| mart_review_performance | Review score | The legacy total_reviews counts distinct orders per score. Multiple reviews can repeat revenue. |

### Joining facts safely

An order with three items and two payment sequences produces six rows in a direct join. Sum item prices and payment values separately by order_id before combining them. For review comparisons, define one review per order or keep the analysis at review grain and exclude additive sales measures. The review mart preserves the original calculation for reproducibility. Avoid summing its revenue across scores.

## Data quality findings

The source files and the live staging tables differ. The causes have not been established. Check import failures and intentional filtering before changing the historical sample.

| Entity | Distinct IDs in cleaned CSV | Staged rows | Gap |
|---|---:|---:|---:|
| Orders | 99,441 | 96,461 | 2,980 |
| Products | 32,951 | 32,340 | 611 |
| Sellers | 3,095 | 309 | 2,786 |

An ID comparison against the cleaned exports found that the staged orders exactly matched the 96,461 complete CSV rows. The staged sellers matched the first 309 records in file order. All 32,327 complete products and 13 incomplete products were staged. These patterns locate the gaps between export and staging. Import logs are needed to determine why they occurred.

- Matching staging and fact row counts confirms the header joins retained all rows. Missing headers affect 2,470 items, 3,147 payments and 2,880 reviews. Q1–Q3 use 110,180 matched item lines.
- Among matched items, 1,537 lack a product match and enter the unknown category. A product-level reload could change category rankings.
- **99,508 matched lines worth R$11,859,297.61 lack seller attributes.** Seller IDs remain on the fact. Defer seller geography comparisons until the dimension is reconciled. Q3 uses customer geography.
- All non-null customer and purchase date keys in the three facts matched their dimensions. The eight joins are tested in the validation script.
