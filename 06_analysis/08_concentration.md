# Q8 · How dependent is revenue on leading sellers?

**The top 533 of 2,970 sellers generated 80.02% of product sales.** The business exceeds the conventional 80/20 benchmark. Its exposure is spread across hundreds of sellers, with the largest accounting for 1.72%.

![Cumulative seller revenue with the exact 80 percent crossing](../05_visualization/02_charts/08_concentration.png)

| Highest-ranked sellers | Share of sellers | Share of sales |
|---:|---:|---:|
| 10 | 0.34% | 13.27% |
| 149 | 5.02% | 53.06% |
| 297 | 10.00% | 67.11% |
| 532 | 17.91% | 79.98% |
| 533 | 17.95% | 80.02% |
| 594 | 20.00% | 82.29% |
| 1,485 | 50.00% | 96.69% |

## Where to focus account management

The first 149 sellers represent R$7.02 million in sales, enough to justify closer monitoring of availability. Adding sellers ranked 150–533 covers about another 27 percentage points. Use automated stock and service alerts for that larger group. [Q9](09_sellers.md) identifies sellers that warrant a service review.

Historical revenue share measures exposure. Customers may switch to substitutes when an item goes out of stock. Before estimating lost sales, measure overlap in available products and compare substitution during stockouts. This dataset lacks inventory histories.

## Why test the 80/20 benchmark?

The Pareto curve asks two questions. Read upward from 20% of sellers to find their revenue share. Read across from 80% of revenue to find how many sellers account for it. The diagonal represents equal revenue per seller. A curve farther above it signals greater concentration. The 80% target is a planning convention, and the observed seller count comes from the data.

## Calculation

Each delivered item contributes its price once to its seller, even on a multi-seller order. The 2,970 active sellers are a subset of 3,095 in the dimension. Rank by revenue descending with seller ID as a tie-breaker. Divide cumulative sales by R$13,221,498.11 and take the first rank reaching 80% before rounding. The extract keeps each percentage step rounded up to whole sellers, the top one and ten, and both sides of the crossing.

[SQL](../04_extraction/01_sql/08_sellers.sql) · [Cumulative curve](../04_extraction/03_exports/08_concentration.csv) · [Portfolio](../README.md) · [Analysis code](../04_extraction/02_python/02_q05_q10.py) · [Chart code](../05_visualization/01_scripts/02_q05_q10.py)
