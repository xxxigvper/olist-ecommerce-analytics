# Olist | Sales growth and repeat purchases

**Product revenue grew 181.86% year over year in the first half of 2018. Did buyers also return more often?** Among buyers first observed in January–April, 90-day repeat purchase rates were similar in 2017 (1.17%) and 2018 (1.22%). The number of buyers in those cohorts grew from 7,090 to 26,487.

## Data preparation

[Executed Python notebook](notebook/data_cleansing.ipynb) · [Setup and before/after counts](notebook/README.md) · [MySQL build scripts](warehouse/)

The notebook converts nine raw CSVs into eight local exports. It parses timestamps, derives delivery measures and translates product categories. All six source relationship checks passed. A separate comparison with MySQL found missing records in staging, so the historical analyses use the coverage described in the [warehouse audit](warehouse/README.md#data-quality-findings).

## Analysis guide

| Question | Decision | Files |
|---|---|---|
| [Q1 · Monthly sales and GMV](docs/01_revenue_gmv_analysis.md) | Size fulfillment capacity around peak demand and separate order volume from basket value. | [SQL](sql/01_monthly.sql) · [CSV](data/01_monthly.csv) |
| [Q2 · Product categories](docs/02_product_category_analysis.md) | Identify the categories that sustain sales and those gaining ground. | [SQL](sql/02_category.sql) · [CSV](data/02_category.csv) |
| [Q3 · Geographic growth](docs/03_geographic_analysis.md) | Compare buyer reach, order frequency and spend across states. | [SQL](sql/03_state.sql) · [CSV](data/03_state.csv) |
| [Q4 · Repeat purchases](docs/04_customer_retention.md) | Select a follow-up window for a second-purchase experiment. | [SQL](sql/04_repeat.sql) · [CSV](data/04_repeat.csv) · [Cohorts](data/04_cohorts.csv) |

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

**Coverage warning.** The current seller dimension covers 309 of 3,095 seller IDs in the item fact. Seller location comparisons require a corrected load. The geographic analysis uses customer state.

## Data and scope

The [Olist Brazilian E-Commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) feeds a local MySQL 8 warehouse. These exports cover September 2016 through August 2018. August is partial. Missing months have no imputed sales. The monthly query leaves growth blank if the preceding calendar month is absent.

The sales marts count R$13,219,045.68 in item prices from 110,180 lines with matched order information. The filter excludes 2,470 of 112,650 lines without an order match. Freight is included only in the project’s GMV measure. Product sales do not measure platform earnings. The matching rule does not require delivered status. Orders containing multiple categories can appear in more than one category.

## Reproduce

1. To explore the snapshot, open any CSV under [data](data/) in Tableau. Percentage fields use percentage points, so 1.30 means 1.30%.
2. To rerun the SQL, use MySQL 8 with the existing olist_ecommerce schema and read access to fact_order_items, dim_customer, mart_sales_monthly and dim_product. For a fresh build with your own cleaned CSVs, follow the [warehouse guide](warehouse/README.md). It excludes raw customer records and credentials.
3. Run each SQL file in Workbench or run the following from the repository root with Python 3 and the MySQL command-line client. Set MYSQL_LOGIN_PATH to your own local login path.

```sh
MYSQL_LOGIN_PATH=chatgpt python3 refresh.py
```

The [refresh script](refresh.py) exports five aggregate CSVs and rebuilds six SVGs with [chart functions](charts.py). It compares category revenue with monthly revenue, state totals with first-half sales and orders, and cohort totals with each cumulative return count. The written findings describe the original snapshot and need review after a data refresh.
