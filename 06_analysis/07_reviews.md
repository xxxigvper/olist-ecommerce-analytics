# Q7 · How do delivery delays relate to customer ratings?

**When buyers responded matters.** Among late orders, 70.11% of reviews were answered before delivery, compared with 0.20% for on-time orders. A single summary mixes frustration during the wait with feedback after receipt.

![Low ratings by delay and response time with Wilson intervals](../05_visualization/02_charts/07_reviews.png)

| Response window | Reviews | On-time 1–2 stars | Late 1–2 stars | Difference | 95% interval for difference |
|---|---:|---:|---:|---:|---:|
| All | 95,824 | 9.27% | 62.40% | +53.14 pp | +51.92 to +54.33 pp |
| At or after receipt | 91,170 | 9.25% | 19.40% | +10.15 pp | +8.43 to +12.00 pp |

For orders eight or more days late, 2,205 of 2,781 ratings were low. Only 76 responses in that group came at or after receipt. Of those, 23 were low (30.26%, 95% interval 21.09–41.33%). This thin sample makes the last point less precise.

## What the two measures tell us

Spearman rank correlation between signed days past promise and score was −0.176 across all responses and −0.064 after receipt. A weak overall monotonic relationship can coexist with a sharp jump at a missed promise. Most orders arrived on time, and ranking them by how early they arrived answers a different question.

Both 95% intervals for the late versus on-time gap exclude zero under an independent-order approximation. The comparison is observational. Response timing selects different buyers, so the smaller gap cannot measure how much dissatisfaction disappears after delivery. Repeated buyers or shared sellers can also make these intervals too narrow.

## Operational test

Randomize proactive tracking updates among orders approaching a missed promise. Track low ratings, review response rate and support contacts per assigned order. Keep the survey schedule consistent across groups to avoid conflating service changes with feedback timing.

## Why compare ranks and proportions?

Spearman correlation ranks both variables and measures whether larger delays tend to accompany higher or lower scores. It suits an ordered star scale whose steps may feel unequal to buyers. The low-score rate answers a different operational question about the chance of a poor review. A Wilson interval expresses sampling uncertainty around that rate and stays within 0–100%. The response-window sensitivity check shows how the conclusion changes when the eligible reviews change.

## Measurement

Start with 96,478 delivered orders. Select the latest review by creation date, then answer timestamp and review ID. This yields 95,832 reviewed orders, of which 95,824 have delivery timing. The response timestamp is a proxy for when the score was submitted. Low means one or two stars. Delay bands use calendar dates. The chart uses Wilson intervals for each proportion. The table uses Newcombe intervals from the two Wilson limits, with gaps calculated before rounding.

[SQL](../04_extraction/01_sql/07_reviews.sql) · [Delay bands](../04_extraction/03_exports/07_reviews.csv) · [Gaps and correlations](../04_extraction/03_exports/07_gap.csv) · [Portfolio](../README.md) · [Analysis code](../04_extraction/02_python/02_q05_q10.py) · [Chart code](../05_visualization/01_scripts/02_q05_q10.py)
