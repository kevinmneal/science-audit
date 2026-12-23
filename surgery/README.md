# Two surgical reports share 40 means and standard deviations

[All 40 pairs](comparison.md) · [Measurement coordinates](measurements.csv) · [Printed tests](tests.csv) · [Calculation](check.py) · [Source extraction](extract.py)

Both reports describe 100 women, 50 in each arm. A report of breast cancer surgery describes random allocation. A report of cesarean delivery with rapid massive transfusion describes a retrospective comparison. The group mean ages in the first paper, 54.73 and 55.02, are higher than the oldest reported ages in the second, 45 and 42. The two cohorts as described cannot be identical.

## One row to check by eye

These are the control groups during the procedures. Each cell is a mean with its standard deviation (SD).

| Source | Heart rate per minute | Mean arterial pressure, kPa | Norepinephrine, ng/L | Epinephrine, ng/L |
|---|---:|---:|---:|---:|
| [Chen, breast surgery, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197632/#tab4) | 86.34 ± 6.53 | 15.03 ± 3.26 | 417.42 ± 37.79 | 186.75 ± 20.27 |
| [Cheng, cesarean delivery, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824185/#T2) | 86.34 ± 6.53 | 15.03 ± 3.26 | 417.42 ± 37.79 | 186.75 ± 20.27 |

Both results sections describe control heart rate and pressure rising above baseline and ending above it. In both tables heart rate follows that pattern. Pressure falls from **15.83 to 15.03 to 13.25 kPa**. Describing the two variables together could explain the prose error. The question remains why the same summaries appear for two different operations.

| Cesarean table | Breast table | Matching positions |
|---|---|---:|
| 1 · Anxiety and depression | 2 · First two domains | 8 of 8 |
| 2 · Physiology | 4 · All four variables at three times | 24 of 24 |
| 3 · Pain | 5 · Four time points | 8 of 8 |

This covers every mean and SD in those three cesarean tables. It excludes baseline prose and the fourth table. Eight test statistics and eight reported P values also agree numerically. These quantities depend on the underlying summaries. The match count describes positions, with no random-match probability assigned.

## Chronology

| Date | Public record |
|---|---|
| 7 Jun 2022 | [Chen et al.](https://doi.org/10.1155/2022/1853754) report breast cancer surgery between March 2019 and June 2021. |
| 21 Apr 2023 | [Li et al.](https://doi.org/10.1097/MD.0000000000033504) report a cervical cancer surgery study. See the separate comparison below. |
| 27 Sep 2023 | [The publisher retracts Chen](https://doi.org/10.1155/2023/9836745). The notice describes integrity concerns. |
| 11 Oct 2023 | [The journal records receipt of Cheng](https://www.wjgnet.com/2307-8960/full/v12/i1/51.htm), 14 days after the retraction. |
| 6 Jan 2024 | [Cheng et al.](https://doi.org/10.12998/wjcc.v12.i1.51) report cesarean transfusions between June 2019 and June 2021. |

The reported recruitment periods overlap and the affiliations contain similar hospital names in Wuhan. Shared personnel, records or templates deserve consideration. Dates of receipt cannot establish when the material was prepared or who knew about the retraction. No reference to the breast study was located in the cesarean bibliography. The public [review](https://f6publishing.blob.core.windows.net/2288648b-5064-4bd1-b971-638fcf79b7d8/WJCC-12-51-peer-reviews.pdf) and [response](https://f6publishing.blob.core.windows.net/2288648b-5064-4bd1-b971-638fcf79b7d8/WJCC-12-51-answering-reviewers.pdf) do not discuss the overlap.

## Two checks within the cesarean study

**Complications.** The [methods](https://www.wjgnet.com/2307-8960/full/v12/i1/51.htm) put predictive care in the observation group. The abstract and results report 18% complications in that group and 4% in controls. [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824185/#T4) gives 2/50 (4%) in the observation group and 9/50 (18%) in controls. The conclusion favors the table’s direction. A label swap in the prose is plausible. Swapping the two arms cannot change the chi-square statistic, so it cannot resolve the discrepancy.

**Ages.** For 50 people with a sample SD of s, squared distances from the mean sum to 49s². One person alone cannot contribute more. If the stated ranges are observed ages, each arm fails even after allowing a half-year of rounding on the maximum and 0.005 on the printed mean and SD.

| Group | Mean ± SD | Range | Smallest squared distance of the oldest person | Largest allowed total for 50 |
|---|---:|---:|---:|---:|
| Control | 32.21 ± 1.21 | 25–45 | (44.5 − 32.215)² = 150.92 | 49 × 1.215² = 72.34 |
| Predictive | 31.30 ± 1.30 | 26–42 | (41.5 − 31.305)² = 103.94 | 49 × 1.305² = 83.45 |

Even a population SD using divisor 50 fails. Incorrect ranges or mislabeled dispersion statistics could change the interpretation. The numbers are in the [baseline paragraph on PDF page 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824185/pdf/#page=4).

## A third study reports 57 patients per arm

[Li et al., cervical cancer surgery, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10118314/#T2) and [Chen Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197632/#tab2) have the same 16 SDs. Fourteen of the 16 means match. Li’s two baseline anxiety means are each one point lower. **Every after-care pair agrees** although Li reports 57 patients per arm and Chen reports 50.

| After care | Control in both | Intervention in both | Chen t, n = 50 per arm | Li t, n = 57 per arm | Li P |
|---|---:|---:|---:|---:|---:|
| Anxiety | 4.03 ± 1.24 | 2.35 ± 0.26 | 9.376 | 10.011 | .017 |
| Depression | 3.37 ± 0.34 | 1.57 ± 0.30 | 28.070 | 29.971 | .009 |
| Fatigue | 3.95 ± 0.32 | 2.27 ± 0.41 | 22.841 | 24.387 | .012 |
| Anger | 4.71 ± 0.51 | 2.95 ± 0.52 | 17.087 | 18.243 | <.001 |

Changing only the group size in an ordinary independent two-sample t calculation reproduces **all eight reported after-care t statistics** to three decimals. With equal group sizes, the absolute mean difference is multiplied by √(n / (s₁² + s₀²)). Keeping the printed means and SDs fixed therefore multiplies the unrounded statistic by √(57/50). This determines a numerical relationship. It cannot tell which summary, if any, came from patient observations.

The first three P values in Li do not fit an ordinary two-sided independent t test with the stated group sizes. Such a test gives P < .001 for all four comparisons. With n = 57 per arm, pooled or Welch degrees of freedom are at least 56. Even an upper bound on the probability suffices. For a Student variable T with ν degrees of freedom, E[T⁴] = 3ν²/((ν−2)(ν−4)) for ν > 4. Divide this by the fourth power of the smallest absolute t consistent with rounding. The bound is below .001 in each case. A different test, a different contrast or an incorrect label would require clarification. The paper does not specify every test in detail.

## Evidence that would distinguish explanations

Compare the original submissions, proofs and analysis exports. A change first introduced at typesetting would leave a different submitted table. Matching submissions would move the question earlier. Aggregate age frequencies, group assignments for complications, time-stamped summary counts and the original scoring rules would help without exposing patient identities.

[Return to the audit](../README.md) · [How the results entered a cancer review](../cancer-review/README.md)
