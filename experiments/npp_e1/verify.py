"""Validate the published research outputs or the outputs from all four notebooks."""
import argparse
import csv
import math
from pathlib import Path

root=Path(__file__).resolve().parent

def rows(name):
    with (root/name).open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))

def equivalent(a,b):
    if a==b:
        return True
    try:
        return math.isclose(float(a),float(b),rel_tol=1e-8,abs_tol=1e-10)
    except ValueError:
        return False

def check(condition,message):
    if not condition:
        raise ValueError(message)

def main(replay):
    tables=sorted(p for p in root.glob("0*/**/results/*.csv") if p.is_file())
    check(len(tables)==38,"The release should contain 38 result tables")
    for p in tables:
        data=rows(p)
        check(data and all(None not in r and None not in r.values() for r in data),p)
        if replay:
            other=rows(replay/p.relative_to(root))
            check(len(data)==len(other),p)
            for i,(a,b) in enumerate(zip(data,other),start=2):
                check(a.keys()==b.keys() and all(equivalent(a[k],b[k]) for k in a),f"{p.name} row {i}")
    a={x["method"]:x for x in rows("01_october/results/pseudo_gap_medians.csv")}
    errors=[float(a[k]["btc_share_mae_pp"]) for k in ("eight_only","yahoo_five_matches","observed_core_conditional")]
    check([round(x,2) for x in errors]==[24.80,2.88,1.05],"BTC share error")
    check(all(int(r["months"])==31 for r in a.values()),"Masked months")
    paths=rows("02_assembly/results/path_audit.csv")
    check(max(float(x["max_product_error"]) for x in paths)<1e-12,"Path identity")
    check(len(rows("02_assembly/results/activity.csv"))==13,"Trading comparisons")
    check(len(rows("02_assembly/channels/results/external_rate_control.csv"))==4,"Rate contrasts")
    ids=rows("03_factors/results/identity.csv")
    check(len(ids)==20 and max(float(r[k]) for r in ids for k in ("p1_max_error","p2_max_error"))<3e-16,"Factor identities")
    score=rows("03_factors/results/matched_control.csv")
    mainrow,=[x for x in score if x["window"]=="holdout" and float(x["power"])==.125]
    check(float(mainrow["share"])<float(mainrow["eta"])<float(mainrow["blend"]),"Matched ranking")
    sectors=rows("04_industries/results/summary.csv")
    check(sum(int(r["years"]) for r in sectors)==124,"Market years")
    check(sum(int(r["coincident_changes"]) for r in sectors)==88 and sum(int(r["changes"]) for r in sectors)==110,"Industry transitions")
    check(all(float(r["late_eta"])<float(r["late_share"]) for r in sectors),"Forward ranking")
    print("Verified 38 research tables and headline comparisons.")
    if replay:
        print("All replay rows agree with the reference results within tolerance.")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay",type=Path,help="Output root from the four numbered notebooks")
    main(parser.parse_args().replay)
