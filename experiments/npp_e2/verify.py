"""Check E2 reference results with the Python standard library."""
import csv,json,math
from pathlib import Path
root=Path(__file__).resolve().parent
def read(name):
    with (root/name).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
def require(cond,what):
    if not cond:raise ValueError(what)
tables=list(root.glob("0*/results/*.csv"))
require(len(tables)==24,"table count")
formation=read("taxonomy.csv")
require(len(formation)==len({r["asset"] for r in formation})==371,"formation roster")
require([int(r["formation_rank"]) for r in formation]==list(range(1,372)),"formation ranks")
require(all((r["top100"]=="True")==(i<100) for i,r in enumerate(formation)),"top 100 membership")
weights=[float(r["formation_y"]) for r in formation]
require(weights==sorted(weights,reverse=True) and min(weights)>0,"activity order")
require(all(math.isclose(w/sum(weights),float(r["formation_share"]),rel_tol=1e-10)
            for w,r in zip(weights,formation)),"formation shares")
require(round(100*sum(weights[:100])/sum(weights),4)==90.9059,"formation coverage")
for f in tables:
    rows=read(f)
    require(rows and all(None not in r and None not in r.values() for r in rows),f.name)
screen=read("01_screen/results/validation.csv")
require(len(screen)==20 and len({(r['p'],r['factors']) for r in screen})==20,'search size')
best=min(screen,key=lambda r:float(r['M2']))
score,=read("02_holdout/results/locked_result.csv")
for k in ['p','q','factors','training_rows','training_days']:
    require(best[k]==score[k],k)
require((score['p'],score['factors'])==('3','CBA'),'lock')
daily=read("02_holdout/results/daily.csv")
require(len(daily)==len(set(r['time'] for r in daily))==146,'test dates')
require(sum(int(r['n']) for r in daily)==11245,'row count')
for k in ['M0','M1','M2','M3','placebo','compact_ic','reversion_ic']:
    require(math.isclose(sum(float(r[k]) for r in daily)/len(daily),float(score[k]),rel_tol=1e-10),k)
gain=100*(1-float(score['M2'])/float(score['M0']))
require(math.isclose(gain,float(score['gain_pct'])) and 0<gain<1 and score['clears_thresholds']=='False','decision')
require(len(read("02_holdout/results/calendar.csv"))==153,'calendar')
m={r['model']:r for r in read("03_beta/results/metrics.csv")}
require(float(m['beta_MLP']['mse'])>float(m['M0']['mse']) and 'VAR_diff' in m,'BTC')
paths=read("04_securities/results/extension_paths.csv")
leaders={}
for row in paths:
    d=leaders.setdefault(row["time"],{})
    for k in ('r1','eta1'):
        if k not in d or float(row[k])>d[k][0]:d[k]=(float(row[k]),row['asset'])
require(len(leaders)==145 and sum(t['r1'][1]!=t['eta1'][1] for t in leaders.values())==37,'roster')
for f in root.glob("0*/*.ipynb"):
    cells=[c for c in json.loads(f.read_text('utf8'))['cells'] if c['cell_type']=='code']
    require(all(c['execution_count']==j for j,c in enumerate(cells,1)),f.name)
    require(any('PASS' in ''.join(o.get('text',[])) for c in cells for o in c['outputs']),f.name)
print("Verified 24 tables, 371 formation ranks, the selection lock, the test decision and both supplementary studies.")
