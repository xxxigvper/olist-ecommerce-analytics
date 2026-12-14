# Q10 · Do installment buyers spend more?

**Median product spend was R$110 with installments and R$55 with a single payment.** The difference persisted in all 27 qualifying categories, ranging from R$0.01 in telephony to R$140 in musical instruments.

**Test clearer financing terms at checkout.** Randomize within category and basket size. Track contribution after fees per eligible session, conversion and cancellations.

[**Tableau · Customers**](https://public.tableau.com/app/profile/tri.nguyen1201/viz/Olist-BrazilianE-CommerceAnalytics/02Customers) · Average basket by payment plan (bottom right). The table below shows the median and upper percentiles.

Buyers may choose installments because they already have an expensive basket. These orders alone cannot establish the effect of offering credit.

<details>
<summary>Percentiles, category controls and payment exclusions</summary>

| Payments | Orders | P50 | P75 | P90 | P95 |
|---|---:|---:|---:|---:|---:|
| 1 | 23,113 | 55.00 | 97.65 | 154.89 | 219.00 |
| 2–3 | 21,719 | 89.99 | 139.99 | 203.00 | 279.99 |
| 4–6 | 15,465 | 106.90 | 189.00 | 299.99 | 420.00 |
| 7–12 | 11,373 | 179.00 | 336.49 | 649.90 | 949.90 |
| 13+ | 171 | 217.35 | 402.95 | 850.00 | 1,200.00 |

**Basket size.** All values exclude freight and use BRL. The mean was R$170.77 with installments and R$82.24 with one payment. Large purchases pull the averages upward. At 7–12 installments, P95 reached R$949.90. The 13+ group has only 171 orders.

**Category comparison.** Keep orders with one known category and categories with at least 100 orders per group. The median of the 27 within-category gaps was R$49.60, weighting each category equally.

**Avoiding double counting.** Sum items and aggregate payment records separately before joining by order. Include 71,841 orders with one credit-card record and a positive payment count. Exclude 22,173 without a card, 2,461 with multiple records including a card, two invalid schedules and one missing payment. These groups reconcile to 96,478 delivered orders. Testing profitability requires checkout exposure and fee data.

</details>

[All questions](../README.md#analysis-guide) · [SQL](../04_extraction/01_sql/10_installments.sql) · [Python](../04_extraction/02_python/02_q05_q10.py) · [Category check CSV](../04_extraction/03_exports/10_category_check.csv) · [Comparison CSV](../04_extraction/03_exports/10_comparison.csv) · [Installments CSV](../04_extraction/03_exports/10_installments.csv)
