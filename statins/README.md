# Two death counts for the same denominator

Look at the Jung row of [Ghani Khan et al., Figure 2, page 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC12359277.1/PMC12359277.1.pdf#page=7). The statin review reports **6,630 deaths among 58,265 nonusers**. The [cited cohort study, Results, page 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC7810517.1/PMC7810517.1.pdf#page=5) reports **2,246** among 58,265 nonusers over six years. That leaves 4,384 deaths to reconcile in one column of a published plot.

| Publication | Statin users | Nonusers | Total reported deaths |
|---|---:|---:|---:|
| [Review, Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12359277/) | 1,854 / 30,820 | 6,630 / 58,265 | 8,484 |
| [Jung, full matched cohort](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0245609) | 1,797 / 58,265 | 2,246 / 58,265 | 4,043 |

On the user side **the denominators differ**. Even so, the review’s smaller group has more reported deaths than the entire user arm of the matched cohort. The 4,441 difference in row totals is a discrepancy between publications. It says nothing about additional patient deaths.

The [July 2026 correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC13354013/) fixed the risk ratio for major adverse cardiovascular events in two passages. The mortality plot is the same in the [earlier PDF](https://assets.cureus.com/uploads/review_article/pdf/388794/20250818-146141-gxtx1c.pdf#page=7) and the corrected version.

## One way to reproduce all four cells

[Jung’s Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7810517.1/PMC7810517.1.pdf#page=6) lists baseline group sizes. [Jung’s Figure 2](https://doi.org/10.1371/journal.pone.0245609.g002) separates major cardiovascular events from all-cause deaths.

| Group in Jung | Baseline size | Major cardiovascular events | Events × 6 | Review deaths |
|---|---:|---:|---:|---:|
| Regular users | 30,820 | 309 | 1,854 | 1,854 |
| Nonusers | 58,265 | 1,105 | 6,630 | 6,630 |

The event counts already cover six years. Multiplying both by six **leaves the crude risk ratio at 0.529** because the factors cancel. It makes the approximate 95% interval look narrower, from 0.466–0.599 to 0.503–0.556.

This is a possible arithmetic explanation. Jung treats exposure as time-varying, so pairing events with baseline group sizes is only a reconstruction. The number 1,854 also occurs in a separate simulation in Jung’s Table 2. The review’s extraction sheet and analysis file could establish which numbers were actually used and why.

## What changes in the pooled result?

The [five transcribed rows](mortality.csv) reproduce the plot’s totals, weights, Q statistic and interval under inverse-variance pooling of log risk ratios with a DerSimonian–Laird estimate of between-study variance. Each calculation below starts with the published plot.

| Scenario | Pooled crude risk ratio | 95% interval |
|---|---:|---:|
| As printed | 0.600 | 0.433–0.832 |
| Omit Jung | 0.632 | 0.349–1.147 |
| Substitute Jung’s matched death counts | 0.665 | 0.448–0.986 |
| Substitute all three source rows | 0.731 | 0.595–0.897 |

Omitting Jung preserves the direction and widens the interval across 1. The last line also uses two [other source comparisons](sources.csv).

- [Marume, Table S1](https://www.jstage.jst.go.jp/article/circj/83/2/83_CJ-18-0639/_supplement/_download/83_CJ-18-0639_1.pdf#page=2) gives 6/81 and 65/333 deaths for the full groups at admission. The review gives 10/81 and 61/333.
- [Nochioka, Table 3](https://www.jstage.jst.go.jp/article/circj/79/3/79_CJ-14-0865/_html/-char/ja) gives 113/1,163 and 327/1,961. The review uses the entire cohort size of 3,124 for both denominators.

The [calculation](check.py) uses the first and second arms in the plot as A and B. It cannot reproduce adjusted analyses or account for censoring, matching, exposure changes or the different treatment comparisons. These sensitivity checks cannot establish a treatment effect or guide changes to care.

[Methods](../METHODS.md) · [Overview](../README.md)
