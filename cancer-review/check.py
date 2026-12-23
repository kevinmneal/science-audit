"""Reproduce the continuous forest plots and check the severity total. No network."""

import csv
import math
from datetime import date
from fractions import Fraction as F
from pathlib import Path
from statistics import NormalDist

HERE = Path(__file__).resolve().parent
Z = NormalDist().inv_cdf(0.975)
# Numbers of participants, mean difference, limits, Q, Z as displayed.
EXPECTED = {
    "S2": (345, 345, -2.98, -3.29, -2.67, 268.18, 18.87),
    "S3": (361, 362, -2.08, -2.20, -1.96, 372.02, 33.49),
    "S5": (200, 200, -2.14, -2.20, -2.08, 163.49, 68.49),
}
CHEN = "Chen 2022"


def read(filename):
    with (HERE / filename).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def link_to_source(entries):
    source = read("../surgery/measurements.csv")
    chen = [e for e in entries if e["study"] == CHEN]
    assert sorted(e["figure"] for e in chen) == ["S2", "S3", "S5"]
    for item in chen:
        domain = {"S2": "Anxiety", "S3": "Depression", "S5": "Fatigue"}[item["figure"]]
        reports = ["breast", "cesarean"] if domain != "Fatigue" else ["breast"]
        for report in reports:
            for key, group in [("exp", "Observation"), ("control", "Control")]:
                (cell,) = [
                    r
                    for r in source
                    if r["report"] == report
                    and r["measure"] == domain
                    and r["arm"] == group
                    and r["time"] == "after care"
                ]
                for field in ("mean", "sd", "n"):
                    assert F(cell[field]) == F(item[key + "_" + field])
    print(
        "Cancer     Chen rows match the breast report. Anxiety and depression also match the cesarean report."
    )


def pool(items, scale=1):
    weights, differences = {}, {}
    for x in items:
        name = x["study"]
        assert name not in weights
        units = scale if name == CHEN else 1
        variance = sum(F(x[a + "_sd"]) ** 2 / int(x[a + "_n"]) for a in ("exp", "control"))
        difference = F(x["exp_mean"]) - F(x["control_mean"])
        for sign, column in [(-1, "low"), (0, "MD"), (1, "high")]:
            assert round(float(difference) + sign * Z * math.sqrt(variance), 2) == float(x[column])
        weights[name] = 1 / (variance * units**2)
        differences[name] = difference * units
    total = sum(weights.values())
    mu = sum(w * differences[k] for k, w in weights.items()) / total
    q = sum(w * (differences[k] - mu) ** 2 for k, w in weights.items())
    se = 1 / math.sqrt(total)
    m = float(mu)
    return (m, m - Z * se, m + Z * se, float(q), abs(m) / se), {
        k: float(100 * v / total) for k, v in weights.items()
    }


def scores():
    entries = read("plots.csv")
    assert len(entries) == 19
    link_to_source(entries)
    for figure, target in EXPECTED.items():
        group = [e for e in entries if e["figure"] == figure]
        n = tuple(sum(int(e[k + "_n"]) for e in group) for k in ("exp", "control"))
        result, pct = pool(group)
        assert n + tuple(round(x, 2) for x in result) == target
        assert all(round(pct[e["study"]], 1) == float(e["weight"]) for e in group)
        assert round(100 * (1 - (len(group) - 1) / result[3])) == 98
        omitted, _ = pool([e for e in group if e["study"] != CHEN])
        assert (
            tuple(round(x, 2) for x in omitted[:3])
            == {
                "S2": (-7.57, -8.23, -6.91),
                "S3": (-6.52, -7.02, -6.02),
                "S5": (-2.24, -2.31, -2.17),
            }[figure]
        )
        _, rescaled = pool(group, 10)
        if figure == "S3":
            assert round(pct[CHEN], 2) == 94.02 and round(rescaled[CHEN], 2) == 13.59
        print(
            f"{figure}         Chen 100/{sum(n)}, {pct[CHEN]:.4f}% weight. "
            f"Published {result[0]:.2f} [{result[1]:.2f}, {result[2]:.2f}], "
            f"without Chen {omitted[0]:.2f} [{omitted[1]:.2f}, {omitted[2]:.2f}]. "
            f"Chen in tenths of a point: {rescaled[CHEN]:.2f}% weight."
        )


def severity():
    categories = ["severe", "moderate", "mild", "non-depressed"]
    studies = {}
    for x in read("categories.csv"):
        record = studies.setdefault(x["study"], {})
        assert x["category"] not in record
        record[x["category"]] = tuple(
            int(x[k]) for k in ("exp_n", "control_n", "exp_count", "control_count")
        ) + (x["weight"],)
    weights, deltas = {}, {}
    people = 0
    for study, rows in studies.items():
        assert set(rows) == set(categories)
        ((n, m),) = {(v[0], v[1]) for v in rows.values()}
        assert sum(v[2] for v in rows.values()) == n
        assert sum(v[3] for v in rows.values()) == m
        people += n + m
        weights[study] = F(n * m, n + m)
        deltas[study] = {k: F(x, n) - F(y, m) for k, (_, _, x, y, _) in rows.items()}
        assert sum(deltas[study].values()) == 0
    assert people == 179 and len(studies) == 2
    total = sum(weights.values())
    for s, rows in studies.items():
        assert all(
            round(float(100 * weights[s] / (4 * total)), 1) == float(v[4]) for v in rows.values()
        )
    rd = [sum(weights[s] * deltas[s][k] for s in studies) / total for k in categories]
    assert [round(float(v), 2) for v in rd] == [-0.05, -0.12, 0.05, 0.12]
    assert sum(rd) == 0
    print(
        "S4         Category risk differences",
        [round(float(v), 6) for v in rd],
        "sum exactly to zero.",
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please enable assertions.")
    assert (date(2024, 5, 15) - date(2023, 9, 27)).days == 231
    scores()
    severity()
