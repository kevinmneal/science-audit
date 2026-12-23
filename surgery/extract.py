"""Check the extracts against four versioned PMC XML records. Standard library."""

import argparse
import csv
import gzip
import hashlib
import io
import re
import ssl
from collections import Counter
from decimal import Decimal
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
SOURCES = {
    "breast": (
        "PMC9197632",
        "10.1155/2022/1853754",
        "5a6e4f7d0cf126789bd40852d2d47784078c167e1ea2f14ee08dbbd55e0e57da",
    ),
    "cesarean": (
        "PMC10824185",
        "10.12998/wjcc.v12.i1.51",
        "046722aa2482ffc20db4bde70aba5bd248a3cae64005c3e700263c3af6732ed0",
    ),
    "cervical": (
        "PMC10118314",
        "10.1097/MD.0000000000033504",
        "fc7490831db81ab8b408053ccc48720818c6d9790e997ac4a14c7418f396e5cf",
    ),
    "notice": (
        "PMC10551207",
        "10.1155/2023/9836745",
        "af4d49b63abe8baac17b343eff9f43a30c2971c5f500bce03bbb695374d7c1d9",
    ),
}


def contents(node):
    return " ".join("".join(node.itertext()).split()).replace("−", "-")


def source(name, directory):
    pmc, doi, digest = SOURCES[name]
    if directory:
        path = directory / f"{pmc}.xml"
        raw = (
            path.read_bytes()
            if path.is_file()
            else gzip.decompress(path.with_suffix(".xml.gz").read_bytes())
        )
    else:
        url = f"https://pmc-oa-opendata.s3.amazonaws.com/{pmc}.1/{pmc}.1.xml"
        context = ssl.create_default_context()
        if not context.get_ca_certs() and Path("/etc/ssl/cert.pem").is_file():
            context.load_verify_locations("/etc/ssl/cert.pem")
        with urlopen(url, context=context, timeout=30) as f:
            raw = f.read(2_000_000)
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError(
            f"{pmc} differs from the checked version. Inspect the source before using it."
        )
    article = ET.fromstring(raw)
    assert article.findtext('.//article-id[@pub-id-type="doi"]') == doi
    print(f"{pmc}.1   DOI and SHA-256 match")
    return article


def rows(article, number):
    (table,) = [
        t
        for t in article.findall(".//table-wrap")
        if contents(t.find("label")) == f"Table {number}"
    ]
    return [[contents(c) for c in tr if c.tag in {"td", "th"}] for tr in table.findall(".//tr")]


def all_pairs(article):
    """Count every mean ± SD in all body cells, ignoring study labels and row order."""
    tables = {}
    for table in article.findall(".//table-wrap"):
        pairs = Counter()
        for cell in table.findall(".//td"):
            if "±" not in contents(cell):
                continue
            # Two decimal points in Cheng are followed by a stray space.
            value = contents(cell).replace(" ", "").rstrip("abcABC,")
            mean, sd = value.split("±")
            pairs[Decimal(mean), Decimal(sd)] += 1
        tables[table.attrib["id"]] = pairs
    return tables


def compare_all_tables(articles):
    """Run before assigning outcomes, times or arms, without reading either CSV."""
    delivery = all_pairs(articles["cesarean"])
    breast = all_pairs(articles["breast"])
    print("Table overlaps, ignoring row and column labels")
    print("Cheng  pairs   Chen " + "  ".join(breast))
    for name, pairs in delivery.items():
        counts = [(pairs & other).total() for other in breast.values()]
        print(f"{name:<5} {pairs.total():6}    " + "".join(f"{k:6}" for k in counts))

    left = sum(delivery.values(), Counter())
    right = sum(breast.values(), Counter())
    shared = left & right
    print(
        f"{len(shared)} distinct pairs shared, out of {left.total()} in Cheng and {right.total()} in Chen."
    )
    assert len(shared) == left.total() == 40 and right.total() == 80


