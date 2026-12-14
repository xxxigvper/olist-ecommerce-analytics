# KPI dictionary

[Portfolio](../../README.md) · [Data dictionary](data_dictionary.md)

Use delivered orders by purchase date. The snapshot spans September 2016 to August 2018, with a partial final month. Amounts are BRL. A CSV field ending in `_pct` uses 0–100 units. A difference ending in `_pp` is in percentage points. Mart ratios use 0–1 units for proportions. Round only after aggregation. An unavailable denominator gives an undefined rate.

## Sales and growth

| Metric | Formula and unit | Scope |
|---|---|---|
| Product revenue | Sum item price once per order line | [Q1](../analysis/01_revenue_gmv_analysis.md). R$13,221,498.11. Gross merchandise sales excluding freight, distinct from platform earnings. |
| Freight and GMV | Freight = sum of line freight. Project GMV = revenue + freight | R$2,198,275.64 and R$15,419,773.75 respectively |
| Orders and AOV | Count distinct order IDs. AOV = product revenue ÷ orders | 96,478 orders. Recompute AOV from totals for each period. |
| Average item price | Product revenue ÷ item lines | 110,197 lines. Repeated products can occupy multiple lines. |
| Freight share | Freight ÷ GMV × 100 | The mart freight-to-revenue ratio uses product revenue instead. |
| MoM and H1 growth | 100 × (current ÷ prior − 1) | MoM requires the preceding calendar month. H1 compares January–June 2018 with January–June 2017. |
| Category share and cumulative share | Category sales ÷ total sales × 100. Accumulate in descending sales order. | [Q2](../analysis/02_product_category_analysis.md). Include unknown. |
| Growth contribution | 100 × segment sales change ÷ national sales change | [Q3](../analysis/03_geographic_analysis.md). Declines can give negative shares. |
| Buyer frequency and spend | Orders ÷ unique buyers and product sales ÷ unique buyers | Within each customer state and half-year. Count a buyer once per state and period. |

## Customers and payments

| Metric | Formula and unit | Scope |
|---|---|---|
| Repeat purchase rate | Buyers with a second distinct purchase date by day N ÷ eligible buyers × 100 | [Q4](../analysis/04_customer_retention.md). N = 30, 60 or 90. Same 69,406 buyers first seen by May 2, 2018, observed through July 31. |
| RFM recency | August 30, 2018 minus last purchase date, in days | [Q5](../analysis/05_rfm.md). Recent = 1–90. Older = 91+. |
| RFM frequency | Count distinct purchase dates per buyer | One date versus two or more dates. Several orders can occur on one date. |
| RFM monetary value | Sum item prices per buyer | High ≥ P75 (R$154.7375). Segment shares divide by 93,358 buyers or total sales. |
| Basket by installment plan | Median and percentiles of order product value, grouped by installment count | [Q10](../analysis/10_installments.md). One credit-card record with positive terms. Within-category check requires 100 orders per group and one known category. |

## Delivery, ratings and sellers

| Metric | Formula and unit | Scope |
|---|---|---|
| Lead time | Elapsed seconds from purchase to receipt ÷ 86,400 | [Q6](../analysis/06_delivery.md). Use one observation per measured order. P50, P75, P90 and P95 use linear interpolation. |
| Late rate | Orders received after the promised calendar date ÷ measured orders × 100 | 6,534 ÷ 96,470 = 6.77%. Exclude eight missing delivery dates. |
| Long delivery | Lead time > P75 + 1.5 × (P75 − P25) | One global fence of about 29.15 days. Keep observations above it. |
| Low score rate | Latest 1–2 star reviews ÷ eligible reviewed orders × 100 | [Q7](../analysis/07_reviews.md). Require observed timing. Repeat with response timestamp ≥ receipt. |
| Rating gap and correlation | Late low-score rate minus on-time rate in pp. Spearman = correlation of signed delay ranks and score ranks. | Wilson intervals for proportions, Newcombe intervals for the gap. Observational comparisons. |
| Seller concentration | Running sum of ranked seller item sales ÷ all sales × 100 | [Q8](../analysis/08_concentration.md). Smallest rank reaching 80% before rounding. |
| Seller screen | Lower 95% Wilson bound for a seller’s low-score rate exceeds the pooled eligible review rate | [Q9](../analysis/09_sellers.md). Single-seller orders and ≥50 reviews. High sales ≥ P75 among eligible sellers. Post-delivery screen recomputes the benchmark and requires 50 qualifying answers. |
| Attributed sales share | Single-seller sales ÷ all item sales for that seller × 100 | Q9 uses only single-seller orders for service attribution. The rank references Q8 full sales. |
