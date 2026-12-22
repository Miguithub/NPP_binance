"""Check the headline estimates against the public tables, with Python's standard library."""
import csv
from math import isclose
from pathlib import Path
from statistics import fmean

HERE = Path(__file__).resolve().parent
NPP = HERE / "multilayer_npp" / "results"
SUB = HERE / "economic_substitution" / "results"


def rows(file, **conditions):
    with file.open(encoding="utf-8-sig", newline="") as handle:
        return [r for r in csv.DictReader(handle) if all(r[k] == str(v) for k, v in conditions.items())]


def check(truth, message):
    if not truth:
        raise ValueError(message)


def saving(full, base):
    return 100 * (1 - full / base)


def check_forecasts():
    path = HERE.parent / "resultados" / "ablacion_10_semillas" / "metricas_globales_por_semilla.csv"
    scores = rows(path)
    models = ["Persistencia", "GAT 100% libre", "GAT + NPP"]
    group = [{r["seed"]: float(r["KL"]) for r in scores if r["Modelo"] == model} for model in models]
    p, g, m = group
    check(len(p) == 10 and p.keys() == g.keys() == m.keys(), "Unpaired GAT training seeds")
    check(all(r["N_test"] == "2016" for r in scores), "Different intraday test split")
    check(all(m[k] < g[k] for k in g), "Unexpected GAT seed result")
    overall, incremental = [saving(fmean(m.values()), fmean(b.values())) for b in (p, g)]
    check((round(overall, 2), round(incremental, 2)) == (31.05, 0.71), "GAT comparison changed")
    print(f"Intraday KL savings vs persistence {overall:.2f}%, vs unrestricted GAT {incremental:.2f}%")

    losses = rows(NPP / "03_losses.csv", setting="primary")
    dates = [r["target"] for r in losses]
    check(len(dates) == 546 and dates == sorted(set(dates)), "Daily target calendar")
    check((dates[0], dates[-1]) == ("2025-01-01", "2026-06-30"), "Daily test window")
    tests = rows(NPP / "03_paired.csv", setting="primary", primary_family=True)
    check(len(tests) == 4, "Incorrect number of daily comparisons")
    mean = lambda model: fmean(float(r[model]) for r in losses)
    for t in tests:
        base = t["baseline"]
        gain = saving(mean("eta"), mean(base))
        check(isclose(gain, float(t["gain_pct"]), abs_tol=1e-9), f"Mismatch for {base}")
        check((float(t["holm_within_four"]) < .05) == (base == "persistence"), "Holm decision changed")
        if base == "components":
            check(float(t["ci_low_pct"]) < 0 < float(t["ci_high_pct"]) < 1, "Interval changed")
        print(f"Daily KL savings vs {base}: {gain:+.3f}%")


def check_competition():
    primary, veto = rows(NPP / "02_primary.csv"), rows(NPP / "04_veto.csv")
    check(len(primary) == len(veto) == 6, "Directional test count")
    check(all(t["reject_holm"] == "False" for t in primary), "External directional test changed")
    check(all(t["direction_pass"] == "False" for t in veto), "Same-venue veto changed")
    trees = rows(NPP / "06_survival.csv")
    check(len(trees) == 3 and all(int(r["tested"]) == 315 and int(r["survivors"]) == 0 for r in trees),
          "Alternative tree search changed")
    print("Reciprocal displacement: 0 of 2 proposed hierarchies, 0 of 315 alternative trees")

    a = rows(SUB / "01_replication.csv")
    b = rows(SUB / "06_replication.csv", method="paired")
    check(len(a) == len(b) == 26 and {r["market"] for r in a} == {r["market"] for r in b}, "Market set")
    check(all(min(float(r["partial_A"]), float(r["partial_B"])) > 0 for r in a), "Activity signs changed")
    check(all(r["negative_both"] == "False" for r in b), "Breadth result changed")
    counts = [int(r["matched"]) for r in rows(SUB / "06_cohorts.csv")]
    check((min(counts), max(counts)) == (364, 448), "Cohort size range")
    print("Trading: 0 of 26 negative in both periods, confirmed on matched Binance cohorts")

    tests = rows(SUB / "05_tests.csv")
    check(len(tests) == 175 and len({r["market"] for r in tests}) == 35, "Flow test count")
    check(all(r["negative_pass"] == "False" for r in tests), "Fund-flow decision changed")
    sectors = {r["market"] for r in a if r["sector"] == "True"}
    consistent = []
    for symbol in sorted(sectors):
        series = [r for r in tests if r["market"] == symbol]
        check({int(r["offset"]) for r in series} == set(range(-2, 3)), "Flow offsets")
        if all(float(r["beta"]) < 0 for r in series):
            consistent.append(symbol)
    check(len(sectors) == 11 and consistent == ["XLRE"], "Sector comparison changed")
    ref, = rows(SUB / "05_tests.csv", market="XLRE", reference=True)
    estimate = [round(float(ref[k]), 2) for k in ("beta", "lo95", "hi95")]
    check(estimate == [-2.75, -7.02, 1.52], "XLRE comparison changed")
    print(f"Flows: 0 of 175 passed. XLRE slope {estimate[0]:.2f}, marginal interval {estimate[1:]}")


def main():
    coverage = rows(HERE / "market_data" / "coverage.csv")
    check(len(coverage) == 38 and sum(int(r["rows"]) for r in coverage) == 129117, "Market coverage")
    baskets = rows(HERE / "market_data" / "sensitivity.csv")
    medians = {r["basket"]: round(float(r["median_btc_root_share"]) * 100, 2) for r in baskets}
    check(medians == {"2014": 41.76, "2017": 32.21, "2020": 31.50}, "Basket comparison")
    check(all(int(r["sessions"]) == 1682 for r in baskets), "Common dates")
    check([len(list(folder.glob("*.csv"))) for folder in (NPP, SUB)] == [33, 29], "Table count")
    check_forecasts()
    check_competition()
    print("Published headline checks passed.")


if __name__ == "__main__":
    main()
