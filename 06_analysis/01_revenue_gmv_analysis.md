# Q1 · What drove monthly sales and GMV?

[Portfolio](../README.md) · [Analysis code](../04_extraction/02_python/01_q01_q04.py) · [Chart code](../05_visualization/01_scripts/01_q01_q04.py) · [MySQL query](../04_extraction/01_sql/01_monthly.sql) · [Monthly data](../04_extraction/03_exports/01_monthly.csv)

**Higher order volume accounted for the entire sales increase.** Product revenue rose R$3.55 million between the first halves of 2017 and 2018. Lower average order value offset R$145,505 of the gain. For capacity planning, the order count and the timing of demand matter as much as the sales total.

![Monthly product sales and GMV from January 2017 to July 2018](../05_visualization/02_charts/01_sales.svg)

## What happened in November?

November 2017 generated R$987,765 in product sales, up **52.37%** from October. Orders rose 62.77% to 7,289 while average order value (AOV) fell 6.39% to R$135.51. On November 24 alone, shoppers spent **R$149,916.58**, or 15.18% of that month's sales. October's highest day accounted for just 4.63%.

Sales fell 26.50% in December. One November spike is insufficient to establish recurring seasonality or quantify the effect of a promotion. For the next high-volume event, check campaign dates and staff fulfillment against daily order peaks. Track dispatch delays and cancellations alongside revenue.

## How much growth came from larger baskets?

| Metric | Jan–Jun 2017 | Jan–Jun 2018 | Change |
|---|---:|---:|---:|
| Orders | 13,933 | 40,273 | +189.05% |
| Product revenue | R$1,957,152 | R$5,511,595 | +181.61% |
| AOV | R$140.47 | R$136.86 | −2.57% |
| Freight per order | R$21.79 | R$23.01 | +R$1.22 |
| GMV | R$2,260,767 | R$6,438,286 | +184.78% |
| Freight share of GMV | 13.43% | 14.39% | +0.96 pp |

Holding 2017 AOV fixed, the 26,340 additional orders contributed **R$3,699,948.42**. Applying the change in AOV to all 2018 orders reduced that amount by **R$145,505.31**. The two terms sum to R$3,554,443.11. This calculation uses unrounded half-year revenue divided by half-year orders and assigns the interaction to AOV.

Freight per order increased as product spend per order fell. Test complementary products that can ship together. Measure product revenue per visitor and freight per order, with conversion and contribution margin as guardrails. The order tables alone cannot measure abandoned baskets.

## How to read the growth figures

Average order value (AOV) divides product sales by distinct delivered orders. Month-over-month growth compares a month to the preceding calendar month using (current ÷ previous − 1) × 100. The first-half comparison uses the same six months in each year to reduce seasonal differences. Separating order count from AOV shows how much extra fulfillment capacity growth might require. It cannot identify what caused demand to change.

## Scope and checks

Using purchase dates for delivered orders, the export retains all 23 observed months. The trend starts in January 2017 because September and December 2016 each had one order and November 2016 was absent. It ends before August 2018, whose last observed purchase was August 29. Growth uses the preceding calendar month. The daily peak uses the earliest date in a tie.

Product revenue sums item prices. The project adds freight to calculate GMV. The monthly and category extracts reconcile on both measures. [Q2 explores the product mix](02_product_category_analysis.md).
