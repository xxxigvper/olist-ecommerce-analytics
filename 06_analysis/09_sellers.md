# Q9 · Which high-revenue sellers warrant a service review?

**Start with 16 sellers that crossed the low-rating threshold in both response windows.** Together they generated R$1,128,253.89 in single-seller sales. Review their complaints before assigning responsibility. Ratings can reflect delivery, product quality or the platform experience.

![Four seller groups by revenue and evidence of elevated low scores](../05_visualization/02_charts/09_matrix.png)

## Why use a matrix?

The two axes separate commercial exposure from evidence of a service problem. P75 reserves the high-sales group for roughly the upper quarter of eligible sellers. A Wilson lower bound accounts for sample size, so a handful of poor ratings carries less weight than a similar proportion supported by hundreds of reviews. The four cells cover every eligible seller exactly once. Sellers below the review minimum remain outside the matrix and need separate monitoring.

## How the shortlist changes

Among 103 high-revenue sellers, 21 crossed the initial threshold. Their pooled low-score rate was 19.03% versus 10.88% for the other 82. Their late rates differed less, at 8.67% versus 6.82%.

Restricting feedback to answers at or after delivery retained 16 of those 21, cleared five and added four different sellers. One previously unflagged high-revenue seller had fewer than 50 remaining reviews. The two screens prioritize different follow-up questions.

| Q8 sales rank | Single-seller sales | Reviews | 1–2 stars | Late | First check |
|---:|---:|---:|---:|---:|---|
| 3 | R$186,461 | 1,655 | 16.98% | 10.04% | Compare carrier handoff times by route |
| 5 | R$184,661 | 957 | 25.08% | 9.24% | Sample low reviews on orders that arrived on time |
| 9 | R$133,542 | 872 | 16.06% | 8.19% | Check recurring issues by product |

For seller rank 5, 240 reviews were low and only 89 orders were late. Even if every late order produced a low score, at least 151 low scores occurred on orders that arrived on time. All 963 orders had measured delivery dates. A logistics-only intervention would miss a large part of the problem.

## Reproduce the screen

1. Exclude 1,275 multi-seller orders because an order-level rating cannot identify the responsible seller. The remaining 95,203 orders account for R$12,952,867.35. Adding R$268,630.76 of shared-order sales reconciles to Q8.
2. Require 50 reviews per seller to reduce noise. This leaves 411 sellers and 71,399 orders. High revenue starts at their P75 of R$21,465.27, based on all single-seller sales including unreviewed orders.
3. Flag a seller when the lower endpoint of the 95% Wilson interval for its 1–2 star rate exceeds the pooled rate of 12.63%. Each eligible seller falls into one of four mutually exclusive cells. An unflagged result can reflect limited evidence.
4. Hold seller membership and revenue fixed. Recalculate the pooled benchmark using only post-receipt answers (9.21%). Require 50 such answers before assigning a second flag. Filter the [screen](../04_extraction/03_exports/09_seller_screen.csv) to High and both flags. Rank is the full-sales rank from Q8 and can be matched to the local SQL result.

The minimum sample and quartile are screening choices. The benchmark includes each seller, repeated comparisons have no multiplicity correction and product mix varies. Use the shortlist for investigation, never as an automatic penalty.

[Attribution SQL](../04_extraction/01_sql/09_attribution.sql) · [Reviews](../04_extraction/01_sql/07_reviews.sql) · [Ranks](../04_extraction/01_sql/08_sellers.sql) · [Matrix](../04_extraction/03_exports/09_matrix.csv) · [Portfolio](../README.md) · [Analysis code](../04_extraction/02_python/02_q05_q10.py) · [Chart code](../05_visualization/01_scripts/02_q05_q10.py)
