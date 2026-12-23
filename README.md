# Checking the numbers in clinical papers

A [cesarean transfusion study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824185/) and a [breast cancer surgery study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197632/) each describe 100 women. **Every mean and standard deviation in the cesarean paper’s first three tables matches the breast surgery paper.** That’s 40 pairs covering mood, heart rate, blood pressure, two hormones and pain.

## See it in the papers

Open [Cheng, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824185/#T2) and [Chen, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197632/#tab4). Read the **MAP** column for the three control rows. Both papers say mean arterial pressure ended above the level recorded the day before. Both tables show it ended below.

[![In both control groups, mean arterial pressure in kPa was 15.83 ± 2.10 the day before, 15.03 ± 3.26 during the procedure and 13.25 ± 2.82 at the end. Both Results sections describe the final value as higher than the first.](assets/pressure.png)](surgery/comparison.md)

[Compare all 40 pairs](surgery/comparison.md) · [Check the chronology and possible explanations](surgery/README.md) · [Find both papers with four numbers](https://europepmc.org/search?query=%22417.42%22%20AND%20%22223.24%22%20AND%20%22278.39%22%20AND%20%22186.75%22)

The publisher [retracted Chen’s breast surgery paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10551207/) before the cesarean journal received Cheng’s manuscript. The notice does not discuss this comparison. The published record cannot tell us how the numbers came to appear twice or whether anyone acted intentionally.

## Two reviews worth checking

| Review | What to look for |
|---|---|
| [Psychological care in cancer](cancer-review/README.md) | The retracted study contributed 100 of 723 participants and **94% of the weight** in a secondary analysis of depression scores. Leaving it out changes the estimate but preserves its direction. |
| [Statins and mortality](statins/README.md) | In an unrelated review, a row reports **6,630 deaths** among 58,265 nonusers. The source study reports **2,246** with the same denominator. |

## Reproduce the comparison

Run this from the repository root with Python 3.10 or later. No packages are required.

~~~sh
python3 verify.py --fetch
~~~

This downloads four published XML records from the NCBI archive. It compares every table in the two surgical papers before reading our CSVs, then checks the matches by measure, time and group. For an offline check of the supplied data, run `python3 verify.py`.

The review calculations start from transcribed figures. [Methods and sources](METHODS.md) explain how to check them and how the papers were found.

Kevin M. Neal initiated this exploratory project. OpenAI Codex searched the literature, extracted the numbers, ran the analyses and drafted these notes. The work has not been peer reviewed. Corrections are welcome via GitHub issues. Please include the article version, table and calculation, and omit patient information.
