# Olist | E-commerce analytics

I analyzed **96,478 delivered orders** (R$13.22M in product sales) to explain growth and identify sellers who needed a service review.

**Tableau Public** · [Data Dictionary](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/00DataDictionary) · [Sales](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/01Sales) · [Customers](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/02Customers) · [Operations](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/03Operations) · [All 10 analyses](#analysis-guide)

**Try it** · In Sales, set **View by** to **Day** and select April 1–30, 2018. Sales rose **6.5%** against the preceding 30 days. Open **03 Operations** to see how delivery changed. Use **Revert** to reset.

| Skill | What I did | Evidence |
| --- | --- | --- |
| **SQL · MySQL 8** | Calculated a 1.30% 90-day repeat rate using window functions. | [Query](04_extraction/01_sql/04_repeat.sql) · [Results](04_extraction/03_exports/04_repeat.csv) |
| **Python · pandas** | Cleaned nine CSVs and detected 2,786 missing seller records in MySQL. | [Notebook](02_cleaning/data_cleansing.ipynb) · [Audit](03_warehouse/README.md#data-quality-findings) |
| **Data modeling** | Built three fact tables with shared customer and date dimensions. | [ER diagram](03_warehouse/model/README.md#entity-relationships) · [SQL](03_warehouse/03_facts.sql) |
| **Statistical analysis** | Flagged sellers with unusually high 1–2 star rates using Wilson intervals. | [Python](04_extraction/02_python/02_q05_q10.py) · [Seller results](04_extraction/03_exports/09_seller_screen.csv) |
| **Tableau** | Built a KPI dictionary and three dashboards with shared filters, 12 charts and 12 KPI cards with trends and period comparisons. | [Workbook](https://github.com/xxxigvper/olist-ecommerce-analytics/raw/refs/heads/main/05_visualization/Olist.twbx) |

## Which sellers need a closer look?

For late orders, **70% of reviews came in before delivery**. Excluding pre-delivery reviews from both groups narrowed the low-rating gap between late and on-time orders from **53.14 to 10.15 percentage points**.

[**16 of 103 sellers in the top sales quartile**](06_analysis/09_sellers.md) exceeded the threshold in both samples. I’d review their on-time orders first for recurring product complaints.

[![Tableau Operations dashboard showing late deliveries, low ratings, seller concentration and seller filters](https://public.tableau.com/views/Olist-BrazilianE-CommerceAnalytics/03Operations.png?:showVizHome=no)](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/03Operations)

[Open in Tableau](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/03Operations) · [Review timing](06_analysis/07_reviews.md) · [SQL](04_extraction/01_sql/07_reviews.sql) · [Confidence intervals](04_extraction/03_exports/07_gap.csv)

## Analysis guide

| Area | Recommendation | Reports |
| --- | --- | --- |
| Growth | Plan peak staffing around order volume, up 189% in H1 2018 vs. H1 2017. | [Q1 Sales](06_analysis/01_revenue_gmv_analysis.md) · [Q2 Categories](06_analysis/02_product_category_analysis.md) · [Q3 States](06_analysis/03_geographic_analysis.md) |
| Retention | Test reminders for lapsed high spenders who bought on one date (47.57% of sales). | [Q4 Cohorts](06_analysis/04_customer_retention.md) · [Q5 RFM](06_analysis/05_rfm.md) |
| Delivery | Investigate 2,460 late interstate orders with 22–28 days promised. | [Q6 Delays](06_analysis/06_delivery.md) · [Q7 Ratings](06_analysis/07_reviews.md) |
| Sellers | Monitor availability among the 533 sellers behind 80% of sales. | [Q8 Pareto](06_analysis/08_concentration.md) · [Q9 Service](06_analysis/09_sellers.md) |
| Payments | Test financing terms by category. Installment buyers spent twice as much at the median. | [Q10 Installments](06_analysis/10_installments.md) |

[All SQL queries](04_extraction/01_sql/) · [CSV results](04_extraction/03_exports/) · [KPI definitions](06_analysis/kpi_dictionary.md)

## Reproduce

<details>
<summary>Data pipeline and warehouse model</summary>

[01 Source](01_source/) → [02 Cleaning](02_cleaning/) → [03 Warehouse](03_warehouse/) → [04 Extraction](04_extraction/) → [05 Tableau](05_visualization/) → [06 Analysis](06_analysis/)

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
    F --> K[Daily MySQL aggregates]
    K --> I[Data Dictionary and 3 Tableau dashboards]
    H --> J[Findings and recommendations]
    I --> J
```

### Warehouse model

Three fact tables share customer and purchase date dimensions. Dashed lines represent logical joins. MySQL enforces the four dimension primary keys.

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

[Full Mermaid diagram](03_warehouse/model/README.md) · [Data dictionary](03_warehouse/data_dictionary.md) · [Validation SQL](03_warehouse/05_checks.sql)

</details>

<details>
<summary>Rebuild the extracts and open the Tableau workbook</summary>

Open [Olist.twbx](05_visualization/Olist.twbx) in Tableau to explore all 12 charts offline. Choose **Day**, **Week** or **Month** for the trend lines. Click **Purchase from** and **Purchase to** to choose dates from a calendar or type them directly. Dates, customer state, basket category, delivery route and seller group filter all three analysis tabs. [Metric definitions](06_analysis/kpi_dictionary.md#tableau-filters) explain which cohorts stay fixed.

To rebuild the 16 CSVs, follow the [cleaning](02_cleaning/README.md) and [warehouse](03_warehouse/README.md#build-order) guides. From the repository root, use Python 3.11 and the MySQL 8 client. Replace `olist_reader` with your read-only login path for `olist_ecommerce`.

```sh
python3 -m pip install -r requirements.txt
MYSQL_LOGIN_PATH=olist_reader python3 run_all.py
```

[run_all.py](run_all.py) runs Q1–Q4 before Q5–Q10 and checks totals. Q9 reuses the Q7 reviews and Q8 seller ranks. The CSVs use a 0–100 scale for percentages.

For Tableau, run the [daily query](04_extraction/01_sql/11_tableau_daily.sql) against the same warehouse. Export the result as UTF-8 `Daily.csv` with headers, replace the text source in Tableau, refresh the Hyper extract and republish. Some daily groups contain a single order. Run [the workbook check](04_extraction/02_python/03_check_tableau.py) to compare its embedded CSV with the published results and verify the filter assignments.

</details>

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) · Sep 2016 – Aug 2018 (partial) · [Nguyễn Minh Trí](https://github.com/xxxigvper)
