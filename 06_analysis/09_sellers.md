# Q9 · Which sellers warrant a service review?

**16 of the 103 sellers in the top sales quartile exceeded the low-rating threshold in both review windows.** Together they generated R$1.13M in single-seller sales.

**Start with seller rank 5.** This seller had 240 low ratings and only 89 late orders. At least **151 low ratings** came from on-time orders. Inspect product complaints before attributing the problem to delivery.

[**Tableau · Operations**](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/03Operations) · Set **Seller group** to **Flagged twice** and compare late deliveries with low ratings.

Using all reviews, the screen flagged 21 sellers in the top sales quartile and 31 in the other quartiles. Restricting responses to those at or after receipt retained 16 of the 21 flagged sellers in the top quartile and added four others.

<details>
<summary>Seller examples and statistical screening rules</summary>

| Q8 sales rank | Single-seller sales | Reviews | 1–2 stars | Late | First check |
|---:|---:|---:|---:|---:|---|
| 3 | R$186,461 | 1,655 | 16.98% | 10.04% | Compare carrier handoff times by route |
| 5 | R$184,661 | 957 | 25.08% | 9.24% | Sample low reviews on orders that arrived on time |
| 9 | R$133,542 | 872 | 16.06% | 8.19% | Check recurring issues by product |

**How I selected sellers**

1. Exclude 1,275 multi-seller orders because a single rating cannot identify which seller was responsible. The 95,203 remaining orders generated R$12,952,867.35. Adding R$268,630.76 from shared orders reconciles to [Q8](08_concentration.md).
2. Require 50 reviews per seller. Of 411 eligible sellers covering 71,399 orders, 103 met the P75 sales cutoff of R$21,465.27. Sales include unreviewed orders.
3. Flag sellers whose 95% Wilson lower bound for the 1–2 star rate exceeds the pooled rate (12.63%). This accounts for different sample sizes. The 21 top-quartile sellers flagged initially had a combined low-rating rate of 19.03% versus 10.88% for the other 82.
4. Keep sales and membership fixed. Recalculate the benchmark for responses at or after delivery (9.21%). Require 50 qualifying responses to assign the second flag. One top-quartile seller had too few. Select `High` with both flags in [the seller results](../04_extraction/03_exports/09_seller_screen.csv).

Rank uses full sales from Q8. All 963 orders for rank 5 had measured delivery dates. The benchmark includes each seller, product mix varies and the screen has no multiple-testing correction. Use it for investigation only.

</details>

[All questions](../README.md#analysis-guide) · [SQL](../04_extraction/01_sql/09_attribution.sql) · [Python](../04_extraction/02_python/02_q05_q10.py) · [Review SQL](../04_extraction/01_sql/07_reviews.sql) · [Rank SQL](../04_extraction/01_sql/08_sellers.sql) · [Matrix CSV](../04_extraction/03_exports/09_matrix.csv) · [Seller results CSV](../04_extraction/03_exports/09_seller_screen.csv)
