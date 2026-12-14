# Olist data files

[Portfolio](../README.md) · [Cleaning](../02_cleaning/README.md) · [MySQL import](../03_warehouse/README.md) · [Field definitions](../03_warehouse/data_dictionary.md)

Download the [original Olist dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). Paths below start at the repository root.

| Folder | Contents | Published on GitHub |
|---|---|---|
| `01_source/raw/` | Nine unmodified CSVs, including the category translation table | No |
| `02_cleaning/processed/` | Eight cleaned CSVs from the notebook. Seven feed MySQL. Geolocation stays separate. | No |
| [04_extraction/03_exports/](../04_extraction/03_exports/) | Sixteen aggregate CSVs for Q1–Q10 | Yes |

## Choose a workflow

- **Review the findings.** Start with the [analysis guide](../README.md#analysis-guide). Each row links to its query and published tables. No download or database is required.
- **Redraw the charts.** Use the published CSVs and the [offline commands](../README.md#reproduce). The dashboard embeds ten of the sixteen tables. The other exports support detailed comparisons.
- **Rebuild from source.** Create `01_source/raw/` and extract all nine files directly into it. Follow the cleaning and import guides above. Run the full analysis only after reconciling staging.

Keep row-level exports, review text and local connection settings out of Git. The seller tables publish ranks instead of seller IDs. Percentages use a 0–100 scale. Check the [metric definitions](../06_analysis/kpi_dictionary.md) before comparing tables with different eligibility rules.
