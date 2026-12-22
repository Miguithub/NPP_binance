"""Immediate NPP(1,1) on reported industry shares. No live API or credentials required."""
from pathlib import Path
from statistics import median, fmean
from itertools import combinations
import argparse
import csv
import hashlib
import math
import os

HERE = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
INDUSTRIES = ("aircraft", "cars", "handsets", "pc", "smartphones")
ALIAS = {"Skoda": "Škoda", "Mercedes-Benz": "Mercedes", "DS Automobiles": "DS",
         "OPPO": "Oppo", "Huawei Technologies": "Huawei", "Sony Mobile Communications": "Sony Mobile"}
POOL = {2007: "Apple", 2008: "Apple", 2009: "Apple", 2012: "Sony Mobile"}
SHOCKS = (0, .05, .10, .20)


def dump(directory, name, rows):
    with (directory / (name + ".csv")).open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k: f"{v:.12g}" if isinstance(v, float) else v for k, v in row.items()})


def read_data(path):
    data = {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            m, year = r["market"], int(r["year"])
            name = ALIAS.get(r["label"], r["label"])
            total, value = float(r["total"]), float(r["value"])
            other = float(r["reported_other"]) / total if r["reported_other"] else None
            totals, residual, shares = data.setdefault((m, year), (total, other, {}))
            if (total, other) != (totals, residual) or not 0 < value < total or name in shares:
                raise ValueError((m, year, name))
            shares[name] = value / total
    if set(m for m, _ in data) != set(INDUSTRIES):
        raise ValueError("Unexpected market labels")
    return data


def score(q, g):
    if q == 1:
        return math.inf
    return 0.0 if q == 0 else g / -math.log(q)


def effective(weights):
    return sum(weights) ** 2 / sum(x*x for x in weights)


def concordance(model, truth):
    points = []
    for i, j in combinations(sorted(truth), 2):
        if truth[i] == truth[j]:
            continue
        v = (model[i]-model[j]) * (truth[i]-truth[j])
        points.append(1 if v > 0 else 0 if v < 0 else .5)
    return fmean(points) if points else None


def bounds(q, hidden):
    # Unassigned reported mass can fragment, or constitute a single outside seller.
    u = max(0., 1-sum(q.values()))
    base = sum(v*v for v in q.values())
    scale = 1-hidden
    # Unmeasured volume may also accrue to the largest observed participant.
    return (scale**2*base,
            scale**2*(base+u*u)+2*hidden*scale*max(max(q.values()), u)+hidden**2)


def boundary_cases():
    for label, q, g in [
            ("monopoly_limit", [1.], [1.]),
            ("balanced_duopoly", [.5, .5], [.5, .5]),
            ("asymmetric_duopoly", [.85, .15], [.85, .15]),
            ("reversing_duopoly", [.85, .15], [.01, .99]),
            ("dominant_firm_fringe", [.85]+[.01]*15, [.85]+[.01]*15),
            ("three_firm_same_hhi_as_balanced_pair", [2/3, 1/6, 1/6], [2/3, 1/6, 1/6]),
            ("balanced_oligopoly", [.2]*5, [.2]*5),
            ("fragmented", [.01]*100, [.01]*100)]:
        eta = [score(x,y) for x,y in zip(q,g)]
        yield dict(case=label, n=len(q), top_share=max(q), hhi=sum(x*x for x in q),
                   effective_shares=effective(q), max_eta=max(eta) if len(q)>1 else "positive_limit",
                   effective_eta=effective(eta) if len(q)>1 else 1.0,
                   eta_selects_share_leader=q[eta.index(max(eta))]==max(q))


def main(source, out):
    out.mkdir(parents=True, exist_ok=True)
    raw = read_data(source)
    accepted, audit, state, scenarios, ranks, forecast, summary = {}, [], [], [], [], [], []
    for (m, year), (_, other, observed) in sorted(raw.items()):
        q = observed.copy()
        gap = sum(q.values()) + other - 1 if other is not None else None
        action = "as_reported"
        if m == "handsets" and year in POOL:
            del q[POOL[year]]
            action = "pool_one_label"
        adjusted_gap = sum(q.values()) + other - 1 if other is not None else None
        valid = sum(q.values()) <= 1+1e-10 and (other is None or abs(adjusted_gap) <= .005)
        audit.append(dict(market=m, year=year, input_labels=len(observed),
                          raw_gap=gap, gap_after_pooling=adjusted_gap,
                          action=action if valid else "exclude_accounting_gap", accepted=valid))
        if not valid:
            continue
        accepted[m,year] = q
        coverage = sum(q.values())
        u = max(0.,1-coverage)
        assert abs(sum(q.values()) + u - 1)<1e-10
        lo, hi = bounds(q,0.)
        state.append(dict(market=m,year=year,named=len(q),named_share=coverage,
                          unidentified_share=u,top_named=max(q.values()),
                          top2_named=sum(sorted(q.values(),reverse=True)[:2]),
                          hhi_lower=lo,hhi_upper=hi,
                          entropy_floor=-sum(v*math.log(v) for v in [*q.values(),u] if v>0),
                          effective_low=1/hi,effective_high=1/lo))
        for missing in SHOCKS:
            low,high = bounds(q,missing)
            assert 0 <= low <= high <= 1+1e-10
            scenarios.append(dict(market=m,year=year,assumed_hidden_share=missing,
                                  named_share_floor=(1-missing)*coverage,hhi_lower=low,hhi_upper=high))

    for (m,t), q in sorted(accepted.items()):
        g = accepted.get((m,t-1))
        if not g:
            continue
        common = sorted(g.keys() & q.keys())
        if len(common)<2:
            continue
        # Remaining lagged capacity and present sales form an unranked outside class.
        eta = {i:score(q[i],g[i]) for i in common}
        support = sum(q[i] for i in common)
        leader = max(eta,key=eta.get)
        ranks.append(dict(market=m, year=t, matched=len(common), current_mass=support,
                          lag_mass=sum(g[i] for i in common), max_eta=eta[leader],
                          same_leader=q[leader]==max(q[i] for i in common),
                          effective_eta=effective(eta.values()),
                          effective_share=effective([q[i] for i in common]),
                          pair_agreement=concordance(eta,{i:q[i] for i in common})))
        future = accepted.get((m,t+1))
        if not future:
            continue
        names = sorted(set(common) & future.keys())
        if len(names)<2:
            continue
        truth = {k:future[k] for k in names}
        if len(set(truth.values()))<2:
            continue
        blend = {i:(q[i]+g[i])/2 for i in names}
        mass = min(sum(v[i] for i in names) for v in (q,g,future))
        forecast.append(dict(market=m,year=t,target=t+1,matched=len(names),min_mass=mass,
                             eta=concordance(eta,truth),share=concordance(q,truth),
                             lag=concordance(g,truth),blend=concordance(blend,truth)))
    movement = []
    for item in forecast:
        m, end = item["market"], item["target"]
        prev, mid, now = [accepted[m,j] for j in range(end-2,end+1)]
        ids = sorted(prev.keys() & mid.keys() & now.keys())
        ns = [effective([v[i] for i in ids]) for v in [prev,mid,now]]
        ne = [effective([score(v[i],g[i]) for i in ids]) for v,g in [(mid,prev),(now,mid)]]
        change, shift = ns[2]-ns[1], ne[1]-ne[0]
        movement.append(dict(market=m,year=end,names=len(ids),min_mass=item["min_mass"],
                             change_share=change,change_eta=shift,
                             same_direction=int(change*shift>0),
                             lag_same_direction=int(change*(ns[1]-ns[0])>0)))
    sensitivity=[]
    for m in INDUSTRIES:
        a = [r for r in state if r["market"]==m]
        b = [r for r in ranks if r["market"]==m]
        c = [r for r in forecast if r["market"]==m]
        moves = [r for r in movement if r["market"]==m]
        holdout = c[-math.ceil(len(c)/3):]
        for r in c:
            r["late"] = r in holdout
        summary.append(dict(market=m,first_year=a[0]["year"],last_year=a[-1]["year"],years=len(a),
                            median_named_share=median(r["named_share"] for r in a),
                            years_ge_70pct=sum(r["named_share"]>=.70 for r in a),
                            years_ge_80pct=sum(r["named_share"]>=.80 for r in a),
                            median_hhi_lower=median(r["hhi_lower"] for r in a),
                            median_hhi_upper=median(r["hhi_upper"] for r in a),
                            rank_years=len(b),agreement=fmean(r["pair_agreement"] for r in b),
                            leader_conflicts=sum(not r["same_leader"] for r in b),
                            median_matched_share=median(r["current_mass"] for r in b),
                            median_effective_share=median(r["effective_share"] for r in b),
                            median_effective_eta=median(r["effective_eta"] for r in b),
                            changes=len(moves),coincident_changes=sum(r["same_direction"] for r in moves),
                            lag_coincident_changes=sum(r["lag_same_direction"] for r in moves),
                            late_years=len(holdout),first_late_target=holdout[0]["target"],
                            **{"late_"+key:fmean(r[key] for r in holdout) for key in ("eta","share","lag","blend")}))
        for cutoff in (0., .5, .6, .7, .8, .9):
            for period, seq in (("all",c),("late",holdout)):
                keep=[r for r in seq if r["min_mass"]>=cutoff]
                sensitivity.append(dict(market=m,min_mass=cutoff,period=period,years=len(keep),
                                        **{key:fmean(r[key] for r in keep) if keep else None
                                           for key in ("eta","share","lag","blend")}))
    for name,rows in (("audit",audit),("state",state),("hidden_mass",scenarios),("matched",ranks),
                      ("forward",forecast),("movement",movement),("coverage_tests",sensitivity),("summary",summary),
                      ("calibration",list(boundary_cases()))):
        dump(out,name,rows)
    print("Input digest", hashlib.sha256(source.read_bytes()).hexdigest())
    print(f"Accepted {len(accepted)} of {len(raw)} annual panels. Matched {len(ranks)} transitions.")
    for r in summary:
        print("{market:<13} coverage {median_named_share:6.1%} | final {late_years:2} targets | "
              "eta {late_eta:6.1%}, share {late_share:6.1%}, blend {late_blend:6.1%}".format(**r))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,default=Path(os.getenv("NPP_HOME","."))/"industry"/"observations.csv")
    p.add_argument("--output",type=Path,default=HERE/"results")
    args = p.parse_args()
    main(args.input,args.output)
