# Q3 · Which states contributed most to growth?

[Portfolio](../README.md) · [Analysis code](../04_extraction/02_python/01_q01_q04.py) · [Chart code](../05_visualization/01_scripts/01_q01_q04.py) · [MySQL query](../04_extraction/01_sql/03_state.sql) · [State data](../04_extraction/03_exports/03_state.csv)

**São Paulo generated 42.22% of the national increase.** Minas Gerais and Rio de Janeiro each gained about 2,960 active buyers. Minas Gerais added more revenue because its buyers spent more per order while Rio buyers spent less.

![Five largest state contributions to H1 growth](../05_visualization/02_charts/03_states.svg)

## Did revenue become more concentrated?

São Paulo's share rose from 36.24% to 40.10%. Together, São Paulo, Minas Gerais and Rio de Janeiro contributed **65.87%** of the R$3,554,443.11 national increase. The national total includes declines, including R$1,740.20 in Acre. With only 24 orders in Acre in H1 2017, its change warrants a check of individual large orders before a regional decision.

## Did more buyers shop, or did buyers spend more?

| State | Active buyers, 2017 → 2018 | Orders per buyer | AOV (R$) | Revenue gain |
|---|---:|---:|---:|---:|
| São Paulo | 5,238 → 17,064 | 1.0252 → 1.0230 | 132.08 → 126.60 | R$1,500,702 |
| Minas Gerais | 1,677 → 4,638 | 1.0256 → 1.0209 | 127.62 → 137.81 | R$433,034 |
| Rio de Janeiro | 1,839 → 4,805 | 1.0228 → 1.0246 | 147.06 → 138.97 | R$407,519 |

![Average product spend per buyer in the five largest contributors](../05_visualization/02_charts/03_spending.svg)

Revenue equals active buyers × orders per buyer × AOV. Replacing those factors in that order, starting from H1 2017, gives the following contributions in thousands of BRL. Values use unrounded ratios and are rounded independently for display.

| State | Buyer count | Frequency | AOV | Net change |
|---|---:|---:|---:|---:|
| São Paulo | +1,601.3 | −5.0 | −95.6 | +1,500.7 |
| Minas Gerais | +387.6 | −2.8 | +48.3 | +433.0 |
| Rio de Janeiro | +446.1 | +1.2 | −39.8 | +407.5 |

In São Paulo, spend per buyer fell 4.35% despite the much larger buyer base. In Minas Gerais it rose 7.49%, while in Rio it fell 5.34%. Frequency changed little across all three states. The split depends on the order of substitution and describes the arithmetic of growth.

## Decisions to test

- In São Paulo, test complementary recommendations and track incremental spend per eligible buyer, with purchase conversion as a guardrail.
- Compare category mix and units per order in Minas Gerais and Rio. Reweight both states to a common category mix before attributing the difference to merchandising.

## How to read state contributions

Growth contribution divides each state's change in revenue by the national change. A decline gives a negative contribution, so the positive shares can sum to more than 100%. The decomposition separates a larger buyer base from more frequent purchases and larger baskets. Frequency here counts orders per active buyer within a state and half-year. It can include multiple orders on one date.

## Scope and checks

Each period covers delivered orders purchased from January through June. Buyers are distinct customer_unique_id values within a state and period. A buyer can appear in multiple states. Higher active buyer counts do not establish how many customers were newly acquired. The 27 regional rows reconcile to national orders and revenue in each period. [Q4 measures repeat purchases](04_customer_retention.md) using distinct dates rather than order counts.
