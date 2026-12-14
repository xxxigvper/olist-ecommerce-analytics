# Q5 · Which buyers should Olist try to win back?

**19.12% of buyers generated 47.57% of sales** (R$6.29M). These 17,847 high spenders bought on a single date and had been inactive for over 90 days.

**Test a category-specific reminder** against a randomized holdout. Measure incremental 90-day margin per assigned buyer after discounts and contact costs.

[**Tableau · Customers**](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/02Customers) · Sales by RFM segment (top right). The segment definitions stay fixed as you filter orders.

**RFM** groups buyers by recency (days since purchase), frequency (distinct purchase dates) and monetary value (total product spend).

<details>
<summary>RFM thresholds and actions for all eight segments</summary>

| Dimension | Rule | Why it matters |
|---|---|---|
| Recency | As of August 30, 2018, recent = 1–90 days, older = 91+ days. | [Q4](04_customer_retention.md) follows buyers forward. Here the same horizon looks backward. Test 60 and 120 days before using inactivity to define churn. |
| Frequency | One date or multiple dates | 97.84% bought on one date. Splitting into quintiles would separate ties. 786 buyers placed several orders on their only purchase date. |
| Monetary value | High ≥ P75 (R$154.7375), standard below it | Keep ties together when selecting the top spending quartile. |

**Eight mutually exclusive and collectively exhaustive (MECE) segments.** Each of 93,358 buyers appears once. Sales sum to R$13,221,498.11.

| Recency | Purchase dates | Spend | Interpretation and next step |
|---|---|---|---|
| Recent | Multiple | High | Active high spenders. Study what brings them back. |
| Recent | Multiple | Standard | Active repeat buyers. Test complementary products. |
| Recent | One | High | High spending on one purchase date. Test a reminder to return. |
| Recent | One | Standard | Early relationship. Test low-cost onboarding. |
| Older | Multiple | High | Previously active high spenders. Check replenishment timing. |
| Older | Multiple | Standard | Past repeat buyers. Test a low-cost reactivation message. |
| Older | One | High | Large historical purchase. Test whether the category supports repeat demand. |
| Older | One | Standard | Little observed activity. Limit paid outreach until lift is demonstrated. |

High spenders generated 62.53% of sales, but high spenders with multiple purchase dates accounted for only 3.59%. Past spending alone tells us little about loyalty.

For the test, stratify by category and first purchase month. Limited history and partial August affect membership. The dataset lacks margin and campaign assignments.

</details>

[All questions](../README.md#analysis-guide) · [SQL](../04_extraction/01_sql/05_rfm.sql) · [Python](../04_extraction/02_python/02_q05_q10.py) · [RFM CSV](../04_extraction/03_exports/05_rfm.csv)
