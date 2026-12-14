# Q6 · Where should operations investigate delivery delays?

**Interstate shipments with 22–28 days promised produced 2,460 late orders, 37.65% of all late deliveries.** The 15–21 day interstate band had a higher late rate (12.43%) but fewer misses (1,049). Start with the larger pool if the goal is to prevent the most missed promises.

![Delivery time percentiles by route](../05_visualization/02_charts/06_delivery.png)

## Reading the percentiles

P50 is the median. P75, P90 and P95 are the delivery times by which roughly 75%, 90% and 95% of measured orders arrived. At P95, about one in twenty took longer. The interquartile range (IQR) spans the middle half of observations and is less sensitive to extreme durations than the full range. One shared fence allows comparisons across routes, although it can flag more orders on routes that are typically slower.

## Delivery speed and missed promises

| Route | Orders | P50 days | P75 | P90 | P95 | Late |
|---|---:|---:|---:|---:|---:|---:|
| Same state | 34,234 | 6.59 | 9.91 | 14.28 | 18.33 | 4.56% |
| Interstate | 60,961 | 12.84 | 18.43 | 26.36 | 33.27 | 8.14% |
| Multiple sellers | 1,275 | 7.93 | 11.55 | 16.51 | 20.29 | 1.02% |
| All measured orders | 96,470 | 10.22 | 15.72 | 23.10 | 29.27 | 6.77% |

Interstate routes had nine more days of median promised time, yet their late rate was 3.58 percentage points higher. Comparing similar promises narrows the gap to 0.38 points for promises of up to 14 days. It widens to 6.36 points for 22–28 days. Route, distance, product mix and season can vary together.

## How much does the long tail matter?

The middle 50% took 6.77–15.72 days. Using unrounded values, the upper IQR fence was **P75 + 1.5 × (P75 − P25) = 29.15 days**. The 4,896 observations above it accounted for 5.08% of measured orders and 3,766 of 6,534 late deliveries (57.64%). Of these long, late shipments, 3,450 were interstate.

Keep these orders in the analysis. A long delivery can still meet its promise, as 1,130 did. The fence is a diagnostic threshold. For a pilot, monitor interstate handoff and carrier transit separately, track P95 and late orders per 1,000, and check that any improvement holds without extending the promised window.

## Scope

One row per delivered order. Eight orders lack an actual delivery date and are excluded. Multi-seller orders form their own group before state comparison. The promise table covers only single-seller orders. Lead time measures elapsed seconds divided by 86,400. A miss means receipt on a later calendar date than promised. Quantiles use linear interpolation.

[SQL](../04_extraction/01_sql/06_delivery.sql) · [Route distribution](../04_extraction/03_exports/06_delivery.csv) · [Promise bands](../04_extraction/03_exports/06_promises.csv) · [Portfolio](../README.md) · [Analysis code](../04_extraction/02_python/02_q05_q10.py) · [Chart code](../05_visualization/01_scripts/02_q05_q10.py)
