# Preparing the Olist data

[Open the executed notebook](data_cleansing.ipynb) · [MySQL build order](../03_warehouse/README.md) · [Portfolio](../README.md)

The Python step reads nine CSV files and produces eight. It adds eleven fields to orders, joins the English category lookup to products and preserves the grain of each base table. Seven exports feed MySQL. Geolocation stays separate because one ZIP prefix can match many observations.

## Run locally

1. Download the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) and extract its nine CSV files directly into `01_source/raw/` at the repository root. The first cell lists the expected filenames.
2. Use Python 3.11 with the [tested dependencies](../requirements.txt). From the repository root, run the commands below in a dedicated environment.
3. Select the matching kernel in Jupyter and run all cells in order. By default the notebook writes to `02_cleaning/processed/`. Use the optional environment variables below to read a different directory or protect prior exports.

```sh
python -m pip install -r requirements.txt jupyterlab
python -m jupyterlab 02_cleaning/data_cleansing.ipynb
```

For example, to compare with an existing export, start Jupyter with a separate destination.

```sh
OLIST_RAW_DIR="$PWD/01_source/raw" OLIST_CLEAN_DIR="$PWD/02_cleaning/processed/comparison" python -m jupyterlab 02_cleaning/data_cleansing.ipynb
```

Both data directories are ignored by Git. The notebook shows aggregate results only. No database credentials are needed to run the Python step.

## What changed?

| Output | Rows | Columns before → after | Transformation or validation |
|---|---:|---:|---|
| orders_clean.csv | 99,441 | 8 → 19 | Parse five timestamps, derive two elapsed intervals, calendar-day delay, a nullable late flag and seven purchase calendar fields |
| products_clean.csv | 32,951 | 9 → 10 | Join 71 translation rows, keep 623 products without an English category |
| order_items_clean.csv | 112,650 | 7 → 7 | Parse shipping deadlines and validate each order and item sequence |
| payments_clean.csv | 103,886 | 5 → 5 | Verify the order and payment sequence pair |
| reviews_clean.csv | 99,224 | 7 → 7 | Parse two timestamps and preserve missing free text and multiline comments |
| customers_clean.csv | 99,441 | 5 → 5 | Check customer record keys and keep the repeat-buyer identifier |
| sellers_clean.csv | 3,095 | 4 → 4 | Verify seller IDs and item coverage |
| geolocation_clean.csv | 1,000,163 | 5 → 5 | Report 261,831 duplicate rows and retain the original observations |

The six relationship checks found zero unmatched rows before import. A second check compared each exported field against MySQL by row key after import.

## Interpretation and limits

- **Delivery timing.** Compare delivery and estimate by calendar date. Of 96,478 delivered orders, 96,470 have an actual delivery date and 6,534 arrived late (6.77%). All 2,965 orders without actual delivery timestamps retain a null flag across statuses.
- **Category coverage.** The source has 610 products without a category. Another 13 have a category without a translation. The left join retains all of them.
- **Handoff to MySQL.** Source checks cannot establish that every CSV record was loaded. The [staging audit](../03_warehouse/README.md#data-quality-findings) compares the exported files with the reporting database.
