# Sources and reproducibility

**Checked 23 December 2026.** This is an exploratory comparison of published summaries. The analyses use no individual clinical records. Selection was deliberate, so the findings cannot estimate how common errors are.

## Run the checks

Use Python 3.10 or later with assertions enabled. Run the commands from the repository root. Only the standard library is needed.

| Command | What it checks |
|---|---|
| `python3 verify.py --fetch` | Downloads four versioned XML records from the NCBI archive, checks the sources and runs the offline checks. |
| `python3 verify.py` | Uses the supplied CSVs to reproduce the surgical comparison, review calculations and sensitivity analyses. |
| `python3 verify.py --xml PATH` | Uses local copies of the XML records instead of the network. Use filenames like `PMC9197632.xml` or `PMC9197632.xml.gz`. |
| `python3 verify.py --supplement FILE.docx` | Also checks six embedded figures in the [first Wiley supplement](https://onlinelibrary.wiley.com/doi/10.1111/jep.70175). Can be combined with either XML option. |

### Two ways to check the surgery tables

First, [the extractor](surgery/extract.py) reads every table cell containing ± in the two papers. It counts decimal pairs without reading the CSVs or using any outcome, group or time labels. The intersection is counted with multiplicity. The 40 cesarean pairs are distinct and all occur among the 80 pairs in the breast surgery paper.

| Number of shared pairs | Chen 1 | Chen 2 | Chen 3 | Chen 4 | Chen 5 |
|---|---:|---:|---:|---:|---:|
| Cheng 1 · Mood | 0 | 8 | 0 | 0 | 0 |
| Cheng 2 · Physiology | 0 | 0 | 0 | 24 | 0 |
| Cheng 3 · Pain | 0 | 0 | 0 | 0 | 8 |
| Cheng 4 · Complications | 0 | 0 | 0 | 0 | 0 |

Second, the extractor checks the headers and reconstructs [measurements.csv](surgery/measurements.csv) and [tests.csv](surgery/tests.csv). [The comparison](surgery/check.py) checks positions by outcome, group and relative time, including group sizes. Whitespace, trailing zeros and significance letters do not affect numeric equality. Row and cell coordinates start at one and include headers. Spanned cells count only where present in the XML. The complication table reports counts and percentages.

To export fresh CSVs to a new directory and print the side-by-side comparison as Markdown, run

~~~sh
python3 surgery/extract.py --export fresh
python3 surgery/check.py --print-table
~~~

The first command also checks that the CSVs agree with the repository. The second uses the repository CSVs and sends diagnostic messages to standard error. A normal run of `verify.py` checks that [comparison.md](surgery/comparison.md) agrees with the generated page.

| Record | Article | [NCBI archive](https://registry.opendata.aws/ncbi-pmc/) |
|---|---|---|
| Cesarean transfusion | [Cheng, 2024](https://doi.org/10.12998/wjcc.v12.i1.51) | [PMC10824185.1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10824185.1/PMC10824185.1.xml) |
| Breast surgery, retracted | [Chen, 2022](https://doi.org/10.1155/2022/1853754) | [PMC9197632.1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9197632.1/PMC9197632.1.xml) |
| Retraction | [Publisher, 2023](https://doi.org/10.1155/2023/9836745) | [PMC10551207.1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10551207.1/PMC10551207.1.xml) |
| Cervical surgery | [Li, 2023](https://doi.org/10.1097/MD.0000000000033504) | [PMC10118314.1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10118314.1/PMC10118314.1.xml) |

The extractor checks each DOI and the SHA-256 digest of the uncompressed XML. A mismatch calls for inspecting the version. [The illustration](assets/pressure.png) uses the control MAP rows of Cheng Table 2 and Chen Table 4, with short excerpts from the accompanying Results sections. Emphasis is added.

### Reviews

The [cancer review](cancer-review/README.md) and [statin review](statins/README.md) publish their key inputs as figures. Codex transcribed these into the included CSVs. The checks recalculate printed results and compare selected rows with the source studies. Readers still need to compare the CSVs with the figures. A file hash establishes which version was used. Arithmetic alone cannot certify a transcription.

## How the papers were found

The first [Europe PMC](https://europepmc.org/) query was

~~~text
OPEN_ACCESS:y AND SRC:MED AND FIRST_PDATE:[2023-01-01 TO 2026-12-22] AND ABSTRACT:"observation group" AND ABSTRACT:"control group" AND (ABSTRACT:patients OR ABSTRACT:children)
~~~

Of 1,509 hits, 1,507 remained after excluding two titles beginning with RETRACTED. These included Cheng and Li. Additional searches for numbers, topics, citations and notices added 473 records. The resulting set of 1,980 texts included known retractions. Chen’s 2022 paper was outside the initial date window. A follow-up query that returned all three papers was

~~~text
OPEN_ACCESS:y AND SRC:MED AND ("4.03" AND "2.35" AND "3.37" AND "1.57" AND "1.24" AND "0.26" AND ("nursing" AND "anxiety"))
~~~

The screen looked for recurring decimal pairs and sequences. It found 38 shared pairs in Cheng and Chen. Two SDs in Cheng contain spaces within decimals, `0. 13` and `0. 12`. Checking [the printed table on page 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC10824185.1/PMC10824185.1.pdf#page=5) and resolving those spaces gives 40. The [four-number search](https://europepmc.org/search?query=%22417.42%22%20AND%20%22223.24%22%20AND%20%22278.39%22%20AND%20%22186.75%22) returned exactly those two papers on the date above. Those terms were chosen **after** seeing the match. The query is a way to find the papers. It cannot measure the chance of a match.

Following citations to Chen led to the cancer review. A separate Europe PMC search for open-access meta-analyses with “mortality” and “randomized” in the abstract, dated 1 July 2025 through 23 December 2026, led to a cardiovascular screen of 44 papers that included the statin review. This repository reproduces selected comparisons. It excludes the broader search cache, unreviewed leads and publisher files.

## Earlier public reports

The [breast surgery retraction](https://pmc.ncbi.nlm.nih.gov/articles/PMC10551207/) and [statin correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC13354013/) are public. The former predates receipt of the cesarean manuscript. The latter concerns a different outcome. The citation from the cancer review to Chen is also public.

Searches for earlier accounts of the specific numerical comparisons included article identifiers and titles, paired identifiers, distinctive values and procedure terms in English and Chinese. The checks included [PubPeer](https://pubpeer.com/search), GitHub code and issues, public posts on X, [Audit Science](https://audit.science/) and the 30-day index at [Science Audit](https://scienceaudit.ai/). Neither site is affiliated with this project.

No earlier account of the specific comparisons surfaced in the material checked. Indexes miss images, large files, alternate identifiers, deleted posts and private correspondence. No claim of priority is made. Please link earlier work or corrections with the article, table and date.

[Overview](README.md)
