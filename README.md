# Olist | Sales growth and repeat purchases

**Product revenue grew 181.86% year over year in the first half of 2018. Did buyers also return more often?** Among buyers first observed in January–April, 90-day repeat purchase rates were similar in 2017 (1.17%) and 2018 (1.22%). The number of buyers in those cohorts grew from 7,090 to 26,487.

[Customer analysis](docs/retention.md) · [MySQL queries](sql/) · [Tableau-ready extracts](data/) · [Refresh script](refresh.py)

![Timing of the first return within 90 days](images/repeat.svg)

## Findings

| Business question | Finding | Evidence |
|---|---|---|
| When did sales peak? | November 2017 generated R$987,648.07, up 52.36% from October. | [SQL](sql/01_monthly.sql) · [CSV](data/01_monthly.csv) |
| Which categories led sales? | Health & Beauty led with R$1,233,211.61. The top five generated 39.83% of revenue. | [SQL](sql/02_category.sql) · [CSV](data/02_category.csv) |
| Where did growth come from? | São Paulo accounted for 42.21% of the national increase in H1 2018 versus H1 2017. Its average order value fell from R$132.09 to R$126.59. | [SQL](sql/03_state.sql) · [CSV](data/03_state.csv) |
| How many buyers returned? | 905 of 69,396 eligible buyers purchased on another date within 90 days. | [SQL](sql/04_repeat.sql) · [CSV](data/04_repeat.csv) · [Cohorts](data/04_cohorts.csv) |

## Sales charts

![Five highest monthly sales totals](images/sales.svg)
![Top five category shares](images/categories.svg)
![State contributions to H1 growth](images/states.svg)

## Data and scope

The [Olist Brazilian E-Commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) feeds a local MySQL 8 warehouse. These exports cover September 2016 through August 2018. August is partial. Missing months have no imputed sales. The monthly query leaves growth blank if the preceding calendar month is absent.

The sales marts count R$13,219,045.68 in item prices from 110,180 lines with matched order information. Freight is included only in the project’s GMV measure. Product sales do not measure platform earnings. The matching rule does not require delivered status. Orders containing multiple categories can appear in more than one category.

## Reproduce

1. To explore the snapshot, open any CSV under [data](data/) in Tableau. Percentage fields use percentage points, so 1.30 means 1.30%.
2. To rerun the SQL, use MySQL 8 with the existing olist_ecommerce schema and read access to fact_order_items, dim_customer, mart_sales_monthly and mart_category_performance. This analysis repository starts from those prepared tables. It excludes raw customer records and credentials.
3. Run each SQL file in Workbench or run the following from the repository root with Python 3 and the MySQL command-line client. Set MYSQL_LOGIN_PATH to your own local login path.

```sh
MYSQL_LOGIN_PATH=chatgpt python3 refresh.py
```

The script refreshes five aggregate CSVs and four SVGs. It compares category revenue with monthly revenue, state totals with first-half sales and orders, and cohort totals with each cumulative return count. The written findings describe the original snapshot and need review after a data refresh.
