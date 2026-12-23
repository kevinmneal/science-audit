# Science Audit

**Two operations, 40 matching results.** Compare [Table 2 of a 2024 cesarean transfusion study](https://www.wjgnet.com/2307-8960/full/v12/i1/51.htm) with [Table 4 of a 2022 breast cancer surgery study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197632/#tab4). Look at mean arterial pressure in the control group. Both papers describe an increase. Both tables show the same decline.

[![Control mean arterial pressure was 15.83, 15.03 and 13.25 kPa before, during and at the end of either procedure. Each control group reportedly had 50 patients. The breast surgery paper was retracted.](assets/pressure.png)](surgery/comparison.md)

Every mean and standard deviation in the cesarean study’s first three tables matches the corresponding entry in the breast surgery report. The [publisher retracted the breast surgery study](https://doi.org/10.1155/2023/9836745) in September 2023. The notice predates the cesarean submission. It does not address this comparison.

**[Compare all 40 pairs](surgery/comparison.md)** · [Check the dates and possible explanations](surgery/README.md) · [Follow the numbers into a cancer review](cancer-review/README.md)

## Three checks you can repeat

| Question | What the published numbers show |
|---|---|
| [How far does the match extend?](surgery/README.md) | Blood pressure, heart rate, two hormone concentrations, mood and pain match across the two studies. A third study of cervical cancer surgery matches the breast paper’s full mood table on 14 of 16 means and all 16 standard deviations. |
| [How much weight did the retracted trial carry?](cancer-review/README.md) | A 2025 review gives the breast study 94.0% of the weight for depression scores and 77.9% for anxiety. Omitting it preserves the direction of both results. Neither percentage describes the review’s primary well-being analysis. |
| [Do the mortality counts agree?](statins/README.md) | In an unrelated statin review, one row reports 8,484 deaths. The source’s entire matched cohort had 4,043. Both review numerators equal six times counts for a different endpoint. |

## Run locally

From this directory with Python 3.10 or later, run the offline checks. They use only the standard library.

~~~sh
python3 verify.py
~~~

To compare the surgical CSV files against the original records, allow four HTTPS downloads from the [NCBI open archive](https://registry.opendata.aws/ncbi-pmc/).

~~~sh
python3 verify.py --fetch
~~~

The second command checks source hashes and reconstructs the numerical extracts in memory. The reviews contain graphical tables. Codex read the plotted rows and recorded the values in CSV files. The code checks the arithmetic, and each case links to the original figures for visual comparison. See [methods and source checks](METHODS.md) for details.

## What remains open

These are checks of published summaries. They cannot establish who prepared a table, what happened to individual patients or whether any discrepancy was intentional. The reports could share upstream material or contain production, labeling or analysis errors. No clinical recommendation follows.

This is an exploratory, AI-assisted analysis. Kevin M. Neal initiated the investigation. OpenAI Codex conducted the search, extracted values, wrote and ran the analyses, and drafted the text. The checks have not undergone peer review. The [methods](METHODS.md) identify previous public interventions and search limitations. No claim of discovery priority is made.

**Corrections welcome.** Please identify the article, version, table and disputed calculation. Please leave patient information, guesses about individuals and unpublished records out of public discussion. If a source changes or the comparison is mistaken, the correction should be visible in the case note and version history.
