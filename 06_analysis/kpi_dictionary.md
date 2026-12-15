# KPI dictionary

[Portfolio](../README.md) · [Data dictionary](../03_warehouse/data_dictionary.md)

Use delivered orders by purchase date. The snapshot spans September 2016 to August 2018, with a partial final month. Amounts are BRL. A CSV field ending in `_pct` uses 0–100 units. A difference ending in `_pp` is in percentage points. Mart ratios use 0–1 units for proportions. Round only after aggregation. An unavailable denominator gives an undefined rate.

## Sales and growth

| Metric | Formula and unit | Scope |
|---|---|---|
| Product revenue | Sum item price once per order line | [Q1](01_revenue_gmv_analysis.md). R$13,221,498.11. Gross merchandise sales excluding freight, distinct from platform earnings. |
| Freight and GMV | Freight = sum of line freight. Project GMV = revenue + freight | R$2,198,275.64 and R$15,419,773.75 respectively |
| Orders and AOV | Count distinct order IDs. AOV = product revenue ÷ orders | 96,478 orders. Recompute AOV from totals for each period. |
| Average item price | Product revenue ÷ item lines | 110,197 lines. Repeated products can occupy multiple lines. |
| Freight share | Freight ÷ GMV × 100 | The mart freight-to-revenue ratio uses product revenue instead. |
| MoM and H1 growth | 100 × (current ÷ prior − 1) | MoM requires the preceding calendar month. H1 compares January–June 2018 with January–June 2017. |
| Category share and cumulative share | Category sales ÷ total sales × 100. Accumulate in descending sales order. | [Q2](02_product_category_analysis.md). Include unknown. |
| Growth contribution | 100 × segment sales change ÷ national sales change | [Q3](03_geographic_analysis.md). Declines can give negative shares. |
| Buyer frequency and spend | Orders ÷ unique buyers and product sales ÷ unique buyers | Within each customer state and half-year. Count a buyer once per state and period. |

## Customers and payments

| Metric | Formula and unit | Scope |
|---|---|---|
| Repeat purchase rate | Buyers with a second distinct purchase date by day N ÷ eligible buyers × 100 | [Q4](04_customer_retention.md). N = 30, 60 or 90. Same 69,406 buyers first seen by May 2, 2018, observed through July 31. |
| RFM recency | August 30, 2018 minus last purchase date, in days | [Q5](05_rfm.md). Recent = 1–90. Older = 91+. |
| RFM frequency | Count distinct purchase dates per buyer | One date versus two or more dates. Several orders can occur on one date. |
| RFM monetary value | Sum item prices per buyer | High ≥ P75 (R$154.7375). Segment shares divide by 93,358 buyers or total sales. |
| Basket by installment plan | Median and percentiles of order product value, grouped by installment count | [Q10](10_installments.md). One credit-card record with positive terms. Within-category check requires 100 orders per group and one known category. |

## Delivery, ratings and sellers

| Metric | Formula and unit | Scope |
|---|---|---|
| Lead time | Elapsed seconds from purchase to receipt ÷ 86,400 | [Q6](06_delivery.md). Use one observation per measured order. P50, P75, P90 and P95 use linear interpolation. |
| Late rate | Orders received after the promised calendar date ÷ measured orders × 100 | 6,534 ÷ 96,470 = 6.77%. Exclude eight missing delivery dates. |
| Long delivery | Lead time > P75 + 1.5 × (P75 − P25) | One global fence of about 29.15 days. Keep observations above it. |
| Low score rate | Latest 1–2 star reviews ÷ eligible reviewed orders × 100 | [Q7](07_reviews.md). Require observed timing. Repeat with response timestamp ≥ receipt. |
| Rating gap and correlation | Late low-score rate minus on-time rate in pp. Spearman = correlation of signed delay ranks and score ranks. | Wilson intervals for proportions, Newcombe intervals for the gap. Observational comparisons. |
| Seller concentration | Running sum of ranked seller item sales ÷ all sales × 100 | [Q8](08_concentration.md). Smallest rank reaching 80% before rounding. |
| Seller screen | Lower 95% Wilson bound for a seller’s low-score rate exceeds the pooled eligible review rate | [Q9](09_sellers.md). Single-seller orders and ≥50 reviews. High sales ≥ P75 among eligible sellers. Post-delivery screen recomputes the benchmark and requires 50 qualifying answers. |
| Attributed sales share | Single-seller sales ÷ all item sales for that seller × 100 | Q9 uses only single-seller orders for service attribution. The rank references Q8 full sales. |

## Tableau filters

[Daily SQL](../04_extraction/01_sql/11_tableau_daily.sql) groups delivered baskets by purchase date and the dimensions used in Tableau. Each order contributes once. The dashboard divides filtered totals to calculate rates and average order value. A blank rate means the denominator is zero.

| Control | Effect |
|---|---|
| View by | Day, Monday-start week or calendar month. Changes trend granularity only. |
| Purchase from / Purchase to | Select or enter both dates, inclusive, within 15 September 2016 to 29 August 2018. The first and last buckets may be partial. No sales are imputed for missing dates. |
| Customer state | Shipping destination. The chart groups smaller states, but the filter lists all 27. |
| Basket category | Seven leading categories, other categories and mixed baskets. Q2 allocates each item separately. |
| Delivery route | Same state, interstate or multi-seller. Late rates exclude missing arrival dates. |
| Seller group | **Flagged twice** isolates single-seller orders from the 16 high-sales sellers in Q9. Other single-seller orders and multi-seller orders form separate groups. |

**Reading the cards.** The number covers the selected dates. The small line shows the same metric by day, week or month. Arrows compare the entire selection with the immediately preceding span of the same length, with identical dimension filters. April 1–30, 2018 compares with March 2–31, 2018. Counts, currency and order value show relative change. Rates and shares show percentage points (pp). An upward arrow means a higher value, which can be unfavorable for delays and low ratings.

If the earlier window starts before the dataset or the selection ends after the dataset, the card shows trend frequency instead. A missing baseline or a zero denominator cannot support a relative change. Comparisons of eligible buyers, repeat buyers and repeat rates stop after May 2, 2018 to avoid comparing incomplete follow-up with complete cohorts.

**Rate trends.** A single observation produced a 100% late rate in September 2016 and a 100% repeat rate in December 2016. The two rate lines omit periods with fewer than two measured orders or eligible buyers after filtering. KPI cards keep all eligible observations. This display rule does not make small samples reliable.

**Customers.** Filters select first purchases for acquisition and retention. If a buyer has multiple first-day orders, the lowest order ID breaks the tie. A return counts on any later purchase date within 90 days, even outside the selection. Eligibility ends May 2, 2018. Segment sales count all selected orders using the August 30 RFM classification. The payment chart shows mean basket value. Q10 reports medians and percentiles separately.

**Operations.** Q8 ranks and Q9 flags use the full history. The top 533 sellers' share equals their item sales in the selection divided by all selected item sales. The two review charts use the latest response per measured order, first for all responses, then only those at or after receipt.
