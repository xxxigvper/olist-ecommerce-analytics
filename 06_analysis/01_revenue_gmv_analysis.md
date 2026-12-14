# Q1 · What drove sales growth?

**Order volume drove the R$3.55M increase.** From H1 2017 to H1 2018, delivered orders rose 189.05%, product sales rose 181.61% and average order value (AOV) fell 2.57%.

**Plan staffing around daily peaks.** November 24 alone accounted for 15.18% of November 2017 sales. Check campaign dates before treating this spike as seasonal.

[**Tableau · Sales**](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/01Sales) · Compare sales and delivered orders by day, week or month (left column).

<details>
<summary>Sales decomposition, peak demand and scope</summary>

| Metric | Jan–Jun 2017 | Jan–Jun 2018 | Change |
|---|---:|---:|---:|
| Orders | 13,933 | 40,273 | +189.05% |
| Product revenue | R$1,957,152 | R$5,511,595 | +181.61% |
| AOV | R$140.47 | R$136.86 | −2.57% |
| Freight per order | R$21.79 | R$23.01 | +R$1.22 |
| GMV | R$2,260,767 | R$6,438,286 | +184.78% |
| Freight share of GMV | 13.43% | 14.39% | +0.96 pp |

**Order count × AOV.** At 2017 AOV, the 26,340 additional orders added R$3,699,948.42. Applying the AOV change to all 2018 orders subtracts R$145,505.31, leaving R$3,554,443.11. This assigns the interaction to AOV. Calculations use unrounded half-year totals.

**Peak demand.** November 2017 sales rose 52.37% month over month to R$987,765. Orders rose 62.77% to 7,289 while AOV fell 6.39% to R$135.51. The peak day generated R$149,916.58. Sales fell 26.50% in December. Track dispatch delays and cancellations during the next campaign.

**Scope.** Product sales sum item prices. GMV includes freight. AOV divides sales by distinct delivered orders. The CSV retains 23 observed months. Tableau covers September 15, 2016 through August 29, 2018. Both boundary months are partial. Growth requires consecutive months. [Category totals](02_product_category_analysis.md) reconcile to monthly sales and GMV.

</details>

[All questions](../README.md#analysis-guide) · [SQL](../04_extraction/01_sql/01_monthly.sql) · [Python](../04_extraction/02_python/01_q01_q04.py) · [Monthly CSV](../04_extraction/03_exports/01_monthly.csv)
