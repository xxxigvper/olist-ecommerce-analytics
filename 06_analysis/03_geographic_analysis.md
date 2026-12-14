# Q3 · Which states drove sales growth?

**São Paulo contributed 42.22% of national growth** from H1 2017 to H1 2018. Its active buyer base grew from 5,238 to 17,064 while spending per buyer fell 4.35%.

**Test complementary products in São Paulo.** Track incremental spend per eligible buyer and monitor conversion.

![Five largest state contributions to H1 growth](../05_visualization/02_charts/03_states.svg)

<details>
<summary>Regional comparison and three-factor decomposition</summary>

São Paulo’s sales share rose from 36.24% to 40.10%. São Paulo, Minas Gerais and Rio de Janeiro together accounted for 65.87% of national growth.

| State | Active buyers, 2017 → 2018 | Orders per buyer | AOV (R$) | Revenue gain |
|---|---:|---:|---:|---:|
| São Paulo | 5,238 → 17,064 | 1.0252 → 1.0230 | 132.08 → 126.60 | R$1,500,702 |
| Minas Gerais | 1,677 → 4,638 | 1.0256 → 1.0209 | 127.62 → 137.81 | R$433,034 |
| Rio de Janeiro | 1,839 → 4,805 | 1.0228 → 1.0246 | 147.06 → 138.97 | R$407,519 |

![Average product spend per buyer in the five largest contributors](../05_visualization/02_charts/03_spending.svg)

Minas Gerais and Rio each added about 2,960 active buyers. Spend per buyer rose 7.49% in Minas Gerais and fell 5.34% in Rio. Compare units per order and reweight both states to the same category mix before drawing merchandising conclusions.

**Sales = active buyers × orders per buyer × average order value.** Starting from H1 2017, replace each factor in that order. Contributions in thousands of BRL depend on substitution order and use unrounded values.

| State | Buyer count | Frequency | AOV | Net change |
|---|---:|---:|---:|---:|
| São Paulo | +1,601.3 | −5.0 | −95.6 | +1,500.7 |
| Minas Gerais | +387.6 | −2.8 | +48.3 | +433.0 |
| Rio de Janeiro | +446.1 | +1.2 | −39.8 | +407.5 |

Contribution divides a state’s change by the national increase of R$3,554,443.11, including declines. The 27 rows reconcile to national sales and order counts. Buyers are distinct `customer_unique_id` values per state and half-year. They can appear in multiple states. Frequency counts orders, whereas [Q4](04_customer_retention.md) counts distinct dates.

</details>

[All questions](../README.md#analysis-guide) · [SQL](../04_extraction/01_sql/03_state.sql) · [Python](../04_extraction/02_python/01_q01_q04.py) · [States CSV](../04_extraction/03_exports/03_state.csv) · [Chart code](../05_visualization/01_scripts/01_q01_q04.py)
