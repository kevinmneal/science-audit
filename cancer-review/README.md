# How 100 of 723 participants got 94% of the weight

A [2025 review by Wang et al.](https://onlinelibrary.wiley.com/doi/10.1111/jep.70175) studied psychological interventions for people with cancer. In its **secondary analysis of depression scores**, one retracted breast surgery study accounts for 13.8% of participants and 94.0% of the statistical weight. That percentage describes how strongly the study influences this particular pooled estimate.

## Check the row

Open the [first supplement (Word)](https://onlinelibrary.wiley.com/action/downloadSupplement?doi=10.1111%2Fjep.70175&file=jep70175-sup-0001-Suppmat.docx) and locate **Chen 2022** in **Figure S3**. The weight printed next to that row is for all eight studies in the plot. The pooled estimate appears in the [abstract](https://pubmed.ncbi.nlm.nih.gov/40581985/).

| Figure | Chen intervention | Chen control | Chen participants / total | Weight |
|---|---:|---:|---:|---:|
| S3 · Depression | 1.57 ± 0.30 | 3.37 ± 0.34 | 100 / 723 | **94.0%** |
| S2 · Anxiety | 2.35 ± 0.26 | 4.03 ± 1.24 | 100 / 690 | 77.9% |
| S5 · Fatigue | 2.27 ± 0.41 | 3.95 ± 0.32 | 100 / 400 | 18.0% |

The values match [Chen’s Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197632/#tab2), with 50 people per arm. The same anxiety and depression summaries also appear in [Cheng’s cesarean study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824185/#T1). Each plot includes Chen once. None includes Cheng. Fatigue falls outside the [40-pair comparison](../surgery/comparison.md).

[Chen’s retraction](https://pmc.ncbi.nlm.nih.gov/articles/PMC10551207/) on 27 September 2023 predates the review’s stated search cutoff of 15 May 2024 by 231 days. The review appeared online on 29 June 2025. Its [deposited references](https://api.crossref.org/works/10.1111/jep.70175) identify Chen by DOI.

**Scope.** The review covered 14 studies and 1,200 participants. Chen is absent from the primary happiness and well-being plots, S1a and S1b. The abstract rates the evidence low or very low. The abstract, references and supplements were available for this check. The subscription text was unavailable, so whether the authors discussed the retraction or included additional sensitivity analyses remains open.

## Why one row dominates

The plots use fixed-effect inverse-variance weighting of raw mean differences. A study with less reported variation gets more weight. Chen’s depression SDs are just 0.30 and 0.34. With 50 people per group the variance of the difference is 0.30²/50 + 0.34²/50 = 0.004112. Its reciprocal is 243.19. The other seven weights together total about 15.46. That gives 243.19 / (243.19 + 15.46) ≈ 94%.

There is an important complication. The questionnaires use different point scales. If we express just Chen’s measurements in tenths of a point, both means and both SDs multiply by ten. The underlying scores and within-study standardized effect stay the same. The raw weight falls from **94.02% to 13.59%**.

The depression plot combines BPOMS, SDS and BDI scores. For fatigue, [Tu, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219625/) gives 36.03 and 41.17 on a 15-item measure. [Luo, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9377935/pdf/#page=5) gives 4.02 and 6.36 on a measure with a maximum of 10. The [Cochrane Handbook, sections 6.5.1–2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06) explains the scale assumptions.

## What changes if we leave Chen out?

| Score | Published mean difference (95% CI) | Omit Chen using the same method |
|---|---:|---:|
| Depression | −2.08 (−2.20 to −1.96) | −6.52 (−7.02 to −6.02) |
| Anxiety | −2.98 (−3.29 to −2.67) | −7.57 (−8.23 to −6.91) |
| Fatigue | −2.14 (−2.20 to −2.08) | −2.24 (−2.31 to −2.17) |

All three estimates stay negative. Each original plot reports I² of 98%, indicating substantial disagreement across studies. The calculations measure sensitivity to one row. Interpreting the new values clinically would require checking the scales, assessment times and pooling model.

## Why the severity total must be zero

Figure S4 separately counts severe, moderate, mild and no depression. In each group these four counts exhaust the group. For example, 2 + 1 + 20 + 23 = 46 in one intervention arm and 6 + 8 + 14 + 17 = 45 in its control arm.

The four differences in proportions sum to 1 − 1 = 0 within each trial. The Mantel–Haenszel risk-difference weights n₁n₀/(n₁+n₀) repeat across the four categories of each trial. That forces the overall point estimate at the bottom of the plot to zero **even if everyone in one arm was well and everyone in the other was severely depressed**. The displayed *P* = 1.00 cannot tell us whether severity changed. The individual categories retain information. S3, the continuous depression score analysis, is separate.

## Check the transcriptions

[19 continuous rows](plots.csv) · [8 categorical rows](categories.csv) · [Code](check.py)

Codex transcribed the plotted numbers. “Other” indicates a row for which the plot gives a population or group label. The calculations use the numbers directly. They reproduce the individual intervals and weights, pooled results, arm totals, Q, Z and rounded I² for S2, S3 and S5. Subgroup subtotals are outside this check.

Download the first supplement from [Supporting Information](https://onlinelibrary.wiley.com/doi/10.1111/jep.70175) and run the following from the repository root.

~~~sh
python3 verify.py --supplement /path/to/first-supplement.docx
~~~

The command compares SHA-256 hashes for the six images in S1a, S1b and S2–S5. It reads the archive without executing Word. Compare the numbers in the images against the CSVs by eye.

[Methods](../METHODS.md) · [Surgical comparison](../surgery/README.md) · [Overview](../README.md)
