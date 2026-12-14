# Olist | E-commerce growth and delivery performance

[**Tableau Public**](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/01Sales) · [Interactive HTML](https://xxxigvper.github.io/olist-ecommerce-analytics/) · [Download Tableau workbook](https://github.com/xxxigvper/olist-ecommerce-analytics/raw/refs/heads/main/05_visualization/03_dashboard/Olist.twbx) · [Offline HTML](https://github.com/xxxigvper/olist-ecommerce-analytics/raw/refs/heads/main/05_visualization/03_dashboard/index.html) · [Explore Q1–Q10](#analysis-guide) · [Reproduce](#reproduce)

![MySQL 8](https://img.shields.io/badge/MySQL-8-185570) ![Python 3.11](https://img.shields.io/badge/Python-3.11-315ea4) ![pandas](https://img.shields.io/badge/pandas-150458) ![Jupyter](https://img.shields.io/badge/Jupyter-b8541c) ![Tableau Public](https://img.shields.io/badge/Tableau-Public-22577a) ![Git](https://img.shields.io/badge/Git-444444)

## Business objectives

What drove sales growth, and where should Olist invest next? This analysis compares order volume with basket value, identifies buyers for a retention test and prioritizes late deliveries and seller issues for investigation.

The **Tableau workbook** contains 12 charts across three dashboards. Use the links below or open [Olist.twbx](05_visualization/03_dashboard/Olist.twbx) in Tableau Public Desktop and select a tab.

| Dashboard | What to look for |
| --- | --- |
| [01 Sales](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/01Sales) | Compare monthly order volume with product sales, then check which categories lead and which states contributed to growth. |
| [02 Customers](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/02Customers) | Compare each RFM segment’s buyer share with its sales share. The 90-day return rate excludes buyers without enough follow-up. |
| [03 Operations](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/03Operations) | Compare low ratings across delay bands using all reviews and reviews submitted after receipt. Check how many sellers account for 80% of sales. |

<details>
<summary>HTML dashboard preview and controls</summary>

[![Dashboard preview showing sales, GMV, delivered orders, average order value, monthly trends and top categories](05_visualization/03_dashboard/preview.png)](https://xxxigvper.github.io/olist-ecommerce-analytics/)

The **HTML dashboard** shown above has three views. Compare sales periods in **Overview**, switch between buyer and sales shares in **Customers**, or change the review window in **Operations & sellers**. Fixed panels keep their own denominators. The downloaded HTML works offline.

</details>

## Executive summary

**Order volume drove growth.** From H1 2017 to H1 2018, product sales grew 181.61% as order volume rose 189.05% and average order value fell 2.57%. Across the full snapshot, 96,478 delivered orders generated R$13.22M in product sales and R$15.42M including freight. These figures measure buyer spending, not platform earnings.

## Key findings and recommendations

| Decision | Evidence | Next step |
|---|---|---|
| Plan fulfillment capacity | São Paulo accounted for [42.22% of the H1 increase](06_analysis/03_geographic_analysis.md). | Plan staffing around order peaks and monitor dispatch times. |
| Test a return campaign | [905 of 69,406 buyers](06_analysis/04_customer_retention.md) returned within 90 days. A [high-spend segment inactive for over 90 days](06_analysis/05_rfm.md) generated 47.57% of sales. | Randomize a reminder and measure incremental margin per assigned buyer. |
| Investigate delivery routes | Deliveries taking over 29.15 days ([5.08% of measured orders](06_analysis/06_delivery.md)) accounted for 57.64% of late deliveries. | Start with interstate deliveries promised in 22–28 days, which missed 2,460 promises. |
| Review seller service | [16 high-revenue sellers](06_analysis/09_sellers.md) crossed the low-rating threshold in both response windows. | Sample complaints and separate logistics issues from product issues before intervening. |

## Project structure

Follow the folders in numerical order for a full rebuild. To review the results, start with [the ten business questions](#analysis-guide).

| Step | Work | Output |
|---|---|---|
| [01 Source](01_source/README.md) | Download and unpack the original Kaggle dataset. | Nine local CSVs in `01_source/raw/` |
| [02 Cleaning](02_cleaning/README.md) | Run the [Python notebook](02_cleaning/data_cleansing.ipynb) to check keys, translate categories and derive delivery measures. | Eight local CSVs in `02_cleaning/processed/` |
| [03 Warehouse](03_warehouse/README.md) | Import seven files into staging, reconcile them and build the [model](03_warehouse/model/README.md). | Dimensions, facts and marts documented in the [data dictionary](03_warehouse/data_dictionary.md) |
| [04 Extraction](04_extraction/) | Run the [SQL queries](04_extraction/01_sql/) through the [Python scripts](04_extraction/02_python/) in order. | [16 aggregate tables](04_extraction/03_exports/) |
| [05 Visualization](05_visualization/) | Run the [chart and HTML scripts](05_visualization/01_scripts/) and review the Tableau snapshot separately. | [12 charts](05_visualization/02_charts/) and [dashboards](05_visualization/03_dashboard/) |
| [06 Analysis](06_analysis/) | Interpret the metrics, check denominators and document recommendations. | Q1–Q10 reports and [KPI definitions](06_analysis/kpi_dictionary.md) |

## Data pipeline

```mermaid
flowchart TD
    A[9 source CSVs] --> B[Python cleaning]
    B --> C[7 staging tables]
    B --> G[Geolocation kept separate]
    C --> D[Dimensions and facts]
    D --> E[6 reporting marts]
    D --> F[SQL and Python analysis]
    E --> F
    F --> H[16 aggregate CSVs]
    H --> I[Dashboards and 12 charts]
    I --> J[Findings and recommendations]
```

### Cleaning and validation

The [notebook](02_cleaning/data_cleansing.ipynb) preserves source keys and missing values. Comparing the cleaned exports with staging identified 2,980 missing orders, 2,786 missing sellers and 611 missing products. After the reload, all seven tables matched by key and field. See [cleaning decisions](02_cleaning/README.md) and [the reconciliation results](03_warehouse/README.md#data-quality-findings).

## Warehouse model

Three star schemas share customer and purchase date dimensions. [View the detailed model](03_warehouse/model/README.md) for column types, primary keys and join examples. The diagram shows logical relationships from each fact to its dimensions. The full warehouse includes seven staging tables, four dimensions, three facts and six reporting marts.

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

[Table definitions and validation](03_warehouse/README.md) · [Full Mermaid ERD with all 57 columns](03_warehouse/model/README.md) · [Build SQL](03_warehouse)

## Analysis guide

| Question | Decision | Files |
|---|---|---|
| [Q1 · Monthly sales and GMV](06_analysis/01_revenue_gmv_analysis.md) | Size fulfillment capacity around peak demand and separate order volume from basket value. | [SQL](04_extraction/01_sql/01_monthly.sql) · [CSV](04_extraction/03_exports/01_monthly.csv) |
| [Q2 · Product categories](06_analysis/02_product_category_analysis.md) | Identify the categories that sustain sales and those gaining ground. | [SQL](04_extraction/01_sql/02_category.sql) · [CSV](04_extraction/03_exports/02_category.csv) |
| [Q3 · Geographic growth](06_analysis/03_geographic_analysis.md) | Compare buyer reach, order frequency and spend across states. | [SQL](04_extraction/01_sql/03_state.sql) · [CSV](04_extraction/03_exports/03_state.csv) |
| [Q4 · Repeat purchases](06_analysis/04_customer_retention.md) | Select a follow-up window for a second-purchase experiment. | [SQL](04_extraction/01_sql/04_repeat.sql) · [CSV](04_extraction/03_exports/04_repeat.csv) · [Cohort SQL](04_extraction/01_sql/04_cohorts.sql) · [Cohorts](04_extraction/03_exports/04_cohorts.csv) |
| [Q5 · Customer value](06_analysis/05_rfm.md) | Select a reactivation audience using eight mutually exclusive RFM segments. | [SQL](04_extraction/01_sql/05_rfm.sql) · [Segments](04_extraction/03_exports/05_rfm.csv) |
| [Q6 · Delivery delays](06_analysis/06_delivery.md) | Prioritize routes by missed promises and inspect the long tail with percentiles and IQR. | [SQL](04_extraction/01_sql/06_delivery.sql) · [Routes](04_extraction/03_exports/06_delivery.csv) · [Promises](04_extraction/03_exports/06_promises.csv) |
| [Q7 · Customer ratings](06_analysis/07_reviews.md) | Check whether the relationship survives a change in review timing. | [SQL](04_extraction/01_sql/07_reviews.sql) · [Ratings](04_extraction/03_exports/07_reviews.csv) · [Gaps](04_extraction/03_exports/07_gap.csv) |
| [Q8 · Seller concentration](06_analysis/08_concentration.md) | Find the exact seller count covering 80% of revenue. | [SQL](04_extraction/01_sql/08_sellers.sql) · [Curve](04_extraction/03_exports/08_concentration.csv) |
| [Q9 · Seller performance](06_analysis/09_sellers.md) | Screen high-revenue sellers for recurring service issues. | [SQL](04_extraction/01_sql/09_attribution.sql) · [Matrix](04_extraction/03_exports/09_matrix.csv) · [Screen](04_extraction/03_exports/09_seller_screen.csv) |
| [Q10 · Installments](06_analysis/10_installments.md) | Compare basket values and check category mix before designing a test. | [SQL](04_extraction/01_sql/10_installments.sql) · [Bands](04_extraction/03_exports/10_installments.csv) · [Comparison](04_extraction/03_exports/10_comparison.csv) · [Categories](04_extraction/03_exports/10_category_check.csv) |

## Analytical methods

| Business question | Method | Interpretation |
|---|---|---|
| What drove growth? | Q1–Q3 · Sales decomposition and contribution by category and state | Separate changes in order count from changes in average order value. |
| Who might return? | Q4–Q5 · Fixed follow-up cohorts and RFM segmentation | Use recency, frequency and monetary value to assign each buyer to exactly one of eight segments (MECE). |
| Where do delays matter? | Q6 · P50, P75, P90, P95 and the interquartile range | Compare typical delivery times with the slowest routes. A long delivery can still meet its promise. |
| How do reviews vary? | Q7 · Spearman rank correlation and Wilson intervals | Compare low-rating rates before and after excluding reviews submitted before receipt. |
| Which sellers need review? | Q8–Q9 · Pareto analysis and a lower confidence bound | Locate the 80% sales threshold and screen for persistent low ratings. |
| Do larger baskets use more installments? | Q10 · Quartiles and category comparisons | Check whether differences persist within categories before testing a payment offer. |

Question numbers connect the files across folders. For example, follow [Q5 SQL](04_extraction/01_sql/05_rfm.sql) through [Python](04_extraction/02_python/02_q05_q10.py) to the [segments](04_extraction/03_exports/05_rfm.csv), [chart](05_visualization/02_charts/05_rfm.png) and [report](06_analysis/05_rfm.md).

## Reproduce

For a fresh database, follow the [notebook setup](02_cleaning/README.md) and [warehouse guide](03_warehouse/README.md). For an existing local MySQL 8 warehouse, use Python 3.11, the MySQL command-line client and a read-only login path for `olist_ecommerce`. From the repository root, install the [shared Python dependencies](requirements.txt) and run the [full analysis](run_all.py). Replace `olist_reader` with your local login path.

```sh
python3 -m pip install -r requirements.txt
MYSQL_LOGIN_PATH=olist_reader python3 run_all.py
```

The runner completes both extraction groups before generating charts, then [refreshes the dashboard](05_visualization/01_scripts/03_build_dashboard.py) from the CSVs. Q1–Q4 check sales, order and cohort totals. Q5–Q10 use Q1 as a baseline and reuse Q7 reviews and Q8 ranks in Q9. SQL returns intermediate records for Q5–Q10. Python keeps these records in memory and exports aggregate data. Seller results use sales rank in place of IDs.

To redraw figures from the published CSVs without MySQL, run the following commands from the repository root.

```sh
python3 run_all.py --charts-only
```

The Tableau package includes a 96-row aggregate CSV and its Hyper extract. It opens without MySQL. Each worksheet selects a single metric, so summing Amount across charts would mix units. The KPI banners and comments describe this snapshot. After changing the source data, refresh the extract from the revised aggregates, review the text in Tableau and save a new packaged workbook separately.

The CSVs store 1.30% as 1.30. Review the written findings and chart annotations after changing the source snapshot. The build script refreshes both the offline HTML and the overview image. GitHub Pages serves only `index.html` from the root of `gh-pages`. When the dashboard changes, publish the rebuilt HTML there as a separate commit.


## Limitations and next steps

- The historical snapshot covers September 2016 through August 2018. August is partial. Missing months remain gaps. Compare complete periods before extrapolating.
- The warehouse retains all order statuses. The ten analyses start with delivered orders and apply question-specific filters. They cannot estimate lost sales from cancellations.
- Review timing changes the observed gap in poor ratings from 53.14 to 10.15 percentage points. Investigate late routes separately from product complaints before attributing poor ratings to sellers.
- A retention experiment would need a randomized holdout and margin data. Historical purchase patterns alone cannot quantify incremental profit.

## Source and author

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) · Analysis by [Nguyễn Minh Trí](https://github.com/xxxigvper)
