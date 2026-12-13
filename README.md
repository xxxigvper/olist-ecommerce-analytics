# Olist | Sales growth, customer experience and seller performance

[Download interactive dashboard](https://github.com/xxxigvper/Personal-Project/raw/refs/heads/main/dashboard/index.html) · [Data dictionary](docs/data_dictionary.md) · [KPI dictionary](docs/kpi_dictionary.md) · [All ten analyses](#analysis-guide)

## Executive summary

**Order volume drove growth.** Across 96,478 delivered orders, product sales reached R$13.22M. Comparing the first halves of 2017 and 2018, orders rose 189.05% while average order value fell 2.57%. The immediate priorities are to prevent late deliveries and test whether high-spending buyers will return.

| Decision | Evidence | Next step |
|---|---|---|
| Plan fulfillment capacity | [H1 sales grew 181.61%](docs/01_revenue_gmv_analysis.md). São Paulo contributed 42.22% of the increase. | Plan staffing around order peaks and monitor dispatch times. |
| Test a return campaign | [905 of 69,406 buyers](docs/04_customer_retention.md) returned within 90 days. An [older, high-spend segment](docs/05_rfm.md) generated 47.57% of historical sales on one purchase date per buyer. | Randomize a reminder and measure incremental margin per assigned buyer. |
| Investigate delivery routes | [5.08% of measured orders](docs/06_delivery.md) accounted for 57.64% of late deliveries. | Start with interstate deliveries promised in 22–28 days, which missed 2,460 promises. |
| Review seller service | [16 high-revenue sellers](docs/09_sellers.md) crossed the low-rating threshold in both response windows. | Sample complaints and separate logistics issues from product issues before intervening. |

### Interactive dashboard

Download [index.html](dashboard/index.html) and open it in a browser. GitHub displays the source in its file view. The three pages work offline with embedded aggregates. Change the sales period, switch between buyer and revenue shares, or compare ratings before and after restricting the sample to responses at or after receipt. Panels marked as fixed retain their own denominators.

## Data preparation

[Executed Python notebook](notebook/data_cleansing.ipynb) · [Setup and before/after counts](notebook/README.md) · [MySQL build scripts](warehouse/)

The notebook converts nine raw CSVs into eight local exports. It parses timestamps, derives delivery measures and translates product categories. All six source relationship checks passed. After restoring missing orders, sellers and products, all seven MySQL staging tables matched the cleaned exports. See the [warehouse audit](warehouse/README.md#data-quality-findings).

## Analysis guide

| Question | Decision | Files |
|---|---|---|
| [Q1 · Monthly sales and GMV](docs/01_revenue_gmv_analysis.md) | Size fulfillment capacity around peak demand and separate order volume from basket value. | [SQL](sql/01_monthly.sql) · [CSV](data/01_monthly.csv) |
| [Q2 · Product categories](docs/02_product_category_analysis.md) | Identify the categories that sustain sales and those gaining ground. | [SQL](sql/02_category.sql) · [CSV](data/02_category.csv) |
| [Q3 · Geographic growth](docs/03_geographic_analysis.md) | Compare buyer reach, order frequency and spend across states. | [SQL](sql/03_state.sql) · [CSV](data/03_state.csv) |
| [Q4 · Repeat purchases](docs/04_customer_retention.md) | Select a follow-up window for a second-purchase experiment. | [SQL](sql/04_repeat.sql) · [CSV](data/04_repeat.csv) · [Cohorts](data/04_cohorts.csv) |
| [Q5 · Customer value](docs/05_rfm.md) | Select a reactivation audience using eight mutually exclusive RFM segments. | [SQL](sql/05_rfm.sql) · [Segments](data/05_rfm.csv) |
| [Q6 · Delivery delays](docs/06_delivery.md) | Prioritize routes by missed promises and inspect the long tail with percentiles and IQR. | [SQL](sql/06_delivery.sql) · [Routes](data/06_delivery.csv) · [Promises](data/06_promises.csv) |
| [Q7 · Customer ratings](docs/07_reviews.md) | Check whether the relationship survives a change in review timing. | [SQL](sql/07_reviews.sql) · [Ratings](data/07_reviews.csv) · [Gaps](data/07_gap.csv) |
| [Q8 · Seller concentration](docs/08_concentration.md) | Find the exact seller count covering 80% of revenue. | [SQL](sql/08_sellers.sql) · [Curve](data/08_concentration.csv) |
| [Q9 · Seller performance](docs/09_sellers.md) | Screen high-revenue sellers for recurring service issues. | [SQL](sql/09_attribution.sql) · [Matrix](data/09_matrix.csv) · [Screen](data/09_seller_screen.csv) |
| [Q10 · Installments](docs/10_installments.md) | Compare basket values and check category mix before designing a test. | [SQL](sql/10_installments.sql) · [Bands](data/10_installments.csv) · [Categories](data/10_category_check.csv) |

## Warehouse model

Three star schemas share customer and purchase date dimensions. The diagram shows logical relationships from each fact to its dimensions. The full warehouse includes seven staging tables, four dimensions, three facts and six reporting marts.

```mermaid
erDiagram
    dim_product |o..o{ fact_order_items : product_id
    dim_seller |o..o{ fact_order_items : seller_id
    dim_customer |o..o{ fact_order_items : customer_id
    dim_date |o..o{ fact_order_items : purchase_date
    dim_customer |o..o{ fact_payments : customer_id
    dim_date |o..o{ fact_payments : date_key
    dim_customer |o..o{ fact_reviews : customer_id
    dim_date |o..o{ fact_reviews : date_key
```

[Table definitions and validation](warehouse/README.md) · [DBML for dbdiagram.io](model/olist.dbml) · [Build SQL](warehouse/)

All 3,095 seller IDs match the seller dimension. Q3 groups sales by customer state.

## Data and scope

The [Olist Brazilian E-Commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) feeds a local MySQL 8 warehouse. These exports cover September 2016 through August 2018. August is partial. Missing months have no imputed sales. The monthly query leaves growth blank if the preceding calendar month is absent.

The warehouse retains all order statuses. All ten analyses use delivered orders. Q4 has a fixed follow-up cutoff. Q5–Q10 document their additional eligibility rules. The 96,478 delivered orders contain 110,197 lines worth R$13,221,498.11 in product sales. Adding freight gives R$15,419,773.75 in GMV. Product sales differ from platform earnings. A single order may span categories.

## Project structure

Start with the [analysis guide](#analysis-guide) to explore the findings. Each report links to the SQL, output tables and Python files behind its figures.

| Stage | Code | Output |
|---|---|---|
| Prepare | [Cleaning notebook](notebook/data_cleansing.ipynb) | Eight local CSVs in `clean_data/` |
| Build and verify | [Warehouse SQL](warehouse/README.md) · [Staging check](warehouse/verify_staging.py) | MySQL tables described in the [model](model/olist.dbml) |
| Q1–Q4 | [Analyze](scripts/q01_q04/analyze.py) · [Draw charts](scripts/q01_q04/charts.py) | Five CSVs and six SVGs |
| Q5–Q10 | [Analyze](scripts/q05_q10/analyze.py) · [Draw charts](scripts/q05_q10/charts.py) | Eleven CSVs and six PNGs |

Follow the question number from [SQL](sql/) to [aggregate data](data/), [figures](images/) and [reports](docs/). For example, Q5 connects [05_rfm.sql](sql/05_rfm.sql), [05_rfm.csv](data/05_rfm.csv), [05_rfm.png](images/05_rfm.png) and [05_rfm.md](docs/05_rfm.md).

## Reproduce

For a fresh database, follow the [notebook setup](notebook/README.md) and [warehouse guide](warehouse/README.md). For an existing local MySQL 8 warehouse, use Python 3.11, the MySQL command-line client and a read-only login path for `olist_ecommerce`. From the repository root, install the [shared Python dependencies](requirements.txt) and run the [full analysis](scripts/run_all.py). Replace `chatgpt` with your local login path.

```sh
python3 -m pip install -r requirements.txt
MYSQL_LOGIN_PATH=chatgpt python3 scripts/run_all.py
```

The runner executes each analysis before its charts, then [refreshes the dashboard](scripts/build_dashboard.py) from the CSVs. Q1–Q4 check sales, order and cohort totals. Q5–Q10 use Q1 as a baseline and reuse Q7 reviews and Q8 ranks in Q9. SQL returns intermediate records for Q5–Q10. Python keeps these records in memory and exports aggregate data. Seller results use sales rank in place of IDs.

To redraw figures from the published CSVs without MySQL, run either chart script from the repository root.

```sh
python3 scripts/q01_q04/charts.py
python3 scripts/q05_q10/charts.py
```

Percentages in the CSVs use percentage points, so 1.30 means 1.30%. Review the written findings and chart annotations after changing the source snapshot.
