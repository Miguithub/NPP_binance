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
require(len(tables)==10,"table count")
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
gain=100*(1-float(score['M2'])/float(score['M0']))
require(math.isclose(gain,float(score['gain_pct'])) and 0<gain<1 and score['clears_thresholds']=='False','decision')
m={r['model']:r for r in read("03_beta/results/metrics.csv")}
require(float(m['beta_MLP']['mse'])>float(m['M0']['mse']) and 'VAR_diff' in m,'BTC')
for f in root.glob("0*/*.ipynb"):
    cells=[c for c in json.loads(f.read_text('utf8'))['cells'] if c['cell_type']=='code']
    require(all(c['execution_count']==j for j,c in enumerate(cells,1)),f.name)
    require(any('PASS' in ''.join(o.get('text',[])) for c in cells for o in c['outputs']),f.name)
print("Verified ten aggregate tables, the model lock and the predictive decision.")
