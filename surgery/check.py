"""Compare summaries by outcome, time and arm. No network access."""
import csv
import sys
from collections import Counter
from decimal import Decimal
from math import sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
BREAST, CS, CERV = "breast", "cesarean", "cervical"
MOOD = ("Anxiety", "Depression", "Fatigue", "Anger")
LABELS = {"HR": "Heart rate (/min)", "MAP": "Mean arterial pressure (kPa)",
          "NE": "Norepinephrine (ng/L)", "E": "Epinephrine (ng/L)"}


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
        "HR": 6, "MAP": 6, "NE": 6, "E": 6, "Anxiety": 4, "Depression": 4, "Pain": 8}
    lines = ["# All 40 pairs, matched by measure, time and arm", "",
             "Both reports give 50 people per arm. Values are mean ± SD. "
             "Observation denotes the intervention group in each study. "
             "The table numbers refer respectively to [Chen, retracted](https://doi.org/10.1155/2022/1853754) "
             "and [Cheng](https://www.wjgnet.com/2307-8960/full/v12/i1/51.htm). "
             "The [source coordinates](measurements.csv) include row and cell numbers.", ""]
    for left, right, heading in [(4, 2, "Physiological measurements"), (2, 1, "Mood"), (5, 3, "Pain")]:
        lines.extend([f"## {heading} · Tables {left} and {right}", "",
                      "|Measure|Time|Group|Breast surgery|Cesarean delivery|",
                      "|---|---|---|---:|---:|"])
        for key, y in b.items():
            if int(y["table"]) != right:
                continue
            x = a[key]
            assert int(x["table"]) == left
            assert x["n"] == y["n"] == "50"
            assert pair(x) == pair(y), key
            label, time, group = key
            lines.append(f"|{LABELS.get(label,label)}|{time}|{group}|{show(x)}|{show(y)}|")
        lines.append("")
    assert sum("±" in s and s.startswith("|") for s in lines) == 40
    for paper in [a, b]:
        values = [paper["MAP", t, "Control"]["mean"] for t in ("day before", "during", "end")]
        assert values == ["15.83", "15.03", "13.25"]
    print("Surgery    40/40 matching pairs. Control MAP in kPa:", " -> ".join(values))
    ta, tb = tests[BREAST], tests[CS]
    assert len(tb) == 8 and len(ta) == 12
    lines.extend(["## Test statistics and printed probabilities", "",
                  "Zero is a printed label. It does not mean that the probability is exactly zero.", "",
                  "|Measure|Time|Test|Breast|Cesarean|Breast P|Cesarean P|", "|---|---|---|---:|---:|---:|---:|"])
    for key, y in tb.items():
        x = ta[key]
        for column in ("value", "p_printed"):
            assert Decimal(x[column]) == Decimal(y[column]), (key, column)
        lines.append(f"|{key[0]}|{key[1]}|{key[2]}|{x['value']}|{y['value']}|{x['p_printed']}|{y['p_printed']}|")
    print("Surgery    8/8 test statistics and 8/8 printed probabilities agree numerically.")
    lines.extend(["", "[Interpretation, limitations and sources](README.md)", ""])
    return "\n".join(lines)


def ages():
    # Cheng Results, baseline paragraph. Use the most favorable rounding endpoints.
    # The bound even allows the stated maximum to have rounded up by half a year.
    for arm, maximum, mean, sd in (("Control",45,32.21,1.21), ("Observation",42,31.30,1.30)):
        minimum_cost = (maximum - .5 - (mean + .005))**2
        budget = 49 * (sd + .005)**2
        assert minimum_cost > 50 * (sd + .005)**2 > budget
        print(f"Age        {arm}: oldest alone >= {minimum_cost:.2f}, all 50 <= {budget:.2f} squared years.")


def cervical(data, tests):
    a, b = data[BREAST], data[CERV]
    assert len(tests[CERV]) == 8 and set(b) <= set(a)
    assert {r["n"] for r in b.values()} == {"57"}
    assert all(pair(a[k])[1] == pair(b[k])[1] for k in b)
    diff = {k: pair(b[k])[0] - pair(a[k])[0] for k in b if pair(a[k]) != pair(b[k])}
    assert diff == {("Anxiety", "before care", arm): -1 for arm in ("Control","Observation")}
    print("Cervical   16/16 SDs and 14/16 means match. Both baseline anxiety means differ by 1.")
    for domain in MOOD:
        ts = []
        for report in (BREAST, CERV):
            x, y = [data[report][domain, "after care", g] for g in ("Control", "Observation")]
            n = int(x["n"])
            assert n == int(y["n"]) == (50 if report == BREAST else 57)
            t = (float(x["mean"])-float(y["mean"])) * sqrt(n/(float(x["sd"])**2+float(y["sd"])**2))
            published = tests[report][domain, "after care", "t"]
            assert round(t, 3) == float(published["value"])
            ts.append(t)
        assert abs(ts[1]/ts[0] - sqrt(57/50)) < 1e-12
        # If the reported statistic has a Student t reference distribution with
        # df >= 56, its fourth moment is bounded by that for 56 df. Markov's
        # inequality on T^4 gives a conservative bound on the two-sided tail.
        threshold = abs(float(published["value"])) - .0005
        bound = 3*56**2 / ((56-2)*(56-4)*threshold**4)
        assert bound < .001
        if domain != "Anger":
            assert float(published["p_printed"]) - .0005 > bound
        print(f"Cervical   {domain}: t(50 per arm) {ts[0]:.3f}, t(57 per arm) {ts[1]:.3f}, "
              f"printed P {published['p_printed']}, ordinary independent-test P < .001.")


def main():
    data = read("measurements.csv", ("measure","time","arm"))
    tests = read("tests.csv", ("measure","time","statistic"))
    display = aligned(data, tests)
    ages()
    cervical(data, tests)
    if sys.argv[1:] == ["--print-table"]:
        sys.stdout.write(display)
    else:
        assert display == (HERE/"comparison.md").read_text(encoding="utf-8"), "Stale comparison.md"


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please enable assertions.")
    main()
