# Q3 · Which states contributed most to growth?

[Portfolio](../README.md) · [MySQL query](../sql/03_state.sql) · [State data](../data/03_state.csv)

**São Paulo generated 42.21% of the national increase.** Minas Gerais and Rio de Janeiro each gained about 2,970 active buyers. Minas Gerais added more revenue because its buyers spent more per order while Rio buyers spent less.

![Five largest state contributions to H1 growth](../images/states.svg)

## Did revenue become more concentrated?

São Paulo's share rose from 36.24% to 40.09%. Together, São Paulo, Minas Gerais and Rio de Janeiro contributed **65.86%** of the R$3,555,836.64 national increase. The national total includes declines, including R$1,740.20 in Acre. With only 24 orders in Acre in H1 2017, its change warrants a check of individual large orders before a regional decision.

## Did more buyers shop, or did buyers spend more?

| State | Active buyers, 2017 → 2018 | Orders per buyer | AOV (R$) | Revenue gain |
|---|---:|---:|---:|---:|
| São Paulo | 5,233 → 17,061 | 1.0252 → 1.0230 | 132.09 → 126.59 | R$1,500,795 |
| Minas Gerais | 1,674 → 4,639 | 1.0257 → 1.0209 | 127.70 → 137.79 | R$433,305 |
| Rio de Janeiro | 1,837 → 4,805 | 1.0229 → 1.0246 | 147.12 → 138.97 | R$407,697 |

![Average product spend per buyer in the five largest contributors](../images/spending.svg)

Revenue equals active buyers × orders per buyer × AOV. Replacing those factors in that order, starting from H1 2017, gives the following contributions in thousands of BRL. Values use unrounded ratios and are rounded independently for display.

| State | Buyer count | Frequency | AOV | Net change |
|---|---:|---:|---:|---:|
| São Paulo | +1,601.8 | −5.1 | −95.9 | +1,500.8 |
| Minas Gerais | +388.4 | −2.8 | +47.8 | +433.3 |
| Rio de Janeiro | +446.6 | +1.2 | −40.1 | +407.7 |

In São Paulo, spend per buyer fell 4.37% despite the much larger buyer base. In Minas Gerais it rose 7.40%, while in Rio it fell 5.38%. Frequency changed little across all three states. The split depends on the order of substitution and describes the arithmetic of growth.

## Decisions to test

- In São Paulo, test complementary recommendations and track incremental spend per eligible buyer, with purchase conversion as a guardrail.
- Compare category mix and units per order in Minas Gerais and Rio. Reweight both states to a common category mix before attributing the difference to merchandising.

## Scope and checks

Each period covers January through June. Buyers are distinct customer_unique_id values within a state and period. A buyer can appear in multiple states. Higher active buyer counts do not establish how many customers were newly acquired. The 27 regional rows reconcile to national orders and revenue in each period. [Q4 measures repeat purchases](04_customer_retention.md) using distinct dates rather than order counts.
