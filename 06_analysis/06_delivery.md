# Q6 · Where should operations investigate delays?

**Interstate orders with 22–28 days promised accounted for 2,460 late deliveries** (37.65% of all misses). The 15–21 day group had a higher late rate, 12.43% vs. 8.98%, but only 1,049 misses.

**Audit carrier handoffs in the 22–28 day group first.** Track P95 delivery time and late orders per 1,000 while keeping promised windows fixed.

[**Tableau · Operations**](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/03Operations) · Compare late rates over time and by route (top row).

**Long deliveries and late deliveries differ.** Orders taking over 29.15 days made up 5.08% of measured orders and 57.64% of late deliveries.

<details>
<summary>Route percentiles, IQR threshold and exclusions</summary>

| Route | Orders | P50 days | P75 | P90 | P95 | Late |
|---|---:|---:|---:|---:|---:|---:|
| Same state | 34,234 | 6.59 | 9.91 | 14.28 | 18.33 | 4.56% |
| Interstate | 60,961 | 12.84 | 18.43 | 26.36 | 33.27 | 8.14% |
| Multiple sellers | 1,275 | 7.93 | 11.55 | 16.51 | 20.29 | 1.02% |
| All measured orders | 96,470 | 10.22 | 15.72 | 23.10 | 29.27 | 6.77% |

P50 is the median. P75, P90 and P95 show how long 75%, 90% and 95% of orders took to arrive. Interstate deliveries had a 3.58 percentage point higher late rate than same-state deliveries. The gap was 0.38 points for promises up to 14 days and 6.36 points for 22–28 days.

**Interquartile range (IQR).** The middle half took 6.77–15.72 days. The upper threshold was P75 + 1.5 × (P75 − P25) = 29.15 days using unrounded values. Of 4,896 orders above it, 3,766 were late and 1,130 met their promise. I kept both groups. A common threshold flags more orders on slower routes.

**Scope.** One row per delivered order. Eight lacked delivery dates. Elapsed days use seconds divided by 86,400. Late means receipt after the promised calendar date. Quantiles use linear interpolation. Multi-seller orders form a separate group and are excluded from promise comparisons. Distance, product mix and season may differ by route.

</details>

[All questions](../README.md#analysis-guide) · [SQL](../04_extraction/01_sql/06_delivery.sql) · [Python](../04_extraction/02_python/02_q05_q10.py) · [Delivery CSV](../04_extraction/03_exports/06_delivery.csv) · [Promises CSV](../04_extraction/03_exports/06_promises.csv)
