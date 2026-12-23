"""Compare summaries by outcome, time and arm. No network access."""

import argparse
import csv
import sys
from collections import Counter
from contextlib import redirect_stdout
from decimal import Decimal
from math import sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
BREAST, CS, CERV = "breast", "cesarean", "cervical"
MOOD = ("Anxiety", "Depression", "Fatigue", "Anger")
LABELS = {
    "HR": "Heart rate (/min)",
    "MAP": "Mean arterial pressure (kPa)",
    "NE": "Norepinephrine (ng/L)",
    "E": "Epinephrine (ng/L)",
}


def read(filename, keys):
    records = {report: {} for report in (BREAST, CS, CERV)}
    with (HERE / filename).open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            part = records[row["report"]]
            key = tuple(row[k] for k in keys)
            assert key not in part, key
            part[key] = row
    return records


def pair(row):
    return Decimal(row["mean"]), Decimal(row["sd"])


def show(row):
    return row["mean"] + " ± " + row["sd"]


def aligned(data, tests):
    a, b = data[BREAST], data[CS]
    assert [len(data[k]) for k in (BREAST, CS, CERV)] == [48, 40, 16]
    assert set(b) <= set(a)
    assert Counter(k[0] for k in b) == {
        "HR": 6,
        "MAP": 6,
        "NE": 6,
        "E": 6,
        "Anxiety": 4,
        "Depression": 4,
        "Pain": 8,
    }
    lines = [
        "# All 40 matching pairs",
        "",
        "Each entry gives a mean ± standard deviation for 50 people. "
        "Both papers call the intervention group “Observation.” "
        "Times are labels relative to each procedure or care period. "
        "The studies describe different interventions.",
        "",
        "[Source rows and cells](measurements.csv) · [Interpretation](README.md) · [How to reproduce this page](../METHODS.md)",
        "",
    ]
    for left, right, heading in [
        (4, 2, "Physiology"),
        (2, 1, "Anxiety and depression"),
        (5, 3, "Pain"),
    ]:
        lines.extend(
            [
                f"## {heading}",
                "",
                f"[Cheng, Table {right}](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824185/#T{right}) "
                f"and [Chen, Table {left} (retracted)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9197632/#tab{left})",
                "",
                "|Measure|Time|Group|Cesarean|Breast surgery|",
                "|---|---|---|---:|---:|",
            ]
        )
        for key, y in b.items():
            if int(y["table"]) != right:
                continue
            x = a[key]
            assert int(x["table"]) == left
            assert x["n"] == y["n"] == "50"
            assert pair(x) == pair(y), key
            label, time, group = key
            lines.append(f"|{LABELS.get(label, label)}|{time}|{group}|{show(y)}|{show(x)}|")
        lines.append("")
    assert sum("±" in s and s.startswith("|") for s in lines) == 40
    for paper in [a, b]:
        values = [paper["MAP", t, "Control"]["mean"] for t in ("day before", "during", "end")]
        assert values == ["15.83", "15.03", "13.25"]
    print("Surgery    40/40 matching pairs. Control MAP in kPa:", " -> ".join(values))
    ta, tb = tests[BREAST], tests[CS]
    assert len(tb) == 8 and len(ta) == 12
    lines.extend(
        [
            "## Test statistics and P values",
            "",
            "These [tests](tests.csv) are separate from the 40 pairs. "
            "A printed zero reflects the paper’s display precision.",
            "",
            "|Measure|Time|Test|Cesarean|Breast|Cesarean P|Breast P|",
            "|---|---|---|---:|---:|---:|---:|",
        ]
    )
    for key, y in tb.items():
        x = ta[key]
        for column in ("value", "p_printed"):
            assert Decimal(x[column]) == Decimal(y[column]), (key, column)
        lines.append(
            f"|{key[0]}|{key[1]}|{key[2]}|{y['value']}|{x['value']}|{y['p_printed']}|{x['p_printed']}|"
        )
    print("Surgery    8/8 test statistics and 8/8 printed probabilities agree numerically.")
    lines.extend(["", "[Interpretation, limitations and sources](README.md)", ""])
    return "\n".join(lines)


def ages():
    # Cheng Results, baseline paragraph. Use the most favorable rounding endpoints.
    # The bound even allows the stated maximum to have rounded up by half a year.
    for arm, maximum, mean, sd in (("Control", 45, 32.21, 1.21), ("Observation", 42, 31.30, 1.30)):
        minimum_cost = (maximum - 0.5 - (mean + 0.005)) ** 2
        budget = 49 * (sd + 0.005) ** 2
        assert minimum_cost > 50 * (sd + 0.005) ** 2 > budget
        print(
            f"Age        {arm}: minimum for oldest {minimum_cost:.2f}, maximum for all 50 {budget:.2f} squared years (rounded)."
        )


def cervical(data, tests):
    a, b = data[BREAST], data[CERV]
    assert len(tests[CERV]) == 8 and set(b) <= set(a)
    assert {r["n"] for r in b.values()} == {"57"}
    assert all(pair(a[k])[1] == pair(b[k])[1] for k in b)
    diff = {k: pair(b[k])[0] - pair(a[k])[0] for k in b if pair(a[k]) != pair(b[k])}
    assert diff == {("Anxiety", "before care", arm): -1 for arm in ("Control", "Observation")}
    print("Cervical   16/16 SDs and 14/16 means match. Both baseline anxiety means differ by 1.")
    for domain in MOOD:
        ts = []
        for report in (BREAST, CERV):
            x, y = [data[report][domain, "after care", g] for g in ("Control", "Observation")]
            n = int(x["n"])
            assert n == int(y["n"]) == (50 if report == BREAST else 57)
            t = (float(x["mean"]) - float(y["mean"])) * sqrt(
                n / (float(x["sd"]) ** 2 + float(y["sd"]) ** 2)
            )
            published = tests[report][domain, "after care", "t"]
            assert round(t, 3) == float(published["value"])
            ts.append(t)
        assert abs(ts[1] / ts[0] - sqrt(57 / 50)) < 1e-12
        # If the reported statistic has a Student t reference distribution with
        # df >= 56, its fourth moment is bounded by that for 56 df. Markov's
        # inequality on T^4 gives a conservative bound on the two-sided tail.
        threshold = abs(float(published["value"])) - 0.0005
        bound = 3 * 56**2 / ((56 - 2) * (56 - 4) * threshold**4)
        assert bound < 0.001
        if domain != "Anger":
            assert float(published["p_printed"]) - 0.0005 > bound
        print(
            f"Cervical   {domain}: t(50 per arm) {ts[0]:.3f}, t(57 per arm) {ts[1]:.3f}, "
            f"printed P {published['p_printed']}, ordinary independent-test P < .001."
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--print-table",
        action="store_true",
        help="Write comparison.md to stdout and send diagnostics to stderr",
    )
    args = parser.parse_args()
    data = read("measurements.csv", ("measure", "time", "arm"))
    tests = read("tests.csv", ("measure", "time", "statistic"))
    with redirect_stdout(sys.stderr if args.print_table else sys.stdout):
        display = aligned(data, tests)
        ages()
        cervical(data, tests)
    if args.print_table:
        sys.stdout.write(display)
    else:
        assert display == (HERE / "comparison.md").read_text(encoding="utf-8"), (
            "Stale comparison.md"
        )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please enable assertions.")
    main()
