# Q7 · How does review timing change the delivery story?

**The gap in 1–2 star ratings between late and on-time orders narrowed from 53.14 to 10.15 percentage points** when I restricted reviews to those submitted at or after receipt.

**Separate feedback during delivery from feedback after receipt.** Buyers submitted 70.11% of late-order reviews before delivery, compared with 0.20% for on-time orders.

[**Tableau · Operations**](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/03Operations) · Compare all responses with responses at or after delivery (bottom row).

The two samples include different buyers. The smaller gap cannot tell us whether a given buyer felt better after delivery.

<details>
<summary>Response windows, confidence intervals and proposed test</summary>

| Response window | Reviews | On-time 1–2 stars | Late 1–2 stars | Difference | 95% interval for difference |
|---|---:|---:|---:|---:|---:|
| All | 95,824 | 9.27% | 62.40% | +53.14 pp | +51.92 to +54.33 pp |
| At or after receipt | 91,170 | 9.25% | 19.40% | +10.15 pp | +8.43 to +12.00 pp |

**Response timing.** Among orders at least eight days late, 2,205 of 2,781 responses were low. Only 76 responses came at or after delivery, with 23 low scores (30.26%, 95% interval 21.09–41.33%). The smaller sample explains the wide interval.

**Statistical checks.** Spearman rank correlation between signed delay and score was −0.176 overall and −0.064 at or after receipt. It measures a trend across all delays. The rate comparison focuses on crossing the promised date. Wilson intervals quantify uncertainty in each proportion. Newcombe intervals combine Wilson limits for the difference. Shared sellers and repeat buyers can make the intervals too narrow.

**SQL.** Keep the latest review per order by creation date, answer timestamp and review ID. Of 96,478 delivered orders, 95,832 had reviews and 95,824 also had delivery timing. Answer time approximates submission time. Calculate differences before rounding.

**Proposed test.** Randomize proactive tracking messages for orders at risk of delay. Keep survey timing fixed and track low ratings, response rates and support contacts per assigned order.

</details>

[All questions](../README.md#analysis-guide) · [SQL](../04_extraction/01_sql/07_reviews.sql) · [Python](../04_extraction/02_python/02_q05_q10.py) · [Rating gap CSV](../04_extraction/03_exports/07_gap.csv) · [Reviews CSV](../04_extraction/03_exports/07_reviews.csv)
