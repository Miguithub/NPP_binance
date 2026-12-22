"""Build a relational copy of the private snapshot and the 29 reference tables."""
from pathlib import Path
import argparse, hashlib, io, json, sqlite3, zipfile
import pandas as pd

base = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--inputs", type=Path, required=True, help="Authorized inputs_daily.zip")
parser.add_argument("--output", type=Path, required=True, help="New local SQLite database")
args = parser.parse_args()
db = args.output
tmp = db.with_suffix(db.suffix + ".partial")
if db.exists() or tmp.exists():
    raise FileExistsError("Choose a new destination or check the partial build.")
con = sqlite3.connect(tmp)
keys = {"access": ["asset"], "routes": ["asset", "quote"]}
audit = []
with zipfile.ZipFile(args.inputs) as z:
    manifest = json.loads(z.read("manifest.json"))
    assert len(manifest) == 8
    for f, expected in sorted(manifest.items()):
        b = z.read(f)
        assert hashlib.sha256(b).hexdigest() == expected
        d = pd.read_parquet(io.BytesIO(b))
        stem = Path(f).stem
        name = "input_" + stem
        k = ["time", *keys.get(stem, [])]
        d["time"] = d.time.dt.strftime("%Y-%m-%d")
        assert not d[k].isna().any().any() and not d.duplicated(k).any()
        d.to_sql(name, con, index=False)
        con.execute(f'create unique index "pk_{stem}" on "{name}" ({", ".join(k)})')
        audit.append([name, len(d), d.time.nunique(), d.time.min(), d.time.max(), ", ".join(k), int(d.isna().sum().sum())])
pd.DataFrame(audit, columns=["name","n_rows","dates","first_date","last_date","key_columns","missing_cells"]).to_sql("coverage", con, index=False)
files = sorted((base / "results").glob("*.csv"))
assert len(files) == 29
for f in files:
    d = pd.read_csv(f, keep_default_na=False, na_values=[""])
    d.to_sql("r" + f.stem, con, index=False)
con.executescript("""
CREATE VIEW sector_results AS
SELECT a.market,
       a.partial_A AS eight_A, a.partial_B AS eight_B,
       b.partial_A AS breadth_A, b.partial_B AS breadth_B,
       a.holm26 AS holm_eight, b.holm AS holm_breadth,
       f.n AS flow_sessions, f.offset AS session_offset,
       f.beta AS flow_usdm_per_100m, f.lo95, f.hi95, f.holm_all AS holm_flows,
       s.negative_all AS negative_at_five_offsets
FROM r01_replication AS a
JOIN r06_replication AS b ON b.market=a.market AND b.method='paired'
JOIN r05_tests AS f ON f.market=a.market AND f.reference=1
JOIN r05_sector_signs AS s ON s.market=a.market
WHERE a.sector=1;
CREATE VIEW sector_daily AS
SELECT time, 'A' AS sample, bBTC,bETH,bLTC,bXRP,bADA,bDOGE,bBNB,bSOL,bXLB,bXLC,bXLE,bXLF,bXLI,bXLK,bXLP,bXLRE,bXLU,bXLV,bXLY
FROM input_market_A
UNION ALL
SELECT time, 'B', bBTC,bETH,bLTC,bXRP,bADA,bDOGE,bBNB,bSOL,bXLB,bXLC,bXLE,bXLF,bXLI,bXLK,bXLP,bXLRE,bXLU,bXLV,bXLY
FROM input_market_B;
""")
assert con.execute("SELECT count(*),count(DISTINCT market) FROM sector_results").fetchone() == (11,11)
assert con.execute("SELECT count(*),count(DISTINCT time) FROM sector_daily").fetchone() == (1682,1682)
assert not pd.read_sql("SELECT * FROM sector_daily", con).isna().any().any()
assert con.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
con.close()
tmp.replace(db)
print("Verified 8 input tables, 29 reference tables, coverage and 2 views.")
