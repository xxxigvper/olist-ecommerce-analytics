# 02 · Data cleaning with pandas

[Executed notebook](data_cleansing.ipynb) · [Staging audit](../03_warehouse/README.md#data-quality-findings) · [Portfolio](../README.md)

I checked row keys and six relationships, derived delivery metrics and translated product categories. All six checks passed before import.

- **Delivery dates.** Eight of 96,478 delivered orders lacked an actual delivery date. I kept their late flags null and calculated the late rate on 96,470 orders.
- **Product categories.** A left join kept 610 products without a category and 13 without an English translation.
- **Geolocation.** Multiple records share a ZIP prefix. Keeping this file separate prevents joins from multiplying sales.

<details>
<summary>All eight outputs, row counts and validation rules</summary>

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

</details>

## Run locally

Download the [nine source files](../01_source/README.md). From the repository root in a Python 3.11 environment, run

```sh
python -m pip install -r requirements.txt jupyterlab
python -m jupyterlab 02_cleaning/data_cleansing.ipynb
```

Select the matching kernel and run all cells. The notebook replaces files of the same name in `02_cleaning/processed/`. Both data folders stay local. To compare results in a separate folder, set the paths before starting Jupyter.

```sh
OLIST_RAW_DIR="$PWD/01_source/raw" OLIST_CLEAN_DIR="$PWD/02_cleaning/processed/comparison" python -m jupyterlab 02_cleaning/data_cleansing.ipynb
```

Next, [import seven files into MySQL](../03_warehouse/README.md#build-order) and reconcile the staging tables by key and field.
