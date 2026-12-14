# Q4 · How quickly do buyers return?

**1.30% of eligible buyers purchased again within 90 days** (905 of 69,406). Of those who returned, 462 did so in the first 30 days.

**Test a day-14 reminder.** Compare day-30 repeat rates against a randomized holdout. Check day 90 for purchases that simply shifted earlier.

[**Tableau · Customers**](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/02Customers) · 90-day return rate by first purchase (bottom left). Select a cohort by purchase date.

<details>
<summary>Cohort SQL, eligibility and proposed experiment</summary>

| Days since first purchase | First returns in interval | Cumulative buyers | Cumulative rate |
|---|---:|---:|---:|
| 1–30 | 462 | 462 | 0.67% |
| 31–60 | 261 | 723 | 1.04% |
| 61–90 | 182 | 905 | 1.30% |

Each cumulative rate uses the same 69,406 eligible buyers. The first-return counts add up to 905. The other 68,501 may have returned later.

**Cohort comparison**

| First observed purchase | Buyers | Returned by day 90 | Rate |
|---|---:|---:|---:|
| Jan–Apr 2017 | 7,104 | 83 | 1.17% |
| Jan–Apr 2018 | 26,486 | 324 | 1.22% |

Return counts nearly quadrupled while rates rose only 0.05 percentage points. Pool counts before dividing. Compare January–April because only two May 2018 dates qualify.

**SQL window.** Deduplicate delivered purchases by `customer_unique_id` and date, then use `ROW_NUMBER()` to identify the second date. Group by first observed purchase month. Include first purchases through May 2, 2018 for 90 days of follow-up through July 31. Earlier purchases outside this history are unknown.

**Proposed experiment.** Randomize at first purchase. Message only assigned buyers who have yet to return on day 14. Analyze all buyers as assigned. Monitor contribution margin per buyer and unsubscribes. Campaign and cost data would be needed to estimate lift.

</details>

[All questions](../README.md#analysis-guide) · [SQL](../04_extraction/01_sql/04_repeat.sql) · [Python](../04_extraction/02_python/01_q01_q04.py) · [Cohort SQL](../04_extraction/01_sql/04_cohorts.sql) · [Cohorts CSV](../04_extraction/03_exports/04_cohorts.csv) · [Repeat buyers CSV](../04_extraction/03_exports/04_repeat.csv)
