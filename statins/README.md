# One mortality row differs by 4,441 deaths from the source cohort

The Jung row in [Figure 2 of the corrected statin review by Ghani Khan et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12359277/pdf/#page=7) reports **8,484** deaths. [Jung’s Results](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0245609) report **4,043** deaths in the entire matched cohort over six years. This is a discrepancy in publications. There is no evidence of additional patient deaths.

## Check the nonusers first

| Source | Users | Nonusers | Total deaths |
|---|---:|---:|---:|
| Review, Figure 2 | 1,854 / 30,820 | 6,630 / 58,265 | 8,484 |
| Jung, matched cohort | 1,797 / 58,265 | 2,246 / 58,265 | 4,043 |

The nonuser denominator is identical, yet the counts differ by **4,384**. The user denominators differ. The reported 1,854 deaths in the review’s smaller group exceed the 1,797 deaths among all users in the matched cohort.

The [July 2026 correction](https://doi.org/10.7759/cureus.c461) addresses two textual risk ratios for major adverse cardiovascular events. The mortality plot on page 7 is unchanged between the [earlier PDF](https://assets.cureus.com/uploads/review_article/pdf/388794/20250818-146141-gxtx1c.pdf#page=7) and the corrected PDF.

## A possible explanation you can check

Compare [Jung’s Figure 2](https://doi.org/10.1371/journal.pone.0245609.g002) with [Table 1 and the Results](https://doi.org/10.1371/journal.pone.0245609). The original separates major cardiovascular events and all-cause deaths. Two baseline group sizes and two products reproduce the review row exactly.

| Source category | Baseline group size | Major cardiovascular events | Multiply by six | Count labeled as deaths in review |
|---|---:|---:|---:|---:|
| Regular users | 30,820 | 309 | 1,854 | 1,854 |
| Nonusers | 58,265 | 1,105 | 6,630 | 6,630 |

Those cardiovascular events already cover six years. Jung treats use as time-varying. Pairing the events with baseline denominators is an arithmetic reconstruction only. Jung also presents a separate simulation in Table 2, where 1,854 appears in another context. A single matching number would be ambiguous. The two products and denominators give a specific possible explanation, but they cannot establish what the review team did. The original extraction sheet and analysis file could resolve this.

## How sensitive is the plot?

The [five transcribed rows](mortality.csv) reproduce the plot’s totals, weights, Q statistic and confidence interval under inverse-variance random-effects pooling of log risk ratios with a DerSimonian–Laird variance estimate. The following runs change one input choice at a time from the published plot.

| Scenario | Pooled crude risk ratio | 95% interval |
|---|---:|---:|
| As printed | 0.600 | 0.433–0.832 |
| Omit Jung | 0.632 | 0.349–1.147 |
| Substitute Jung’s matched death counts | 0.665 | 0.448–0.986 |
| Substitute all three source rows below | 0.731 | 0.595–0.897 |

Omitting the row preserves the direction and widens the interval across 1. The alternative source counts are in [sources.csv](sources.csv). For [Marume, Table S1](https://www.jstage.jst.go.jp/article/circj/83/2/83_CJ-18-0639/_supplement/_download/83_CJ-18-0639_1.pdf#page=2), the full groups have 6/81 and 65/333 deaths, compared with 10/81 and 61/333 in the review. For [Nochioka, Table 3](https://www.jstage.jst.go.jp/article/circj/79/3/79_CJ-14-0865/_html/-char/ja), the groups have 113/1,163 and 327/1,961. The review puts the entire cohort size of 3,124 in both denominators.

Both CSVs list the review’s first arm as A and second as B. The [script](check.py) starts from transcribed values. It does not read figure pixels or reproduce an adjusted analysis. Jung’s Table 1 group sizes and Figure 2 event counts are in the script next to the arithmetic they test.

The published analysis combines different study designs and treatment comparisons. These mechanical recalculations ignore censoring, matching and changes in exposure. They cannot establish a clinical treatment effect or justify changing anyone’s care. [Independent randomized evidence](https://pubmed.ncbi.nlm.nih.gov/21067804/) bears on treatment decisions.

[Return to the audit](../README.md)
