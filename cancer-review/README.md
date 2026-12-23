# How a retracted trial received 94% of the weight for depression scores

A [2025 review by Wang et al.](https://onlinelibrary.wiley.com/doi/10.1111/jep.70175) evaluated positive psychological interventions based on the PERMA model in people with cancer. The review included 14 studies and 1,200 participants. Thirteen studies contributed to at least one quantitative analysis.

Open [the publisher’s first supplement (Word)](https://onlinelibrary.wiley.com/action/downloadSupplement?doi=10.1111%2Fjep.70175&file=jep70175-sup-0001-Suppmat.docx). In **Figure S3**, locate the row labeled **Chen 2022**. The printed 94.0% is the weight across the full continuous depression analysis. The reported pooled mean difference and interval also appear in the [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/40581985/).

| Figure | Intervention, 50 people | Control, 50 people | Chen participants / total | Chen weight |
|---|---:|---:|---:|---:|
| S3 · Depression | 1.57 ± 0.30 | 3.37 ± 0.34 | 100 / 723 | **94.0%** |
| S2 · Anxiety | 2.35 ± 0.26 | 4.03 ± 1.24 | 100 / 690 | **77.9%** |
| S5 · Fatigue | 2.27 ± 0.41 | 3.95 ± 0.32 | 100 / 400 | 18.0% |

All three rows match [Chen’s breast cancer study, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197632/#tab2). The anxiety and depression entries also appear in [Cheng’s cesarean paper, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824185/#T1). Each of these plots includes one Chen row. None includes Cheng’s cesarean study. Fatigue is outside the 40-pair comparison.

[The retraction](https://doi.org/10.1155/2023/9836745) was published 27 September 2023, **231 days before** the review’s stated search cutoff of 15 May 2024. The review appeared online on 29 June 2025. The [deposited reference list](https://api.crossref.org/works/10.1111/jep.70175) identifies the study DOI. These dates establish sequence only.

**Limits on interpretation.** Chen is absent from the supplement’s primary happiness and well-being analysis. The abstract rates the evidence low or very low and cautions against firm recommendations. The public abstract, references and supplements were available for this check. We could not inspect the subscription article body to determine whether it discusses the retraction or reports additional sensitivity analyses.

## Why the weight is so high

The three plots use fixed-effect inverse-variance weighting of raw mean differences. Each study gets a weight proportional to 1 / (s₁²/n₁ + s₀²/n₀). Chen’s depression variance is 0.30²/50 + 0.34²/50 = 0.004112. Its unnormalized weight is about 243.19. The other seven rows together have about 15.46.

| Outcome | Published mean difference (95% CI) | Omit only Chen using the same method |
|---|---:|---:|
| Depression | −2.08 (−2.20 to −1.96) | −6.52 (−7.02 to −6.02) |
| Anxiety | −2.98 (−3.29 to −2.67) | −7.57 (−8.23 to −6.91) |
| Fatigue | −2.14 (−2.20 to −2.08) | −2.24 (−2.31 to −2.17) |

All three directions survive. Each plot reports I² of 98%. The figures pool raw points across different questionnaires. Depression includes BPOMS, SDS and BDI. For fatigue, [Tu Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219625/) reports 36.03 and 41.17 from a 15-item measure. [Luo Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9377935/pdf/#page=5) reports 4.02 and 6.36 on a measure with a maximum of 10.

As a diagnostic, express Chen’s means and SDs in tenths of a point, multiplying both by 10. This preserves the underlying patient scores and the within-study standardized effect. Chen’s raw depression weight drops from **94.02% to 13.59%**. This shows the sensitivity to units. A defensible estimate would require verified scale definitions, comparable assessments and a justified choice of model. The table above tests dependence on one row. It does not provide corrected clinical effects. See [Cochrane Handbook, sections 6.5.1–2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06).

## A separate question about depression severity

[Figure S4](https://onlinelibrary.wiley.com/action/downloadSupplement?doi=10.1111%2Fjep.70175&file=jep70175-sup-0001-Suppmat.docx) displays severe, moderate, mild and no depression. In every study arm the [four counts](categories.csv) exhaust the group. For example, one intervention arm has 2 + 1 + 20 + 23 = 46. Its control arm has 6 + 8 + 14 + 17 = 45.

The four differences in proportions therefore sum to 1 − 1 = 0 within each trial. The Mantel–Haenszel risk-difference weights n₁n₀/(n₁+n₀) repeat across the four categories of each study. Consequently the overall point estimate at the bottom must be zero **even if all treated patients were well and every control severely depressed**. The displayed P = 1.00 cannot test whether severity changed. The individual categories still carry information, and the continuous depression result above comes from S3.

## Check the extraction

[All 19 continuous inputs](plots.csv) · [Eight categorical rows](categories.csv) · [Recalculation](check.py)

Codex transcribed the figures into CSV files with short study labels. The “Other” measure labels in the continuous file preserve a separate row where the figure names a study population or another group. The calculations use the actual numbers and do not depend on the short labels. The code reproduces each study’s interval and weight along with the overall pooled estimate, arm totals, Q, Z and rounded I² for each of S2, S3 and S5. Subgroup subtotals are outside this check. It also checks the three Chen rows directly against the surgical extract.

To confirm the source images, download the first supplement from the [article’s Supporting Information](https://onlinelibrary.wiley.com/doi/10.1111/jep.70175) and run the following from the repository root, substituting your file path.

~~~sh
python3 verify.py --supplement /path/to/first-supplement.docx
~~~

The check compares the four images inside the Word archive by SHA-256. It does not execute Word or extract text from the pictures. Readers should compare the CSVs to the plots visually.

[Return to the audit](../README.md) · [Surgical comparison](../surgery/README.md)
