# Q2 · Which categories generated sales and which drove growth?

[Portfolio](../README.md) · [MySQL query](../sql/02_category.sql) · [Category data](../data/02_category.csv)

**Health & Beauty led sales over the full observation period. Watches & Gifts added the most revenue year over year.** For merchandising, the first ranking identifies where stock availability matters most. The second identifies categories worth testing for expansion.

## How concentrated were sales?

![The first 18 categories account for 81.28% of product revenue](../images/categories.svg)

The top five categories generated 39.83% of sales and the top ten generated 62.43%. The first 17 reached 79.68%. Adding Pet Shop brought the total to **81.28% across 18 of 73 groups**. Use those 18 groups to prioritize stock availability reviews. Keep a separate watchlist for smaller categories with rising demand.

## Price and volume explain the ranking

| Category | Items sold | Average price | Product revenue | Share |
|---|---:|---:|---:|---:|
| Health & Beauty | 9,467 | R$130.26 | R$1,233,212 | 9.33% |
| Watches & Gifts | 5,857 | R$199.06 | R$1,165,899 | 8.82% |
| Bed, Bath & Table | 10,952 | R$93.44 | R$1,023,301 | 7.74% |

Watches & Gifts sold 38% fewer items than Health & Beauty, yet trailed by only R$67,313 because its average price was R$68.80 higher. Bed, Bath & Table sold the most units of these three. A bundle test in that category could measure whether additional units lift margin per order after freight.

## Where did incremental sales come from?

| Category | H1 2017 | H1 2018 | Increase | Share of national increase |
|---|---:|---:|---:|---:|
| Watches & Gifts | R$131,264 | R$522,923 | R$391,659 | 11.01% |
| Health & Beauty | R$160,252 | R$532,839 | R$372,587 | 10.48% |
| Bed, Bath & Table | R$134,943 | R$417,063 | R$282,119 | 7.93% |

![H1 sales and year-over-year growth for 22 categories with a minimum baseline](../images/matrix.svg)

The vertical line marks national growth of 181.86%. The horizontal line marks median H1 2018 sales of R$152,205 among the 22 named categories with at least 100 H1 2017 orders. This screening rule reduces the effect of very small baselines. It applies only to this chart.

- **Baby** grew 559.98% from R$31,443 and contributed 4.95% of the national increase. Test wider availability with a limited set of sellers before scaling.
- **Electronics** grew 322.87% but remained below the median in sales. Measure incremental margin per additional listing before expanding the assortment.
- **Cool Stuff** remained above the sales median despite slower growth of 45.48%. Check whether the gap reflects availability, traffic or conversion before changing prices.

## Scope and checks

The ranking covers the full sales history. Growth compares January–June in each year. Sales are additive across categories, but a single order can include several categories. Items count matched order lines, not distinct products. Missing English labels remain in an unknown group worth R$172,610.64 (1.31%). The full ranking and growth denominator include this group. Category revenue reconciles to the monthly series in each half-year.

[Q3 examines where customers spent more](03_geographic_analysis.md).
