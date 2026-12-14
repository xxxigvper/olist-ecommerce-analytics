# Q2 · Which categories generated sales and which drove growth?

[Portfolio](../README.md) · [Analysis code](../04_extraction/02_python/01_q01_q04.py) · [Chart code](../05_visualization/01_scripts/01_q01_q04.py) · [MySQL query](../04_extraction/01_sql/02_category.sql) · [Category data](../04_extraction/03_exports/02_category.csv)

**Health & Beauty led sales over the full observation period. Watches & Gifts added the most revenue year over year.** For merchandising, the first ranking identifies where stock availability matters most. The second identifies categories worth testing for expansion.

## How concentrated were sales?

![The first 18 categories account for 81.29% of product revenue](../05_visualization/02_charts/02_categories.svg)

The top five categories generated 39.83% of sales and the top ten generated 62.43%. The first 17 reached 79.69%. Adding Pet Shop brought the total to **81.29% across 18 of 72 groups**. Use those 18 groups to prioritize stock availability reviews. Keep a separate watchlist for smaller categories with rising demand.

## Price and volume explain the ranking

| Category | Items sold | Average price | Product revenue | Share |
|---|---:|---:|---:|---:|
| Health & Beauty | 9,465 | R$130.28 | R$1,233,132 | 9.33% |
| Watches & Gifts | 5,859 | R$199.04 | R$1,166,177 | 8.82% |
| Bed, Bath & Table | 10,953 | R$93.44 | R$1,023,435 | 7.74% |

Watches & Gifts sold 38% fewer items than Health & Beauty, yet trailed by only R$66,955 because its average price was R$68.76 higher. Bed, Bath & Table sold the most units of these three. A bundle test in that category could measure whether additional units lift margin per order after freight.

## Where did incremental sales come from?

| Category | H1 2017 | H1 2018 | Increase | Share of national increase |
|---|---:|---:|---:|---:|
| Watches & Gifts | R$131,264 | R$522,923 | R$391,659 | 11.02% |
| Health & Beauty | R$160,252 | R$532,809 | R$372,557 | 10.48% |
| Bed, Bath & Table | R$135,077 | R$417,063 | R$281,985 | 7.93% |

![H1 sales and year-over-year growth for 22 categories with a minimum baseline](../05_visualization/02_charts/02_category_matrix.svg)

The vertical line marks national growth of 181.61%. The horizontal line marks median H1 2018 sales of R$152,205 among the 22 named categories with at least 100 H1 2017 orders. This screening rule reduces the effect of very small baselines. It applies only to this chart.

- **Baby** grew 521.74% from R$33,377 and contributed 4.90% of the national increase. Test wider availability with a limited set of sellers before scaling.
- **Electronics** grew 322.87% but remained below the median in sales. Measure incremental margin per additional listing before expanding the assortment.
- **Cool Stuff** remained above the sales median despite slower growth of 45.22%. Check whether the gap reflects availability, traffic or conversion before changing prices.

## How the category ranking works

A Pareto analysis ranks categories by product sales and accumulates their shares until they cover 80% of sales. This gives a practical starting point for inventory reviews. A category's growth contribution uses its change in sales divided by the national change over the same period. A large category can rank highly on sales while adding little growth. Neither ranking captures profitability without costs.

## Scope and checks

The ranking covers the full sales history. Growth compares January–June in each year. Sales are additive across categories, but a single order can include several categories. Each item represents one delivered order line. Missing English labels remain in an unknown group worth R$175,967.21 (1.33%). The full ranking and growth denominator include this group. Category revenue reconciles to the monthly series in each half-year.

[Q3 examines where customers spent more](03_geographic_analysis.md).
