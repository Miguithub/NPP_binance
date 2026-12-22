"""Render the two sector comparisons from published estimates, using Matplotlib."""
from pathlib import Path
import csv

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
mpl.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "npp", "font.size": 11,
                     "text.color": "#15293e", "ytick.color": "#34485b", "xtick.color": "#34485b"})
def rows(name, flag):
    with (ROOT / "results" / name).open(encoding="utf8", newline="") as f:
        return {r["market"]:r for r in csv.DictReader(f) if r[flag] == "True"}

a = rows("01_replication.csv", "sector")
b = rows("05_tests.csv", "reference")
sectors = dict(XLK="Technology", XLY="Consumer discretionary", XLC="Communication services",
               XLF="Financials", XLI="Industrials", XLE="Energy", XLB="Materials", XLV="Health care",
               XLP="Consumer staples", XLRE="Real estate", XLU="Utilities")
assert a.keys() == sectors.keys() and a.keys() <= b.keys()
ink, teal, orange = "#253f62", "#00766b", "#b94a16"
fig, (left, right) = plt.subplots(1, 2, figsize=(12.5, 6.6), facecolor="white")
fig.subplots_adjust(left=.255, right=.97, top=.802, bottom=.157, wspace=.232)
fig.text(.031, .925, "Crypto activity and fund flows across 11 US equity sectors",
         weight="bold", fontsize=18)
fig.text(.031,.872,"Daily estimates for sector ETFs. Trading volume and net subscriptions measure different decisions.",
         fontsize=12, color="#395067")
for ax in [left, right]:
    ax.set(ylim=(10.5,-.5), yticks=range(11))
    ax.tick_params(length=0, pad=8)
    ax.spines[:].set_visible(False)
    for i in range(0,11,2):
        ax.axhspan(i-.5,i+.5, color="#f0f5f7", zorder=0)
    ax.grid(axis="x", color="#d1dce4",linewidth=.85)
    ax.axvline(0, color="#768a9d", linewidth=1.3)
left.set(yticklabels=[f"{v}   {k}" for k,v in sectors.items()], xlim=(0,.30),
         xticks=[0,.05,.1,.15,.2,.25,.30])
right.set(yticklabels=[], xlim=(-20,45), xticks=[-20,-10,0,10,20,30,40])
left.set_title("Trading volume  ·  Partial correlation", fontsize=12, pad=11, weight="bold")
right.set_title("Fund flows  ·  USD millions per USD 100m", fontsize=12, pad=11, weight="bold")
for j, k in enumerate(sectors):
    x, y = float(a[k]["partial_A"]), float(a[k]["partial_B"])
    left.plot([x,y],[j,j], c="#9bafbb",lw=2.5)
    left.scatter([x],[j],s=62,color=ink,edgecolors="white",lw=.8,zorder=4)
    left.scatter([y],[j],s=64,color=teal,marker="D",edgecolors="white",lw=.8,zorder=5)
    beta, lo, hi = (float(b[k][m]) for m in ("beta","lo95","hi95"))
    color = orange if k=="XLRE" else ink
    right.errorbar(beta,j,xerr=[[beta-lo],[hi-beta]],color=color,fmt="o",capsize=3,ms=6,lw=1.65)
fig.text(.035,.056,"●   Apr 2020 – Jul 2025",color=ink,weight="bold",fontsize=10.5)
fig.text(.243,.056,"◆   Jul 2025 – Dec 2026",color=teal,weight="bold",fontsize=10.5)
fig.text(.501,.056,"Jan – Mar 2026   /   Pointwise 95% intervals",fontsize=10.5)
fig.text(.857,.056,"●   Real estate",color=orange,fontsize=10.5,weight="bold")
fig.savefig(ROOT / "sectors.svg", metadata={"Date": None, "Title": "Sector ETF activity and fund flows"})
