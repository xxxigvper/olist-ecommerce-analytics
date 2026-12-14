# 01 · Source data

Download the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). Extract all nine CSVs directly into `01_source/raw/` at the repository root.

| Stage | Files | Availability |
|---|---|---|
| Source | 8 data tables and 1 category translation table | Local only |
| [Python cleaning](../02_cleaning/README.md) | 8 cleaned CSVs in `02_cleaning/processed/` | Local only |
| [MySQL staging](../03_warehouse/README.md#build-order) | 7 imports. Geolocation stays separate because ZIP prefixes repeat. | Local only |
| [Analysis](../README.md#analysis-guide) | [16 aggregate CSVs](../04_extraction/03_exports/) with seller ranks in place of IDs | Published |

Keep row-level records, review text and credentials out of Git. See [KPI definitions](../06_analysis/kpi_dictionary.md) for the population behind each percentage.

[Portfolio](../README.md) · [Redraw charts without MySQL](../README.md#reproduce)
