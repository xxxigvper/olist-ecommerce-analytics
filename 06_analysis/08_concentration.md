# Q8 · How concentrated are seller sales?

**533 of 2,970 sellers (17.95%) generated 80.02% of product sales.** The top 149 alone accounted for R$7.02M, or 53.06%.

**Monitor stock availability for the first 149 sellers.** Use automated alerts for ranks 150–533 and the [service review](09_sellers.md) to prioritize follow-up.

[**Tableau · Operations**](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/03Operations) · The top 533 sellers’ share changes with your selection. The ranking uses the full history.

<details>
<summary>Pareto calculation and sales concentration by rank</summary>

| Highest-ranked sellers | Share of sellers | Share of sales |
|---:|---:|---:|
| 10 | 0.34% | 13.27% |
| 149 | 5.02% | 53.06% |
| 297 | 10.00% | 67.11% |
| 532 | 17.91% | 79.98% |
| 533 | 17.95% | 80.02% |
| 594 | 20.00% | 82.29% |
| 1,485 | 50.00% | 96.69% |

**Pareto analysis.** The top 20% generated 82.29% of sales. To find the smallest group covering 80%, rank sellers by delivered product sales, break ties by seller ID and divide cumulative sales by R$13,221,498.11. Rank 532 reached 79.98%. Rank 533 crossed the threshold before rounding.

Each item contributes its price once, including on multi-seller orders. The 2,970 active sellers come from 3,095 seller records. The biggest seller contributed 1.72%.

Sales share measures exposure. Estimating lost sales would require stockout histories and evidence about substitute products.

</details>

[All questions](../README.md#analysis-guide) · [SQL](../04_extraction/01_sql/08_sellers.sql) · [Python](../04_extraction/02_python/02_q05_q10.py) · [Concentration CSV](../04_extraction/03_exports/08_concentration.csv)
