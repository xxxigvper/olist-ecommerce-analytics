# Q5 · Which customer segments generate the most value?

**One group generated R$6.29 million, or 47.57% of sales.** These 17,847 buyers spent at least R$154.74 on a single observed purchase date and had no purchase in the final 90 days. They represent 19.12% of buyers. They are a useful audience for a reactivation test, although past spending alone gives no estimate of likely returns.

![Sales shares across eight customer segments](../images/05_rfm.png)

## Why separate spend from frequency?

The top spending quartile generated 62.53% of revenue. High spenders who bought on multiple dates accounted for only 3.59% of total revenue. Treating everyone in the top quartile as loyal would put most of the budget behind buyers with no evidence of repeat behavior.

| Audience | Buyers | Sales share | Proposed action |
|---|---:|---:|---|
| Older, high spend, one date | 17,847 | 47.57% | Test a category-specific reminder against a holdout |
| Recent, high spend, one date | 4,215 | 11.37% | Test a complementary item during the first 30 days for new cohorts |
| Recent, high spend, repeat | 354 | 1.02% | Interview a sample about reasons for returning |

Measure incremental 90-day contribution per assigned buyer after discount and contact cost. Stratify by category and first purchase month to account for replenishment cycles and unequal time to return. The dataset lacks campaign assignment and margin data.

## How the eight segments work

The RFM split is mutually exclusive and collectively exhaustive (MECE). Every one of the 93,358 unique buyers belongs to exactly one of eight combinations. Their sales sum to R$13,221,498.11.

- **Recency** uses August 30, 2018, one day after the last observed delivered purchase date. Recent means 1–90 days since last purchase. Older means 91 days or more.
- **Frequency** counts distinct purchase dates, consistent with [Q4](04_customer_retention.md). A binary split avoids assigning different frequency scores to buyers tied at one date.
- **Monetary value** sums item prices per buyer. High starts at the unrounded 75th percentile of R$154.7375. Standard covers the rest.

This retrospective snapshot uses eventual delivery status. Partial August and limited history can make recent and one-date groups appear smaller or larger than in a complete customer history.

[SQL](../sql/05_rfm.sql) · [All eight segments](../data/05_rfm.csv) · [Python](../operations.py) · [Portfolio](../README.md)