def extract(articles):
    measurements = []
    tests = []

    def entry(r, c, measure, time):
        label = table[r][0]
        group = re.fullmatch(r"(Control|Observation) group \((?:n = )?(\d+)\)", label)
        assert group, label
        arm, n = group.groups()
        pair = re.fullmatch(r"(\d+\.\d+)±(\d+\.\d+)[a-zA-Z,]*", table[r][c].replace(" ", ""))
        assert pair, (name, number, r, c)
        measurements.append([name, number, r + 1, c + 1, measure, time, arm, n, *pair.groups()])

    for name, number, kind in [
        ("breast", 2, "mood"),
        ("breast", 4, "vitals"),
        ("breast", 5, "pain"),
        ("cesarean", 1, "mood"),
        ("cesarean", 2, "vitals"),
        ("cesarean", 3, "pain"),
        ("cervical", 2, "mood"),
    ]:
        table = rows(articles[name], number)
        if kind == "vitals":
            times = {
                "breast": [
                    "1 d before the operation",
                    "Operation in progress",
                    "At the end of the operation",
                ],
                "cesarean": [
                    "1 d before delivery",
                    "Childbirth in progress",
                    "At the end of labor",
                ],
            }
            assert [table[r][0] for r in (1, 4, 7)] == times[name]
            assert len(table) == 10 and all(len(row) == 5 for row in table)
            for c, measure in enumerate(("HR", "MAP", "NE", "E"), 1):
                assert table[0][c].startswith(measure + " ")
                for i, time in enumerate(("day before", "during", "end")):
                    for r in (3, 2):
                        entry(r + 3 * i, c, measure, time)
            continue

        if kind == "mood":
            domains = ["Anxiety", "Depression", "Fatigue", "Anger"][: len(table[0]) - 1]
            assert [s.split()[0] for s in table[0][1:]] == domains
            columns = [(d, t) for d in domains for t in ("before care", "after care")]
            assert [s.lower().replace("aftercare", "after care") for s in table[1]] == [
                t for _, t in columns
            ]
            start = 2
        else:
            hours = (2, 6, 12, 24)
            wording = "hours after surgery" if name == "breast" else "h after delivery"
            assert table[0][1:] == [f"{h} {wording}" for h in hours]
            columns = [("Pain", f"{h} h") for h in hours]
            start = 1
        assert len(table) == start + 4
        assert all(len(row) == 1 + len(columns) for row in table[start:])
        for c, (domain, time) in enumerate(columns, 1):
            for r in (start, start + 1):
                entry(r, c, domain, time)
            statistic = table[-2][0]
            assert statistic == ("t" if kind == "mood" else "F") and table[-1][0].startswith("P")
            tests.append([name, number, c + 1, domain, time, statistic, table[-2][c], table[-1][c]])
    return {
        "measurements.csv": (
            ["report", "table", "row", "cell", "measure", "time", "arm", "n", "mean", "sd"],
            measurements,
        ),
        "tests.csv": (
            ["report", "table", "cell", "measure", "time", "statistic", "value", "p_printed"],
            tests,
        ),
    }


def confirm_context(articles):
    chen, cheng, notice = (articles[x] for x in ("breast", "cesarean", "notice"))
    assert notice.get("article-type") == "retraction"
    assert any(
        e.get("{http://www.w3.org/1999/xlink}href") == "PMC9197632"
        for e in notice.findall(".//related-article")
    )

    def date(item):
        return tuple(int(item.findtext(k)) for k in ("year", "month", "day"))

    assert date(notice.find('.//pub-date[@pub-type="epub"]')) == (2023, 9, 27)
    assert date(cheng.find('.//history/date[@date-type="received"]')) == (2023, 10, 11)
    assert any(
        "HR and MAP of the control group during the operation were higher" in contents(p)
        and "but still higher than the level 1 day before the operation" in contents(p)
        for p in chen.findall(".//body//p")
    )
    body = contents(cheng.find("body"))
    assert any(
        "HR and MAP in the control group were higher during pregnancy" in contents(p)
        and "but remained higher than those one day before delivery" in contents(p)
        for p in cheng.findall(".//body//p")
    )
    assert "observation group were 18%" in contents(cheng.find(".//abstract"))
    assert "observation group were 18% compared with 4% in the control group" in body
    complications = rows(cheng, 4)
    assert [(r[0], r[-1]) for r in complications[1:3]] == [
        ("Control group (50)", "9 (18)"),
        ("Observation group (50)", "2 (4)"),
    ]
    for phrase in ("25-45", "32.21±1.21", "26-42", "31.30±1.30"):
        assert phrase in body.replace(" ", "")
    for phrase in ("Gestational age ≥ 38 wk", "36-41 wk", "35.5-41 wk"):
        assert phrase in body
    for mean in ("54.73", "55.02"):
        assert "aged " + mean in contents(chen.find("body"))
    print(
        "Retraction, dates, pressure language, ages, gestation and complication assignments checked."
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--from-dir", type=Path, help="Use PMC<number>.xml or PMC<number>.xml.gz locally"
    )
    parser.add_argument(
        "--export", type=Path, help="Write fresh CSVs to a new directory after comparison"
    )
    args = parser.parse_args()
    articles = {name: source(name, args.from_dir) for name in SOURCES}
    compare_all_tables(articles)
    confirm_context(articles)
    files = {}
    for filename, (header, data) in extract(articles).items():
        buffer = io.StringIO()
        writer = csv.writer(buffer, lineterminator="\n")
        writer.writerows([header, *data])
        files[filename] = buffer.getvalue()
        assert files[filename] == (HERE / filename).read_text(encoding="utf-8"), filename
        print(f"{filename}   {len(data)} rows reproduced from XML")
    if args.export:
        args.export.mkdir(exist_ok=False)
        for name, data in files.items():
            (args.export / name).write_bytes(data.encode("utf-8"))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python without -O to enable the checks.")
    main()
