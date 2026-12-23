"""Reproduce the Figure 2 calculation and controlled substitutions. No network."""

import csv
from math import exp, fsum, log, sqrt
from pathlib import Path
from statistics import NormalDist

HERE = Path(__file__).resolve().parent
Z = NormalDist().inv_cdf(0.975)


def load(name):
    result = {}
    weights = {}
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            key = row["study"]
            assert key not in result
            result[key] = tuple(int(row[k]) for k in ("events_a", "n_a", "events_b", "n_b"))
            if "pct" in row:
                weights[key] = float(row["pct"])
    return result, weights


def log_risk_ratio(a, n, b, m):
    """Return the crude log risk ratio and the usual independent-arm variance."""
    assert 0 < a <= n and 0 < b <= m
    return log((a / n) / (b / m)), 1 / a - 1 / n + 1 / b - 1 / m


def pool(rows):
    # Inverse-variance pooling on log risk ratios. DerSimonian–Laird estimate of tau².
    values, variances = zip(*(log_risk_ratio(*row) for row in rows.values()), strict=True)

    def mean(w):
        return fsum(k * v for k, v in zip(w, values, strict=True)) / fsum(w)

    w = [1 / v for v in variances]
    fixed = mean(w)
    q = fsum(k * (y - fixed) ** 2 for k, y in zip(w, values, strict=True))
    c = fsum(w) - fsum(k * k for k in w) / fsum(w)
    tau2 = max(0, (q - len(rows) + 1) / c)
    final = [1 / (v + tau2) for v in variances]
    mu = mean(final)
    rr = tuple(exp(mu + z / sqrt(fsum(final))) for z in (0, -Z, Z))
    return rr, q, {key: 100 * k / fsum(final) for key, k in zip(rows, final, strict=True)}


def main():
    paper, weights = load("mortality.csv")
    sources, _ = load("sources.csv")
    assert set(sources) == {"Jung", "Marume", "Nochioka"}
    # Jung Table 1 and Figure 2. Occasional, intermittent, regular, nonuser.
    n = (16085, 11360, 30820, 58265)
    cvd = (330, 179, 309, 1105)
    deaths = (649, 378, 770, 2246)
    assert (sum(deaths[:3]), sum(n[:3]), deaths[3], n[3]) == sources["Jung"]
    assert (6 * cvd[2], n[2], 6 * cvd[3], n[3]) == paper["Jung"]
    review_events, review_n = paper["Jung"][2:]
    source_events, source_n = sources["Jung"][2:]
    assert review_n == source_n == 58265 and review_events - source_events == 4384
    print(
        f"Statins    Nonuser deaths among {review_n:,}: review {review_events:,}, source {source_events:,}."
    )
    # Arithmetic diagnostic only. The cohort used time-varying exposure.
    for factor, interval in [(1, (0.466, 0.599)), (6, (0.503, 0.556))]:
        mu, var = log_risk_ratio(factor * cvd[2], n[2], factor * cvd[3], n[3])
        lo, hi = [exp(mu + z * sqrt(var)) for z in (-Z, Z)]
        assert round(exp(mu), 3) == 0.529
        assert (round(lo, 3), round(hi, 3)) == interval
        print(f"Statins    Event counts x {factor}: RR {exp(mu):.3f} [{lo:.3f}, {hi:.3f}]")
    count = sum(paper["Jung"][::2])
    assert count == 8484 and sum(deaths) == 4043 and count - sum(deaths) == 4441
    print(
        f"Statins    Jung row {count}, matched cohort {sum(deaths)}, discrepancy {count - sum(deaths)}."
    )
    assert tuple(map(sum, zip(*paper.values(), strict=True))) == (2130, 35688, 7187, 63373)
    _, q, pct = pool(paper)
    assert round(q, 2) == 43.08
    assert {k: round(v, 1) for k, v in pct.items()} == weights
    scenarios = [
        ("Printed plot", paper, (0.59990, 0.43253, 0.83205)),
        ("Omit Jung", {k: v for k, v in paper.items() if k != "Jung"}, (0.63231, 0.34862, 1.14682)),
        (
            "Jung matched death counts",
            paper | {"Jung": sources["Jung"]},
            (0.66483, 0.44842, 0.98566),
        ),
        ("Three substitutions", paper | sources, (0.73090, 0.59541, 0.89722)),
    ]
    for label, rows, expected in scenarios:
        rr, _, _ = pool(rows)
        assert tuple(round(x, 5) for x in rr) == expected
        print(f"Statins    {label}: RR {rr[0]:.5f} [{rr[1]:.5f}, {rr[2]:.5f}]")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please enable assertions.")
    main()
