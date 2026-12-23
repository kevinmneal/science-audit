# The same 40 pairs in two surgical studies

The [cesarean study](https://www.wjgnet.com/2307-8960/full/v12/i1/51.htm) describes a retrospective comparison of women receiving rapid massive transfusions during delivery. The [breast surgery report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197632/) describes random assignment to different nursing interventions. Both report 50 women in each group.

**The two cohorts as described cannot be the same.** The breast surgery groups have mean ages of 54.73 and 55.02. The oldest women reported in the cesarean groups are 45 and 42.

## Start with one control row

In the first paper, look under “Childbirth in progress.” In the second, look under “Operation in progress.” Each cell gives a mean ± standard deviation (SD).

| Measure | [Cesarean, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824185/#T2) | [Breast surgery, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197632/#tab4) |
|---|---:|---:|
| Heart rate, beats/min | 86.34 ± 6.53 | 86.34 ± 6.53 |
| Mean arterial pressure, kPa | 15.03 ± 3.26 | 15.03 ± 3.26 |
| Norepinephrine, ng/L | 417.42 ± 37.79 | 417.42 ± 37.79 |
| Epinephrine, ng/L | 186.75 ± 20.27 | 186.75 ± 20.27 |

Look just above each table. Both Results sections describe heart rate and blood pressure together and say both ended above baseline. This fits heart rate (78.75 → 86.34 → 82.23) but contradicts pressure (15.83 → 15.03 → 13.25). Describing both variables in one sentence could explain that error. It leaves the matching values unexplained.

## How far does the match go?

| Cheng, cesarean | Chen, breast surgery | Pairs that match |
|---|---|---:|
| [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824185/#T1) · Anxiety and depression | [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197632/#tab2) · First two domains | 8 of 8 |
| [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824185/#T2) · Four physiological measures | [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197632/#tab4) · Both groups, three times | 24 of 24 |
| [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824185/#T3) · Pain | [Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197632/#tab5) · 2, 6, 12 and 24 hours | 8 of 8 |

[All 40 pairs](comparison.md) are numerically identical at the displayed precision. The pairs occupy corresponding positions by outcome, group and time relative to each study’s procedure or care period. That mapping does not assume identical protocols. The 40 pairs are distinct, but measurements on the same groups can be correlated. The [eight test statistics and eight P values](tests.csv) also agree numerically and depend on the underlying summaries.

## Chronology and possible links

| Date | Record |
|---|---|
| 7 Jun 2022 | [Chen et al.](https://doi.org/10.1155/2022/1853754) publish the breast surgery study covering March 2019 to June 2021. |
| 21 Apr 2023 | [Li et al.](https://doi.org/10.1097/MD.0000000000033504) publish the cervical cancer study discussed below. |
| 27 Sep 2023 | [The publisher retracts Chen](https://pmc.ncbi.nlm.nih.gov/articles/PMC10551207/), citing problems with the publication process and reporting of human research. The notice leaves author awareness and involvement unresolved. |
| 11 Oct 2023 | [Cheng’s journal records receipt](https://www.wjgnet.com/2307-8960/full/v12/i1/51.htm) of the cesarean manuscript, 14 days after the retraction. |
| 6 Jan 2024 | [Cheng et al.](https://doi.org/10.12998/wjcc.v12.i1.51) publish the cesarean study covering June 2019 to June 2021. |

The periods overlap. The affiliations include Wuhan Third Hospital and Wuhan No. 3 Hospital. Cheng’s ethics statement names Sichuan Provincial People’s Hospital. These details leave open the possibility of shared materials and do not establish common recruitment. Receipt dates cannot establish when tables were prepared or who knew of a retraction.

Cheng’s bibliography contains no apparent citation to Chen. The public [peer review](https://f6publishing.blob.core.windows.net/2288648b-5064-4bd1-b971-638fcf79b7d8/WJCC-12-51-peer-reviews.pdf) and [response](https://f6publishing.blob.core.windows.net/2288648b-5064-4bd1-b971-638fcf79b7d8/WJCC-12-51-answering-reviewers.pdf) do not discuss this overlap.

## Within the cesarean paper

**Complications.** The [methods](https://www.wjgnet.com/2307-8960/full/v12/i1/51.htm) assign predictive nursing to the observation group. The abstract and Results give 18% complications in that group and 4% in controls. [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824185/#T4) reverses the direction, with 2/50 (4%) in the observation group and 9/50 (18%) in controls. The conclusion follows the table. A group label may have been reversed in the prose. Swapping groups leaves the chi-square statistic unchanged, so the statistic cannot resolve the conflict. Table 4 is outside the 40 pairs.

**Ages.** With 50 people and sample SD *s*, the sum of all 50 squared distances from the mean is 49*s*². In [each group](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824185/pdf/#page=4), the oldest person alone would exceed that entire sum. The calculation allows a half-year of rounding on the maximum and 0.005 on each printed mean and SD.

| Group | Age, mean ± SD | Range | Minimum for oldest, years² | Maximum for all 50, years² |
|---|---:|---:|---:|---:|
| Control | 32.21 ± 1.21 | 25–45 | (44.5 − 32.215)² ≈ 150.92 | 49 × 1.215² ≈ 72.34 |
| Predictive | 31.30 ± 1.30 | 26–42 | (41.5 − 31.305)² ≈ 103.94 | 49 × 1.305² ≈ 83.45 |

Using divisor 50 also fails. This assumes observed age ranges and correctly labeled SDs. Separately, the inclusion criteria require at least 38 weeks of gestation. The reported ranges start at 36 and 35.5 weeks.

## A third comparison with 57 women per group

[Li’s cervical cancer surgery study, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10118314/#T2) matches [Chen’s full mood table](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197632/#tab2) on all 16 SDs and 14 of 16 means. Both baseline anxiety means are one point lower in Li. All eight after-care pairs match. The bylines of Li and Cheng share the name Li-Ping Li and a Wuhan No. 1 Hospital affiliation.

| After care | Control in both | Intervention in both | Chen *t*, 50 per group | Li *t*, 57 per group | Li Table 2 *P* |
|---|---:|---:|---:|---:|---:|
| Anxiety | 4.03 ± 1.24 | 2.35 ± 0.26 | 9.376 | 10.011 | .017 |
| Depression | 3.37 ± 0.34 | 1.57 ± 0.30 | 28.070 | 29.971 | .009 |
| Fatigue | 3.95 ± 0.32 | 2.27 ± 0.41 | 22.841 | 24.387 | .012 |
| Anger | 4.71 ± 0.51 | 2.95 ± 0.52 | 17.087 | 18.243 | <.001 |

Changing only the group size in a conventional two-sample *t* calculation reproduces all eight after-care test statistics to three decimals. With equal group sizes, multiply the absolute mean difference by √(n / (s₁² + s₀²)). Holding means and SDs fixed gives the same ratio √(57/50) for every unrounded statistic.

The first three *P* values in Li conflict with ordinary two-sided independent *t* tests, which give *P* < .001 for all four comparisons. Li’s prose gives .0172 for fatigue. The [calculation](check.py) uses a conservative fourth-moment bound for a Student variable with at least 56 degrees of freedom, covering both pooled and Welch tests. A different test or contrast would need to be specified.

## What would resolve this?

Compare the submitted tables with the proofs and analysis output. A discrepancy first introduced during typesetting would leave different submitted tables. A match already present in the submissions would move the question earlier. The group assignments for complications and aggregate age counts would also help. No patient identifiers are needed.

[Source coordinates](measurements.csv) · [Extraction](extract.py) · [How the breast surgery data entered a review](../cancer-review/README.md) · [Overview](../README.md)
