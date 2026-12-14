# Q4 | How quickly do customers buy again?

**The first 30 days accounted for 462 of 905 observed returns within 90 days.** A first-month experiment could reach buyers early, but this timing alone cannot establish whether an incentive would generate additional sales.

![First return by interval](../05_visualization/02_charts/04_repeat.svg)

| Days since first purchase | First returns in interval | Cumulative buyers | Cumulative rate |
|---|---:|---:|---:|
| 1–30 | 462 | 462 | 0.67% |
| 31–60 | 261 | 723 | 1.04% |
| 61–90 | 182 | 905 | 1.30% |

Rates use the same 69,406 buyers throughout. The chart uses only the 905 returners. The other 68,501 buyers had no observed return within 90 days and may have returned later.

## Why use a fixed observation window?

A cohort groups buyers by the month of their first observed purchase. The day-90 rate divides buyers who purchased on a second date within 90 days by all buyers eligible for the full window. The same denominator at days 30, 60 and 90 makes the cumulative rates comparable. A fixed window avoids counting buyers with too little follow-up as non-returners. The 90-day limit is a planning horizon. Longer purchase cycles may be missed.

## Did repeat purchasing improve as the customer base expanded?

| First observed purchase | Buyers | Returned by day 90 | Rate |
|---|---:|---:|---:|
| Jan–Apr 2017 | 7,104 | 83 | 1.17% |
| Jan–Apr 2018 | 26,486 | 324 | 1.22% |

The count of returning buyers nearly quadrupled, but the rate moved by only 0.05 percentage points. Compare the same four calendar months because May 2018 contains only two eligible acquisition dates. Pool counts before dividing to avoid overweighting small cohorts.

## Proposed experiment

Randomize first-time buyers after their first order into a complementary-product reminder group and a holdout. Send the reminder on day 14 only to assigned buyers who have yet to return. Measure the day-30 repeat rate across all assigned buyers. Follow through day 90 to check whether the campaign simply brought purchases forward. Track contribution margin per assigned buyer and unsubscribes. This requires campaign assignment, cost and messaging data beyond the current extract.

## Method

- Match order items to customers by customer_id. Identify people by customer_unique_id and deduplicate purchase dates before ranking. Multiple orders on one day count as one purchase occasion.
- Use the first observed date in the available history. Include dates through May 2, 2018 so each buyer has 90 days of follow-up through July 31, 2018. Exclude partial August.
- Use delivered orders with matched headers. Earlier purchases outside the dataset and missing orders can affect who appears to be a first-time buyer.

[Portfolio](../README.md) · [Analysis code](../04_extraction/02_python/01_q01_q04.py) · [Chart code](../05_visualization/01_scripts/01_q01_q04.py)

[Window query](../04_extraction/01_sql/04_repeat.sql) · [Window extract](../04_extraction/03_exports/04_repeat.csv) · [Monthly cohort query](../04_extraction/01_sql/04_cohorts.sql) · [Monthly cohort extract](../04_extraction/03_exports/04_cohorts.csv)
