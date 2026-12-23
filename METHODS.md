# Evidence, scope and reproduction

**Reviewed 23 December 2026**

These investigations use published aggregate results. No individual clinical records were obtained. Results were selected for investigation after screening. The analyses do not estimate the prevalence of errors or the probability of misconduct.

## How the papers were selected

The first Europe PMC query was

~~~text
OPEN_ACCESS:y AND SRC:MED AND FIRST_PDATE:[2023-01-01 TO 2026-12-22] AND ABSTRACT:"observation group" AND ABSTRACT:"control group" AND (ABSTRACT:patients OR ABSTRACT:children)
~~~

Of 1,509 hits, 1,507 were retained after dropping two titles that began with RETRACTED. Additional searches for numeric combinations, related topics, citations and notices added 473 records. The resulting 1,980 open-access texts include targeted searches and retractions. Results can change as the index changes. The reviews were checked separately.

The screen looked for shared decimal mean–SD pairs and strings of numbers across tables. It can miss spaces in decimals, altered values and image-only tables. The initial comparison found 38 shared pairs between the breast and cesarean papers. Two SDs in the cesarean XML contain a space inside a decimal, “0. 13” and “0. 12”. Checking those against the [printed page](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824185/pdf/#page=5) brought the total to 40 matched positions. Repeated comparisons, dependent outcomes and targeted selection preclude a simple chance calculation.

This repository reproduces the selected comparisons. It omits the original search cache, unreviewed leads and third-party documents. The chart was drawn from the control MAP rows of [measurements.csv](surgery/measurements.csv).

## Check source records

Use Python 3.10+ with assertions enabled. No package installation is required. From the directory containing [verify.py](verify.py) run

~~~sh
python3 verify.py
python3 verify.py --fetch
~~~

The first run uses the included numbers. The second also fetches the four versioned XML files below, uses SHA-256 to check each version, reconstructs the surgical CSVs in memory, and checks selected statements and dates. If a record changes or is no longer available, inspect the original version or differences before updating the check.

| Record | Publication | Archived XML |
|---|---|---|
| Breast surgery, retracted | [Chen, 2022](https://doi.org/10.1155/2022/1853754) | [PMC9197632.1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9197632.1/PMC9197632.1.xml) |
| Retraction | [Publisher, 2023](https://doi.org/10.1155/2023/9836745) | [PMC10551207.1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10551207.1/PMC10551207.1.xml) |
| Cesarean transfusion | [Cheng, 2024](https://doi.org/10.12998/wjcc.v12.i1.51) | [PMC10824185.1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10824185.1/PMC10824185.1.xml) |
| Cervical surgery | [Li, 2023](https://doi.org/10.1097/MD.0000000000033504) | [PMC10118314.1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10118314.1/PMC10118314.1.xml) |

Alternatively, save those files under their PMC identifiers without the version suffix, e.g. `PMC9197632.xml` or `PMC9197632.xml.gz`, and run `python3 verify.py --xml /path/to/folder`. [The extractor](surgery/extract.py) contains the expected digests of uncompressed XML. Row and cell coordinates count actual XML rows and cells from 1, including headers. Spanned cells are counted only where present. The extractor strips whitespace and significance superscripts from numerical cells. The comparison treats trailing zeros as equivalent.

The separate [cancer review check](cancer-review/README.md) reads transcriptions of the plotted numbers and checks the arithmetic and links between reports. With `--supplement` the script also checks the original figure hashes in a local copy of the first Wiley supplement. The [statin case](statins/README.md) compares transcribed values and checks a proposed arithmetic explanation. Hashes identify files. Arithmetic agreement does not verify patient observations or rule out transcription errors. All source articles and supplements remain with their publishers.

## Public record and open questions

The breast cancer retraction is public. The [statin correction](https://doi.org/10.7759/cureus.c461) addresses a different outcome. Searches by article identifiers, titles, pairs of identifiers, distinctive numbers and relevant terms in English and Chinese did not locate an earlier public account of the leading comparisons. Direct [PubPeer](https://pubpeer.com/search) DOI searches for Chen, Cheng, Li, Wang and Ghani Khan returned no matching discussions at the time checked. This search cannot establish priority or rule out private correspondence, alternate identifiers, unindexed discussions or later corrections.

The most useful next checks are the original submitted tables, statistical output, arm assignments, extraction worksheets, scoring rules and review protocols. A public correction that changes a conclusion should be linked to the affected result and dated. When citing these checks, include the repository revision and cite the original papers separately.

[Return to the audit](README.md)
