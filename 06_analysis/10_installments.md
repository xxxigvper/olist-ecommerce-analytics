# Q10 · How does installment usage relate to order value?

**The median basket was R$110 for installment orders and R$55 for one payment.** Average values were R$170.77 and R$82.24, respectively. Large baskets pull both averages upward, so the median better describes a typical order.

![Product value quartiles for five credit-card installment bands](../05_visualization/02_charts/10_installments.png)

| Payments | Orders | P50 | P75 | P90 | P95 |
|---|---:|---:|---:|---:|---:|
| 1 | 23,113 | 55.00 | 97.65 | 154.89 | 219.00 |
| 2–3 | 21,719 | 89.99 | 139.99 | 203.00 | 279.99 |
| 4–6 | 15,465 | 106.90 | 189.00 | 299.99 | 420.00 |
| 7–12 | 11,373 | 179.00 | 336.49 | 649.90 | 949.90 |
| 13+ | 171 | 217.35 | 402.95 | 850.00 | 1,200.00 |

All amounts are product sales in BRL before freight. The 13+ band is small. At 7–12 payments the 95th percentile already reaches R$949.90, more than five times the median.

## Does category mix explain the difference?

Restrict to orders with one known category and at least 100 orders per payment group within that category. Across the 27 qualifying categories, all had higher medians for installments, but the size of the gap ranged from R$0.01 in telephony to R$140 in musical instruments. The median of the 27 gaps was R$49.60, giving each category equal weight.

The direction holds within these categories. Shoppers may still choose installments because they already selected expensive products. The data cannot tell us how much a payment offer would increase sales.

## Decision to test

Test a clearer installment cost breakdown in categories such as musical instruments, with telephony as a separate comparison segment. Randomize eligible checkout sessions within category and pre-offer basket band. Measure contribution after financing fees per eligible session, conversion and cancellations. These require checkout exposure and fee data beyond the delivered-order sample.

## Why compare medians within categories?

The median (P50) describes the middle basket, while the mean includes the full impact of a few large purchases. The P25–P75 range shows how much typical baskets overlap. Comparing one payment with installments within each category reduces differences in product mix. Requiring 100 orders per group limits small-sample variation but leaves some categories outside the comparison.

## Scope and checks

Aggregate item value and payment records separately before joining by order. The primary comparison includes 71,841 orders with one credit-card payment record and a positive installment count. One record can cover multiple installments. The remaining 24,637 orders consist of 22,173 without a credit card, 2,461 with multiple payment records including a card, two invalid schedules and one missing payment. Together these groups cover all 96,478 delivered orders exactly once.

[SQL](../04_extraction/01_sql/10_installments.sql) · [Payment bands and exclusions](../04_extraction/03_exports/10_installments.csv) · [Two-group comparison](../04_extraction/03_exports/10_comparison.csv) · [Category check](../04_extraction/03_exports/10_category_check.csv) · [Portfolio](../README.md) · [Analysis code](../04_extraction/02_python/02_q05_q10.py) · [Chart code](../05_visualization/01_scripts/02_q05_q10.py)
