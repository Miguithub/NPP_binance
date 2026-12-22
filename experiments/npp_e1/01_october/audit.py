"""Check the archived simulation and independently re-evaluate the September measurement convention."""
import os
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import pyarrow.parquet as pq


def daily_frame(source, cols):
    f = pd.read_parquet(source, columns=["bar_start", *cols]).set_index("bar_start").sort_index()
    f.index = pd.to_datetime(f.index, utc=True).tz_localize(None).as_unit("ns")
    return f


def audit(home, results):
    history = home/"archived_october.parquet"
    metadata = pq.ParquetFile(history).metadata.metadata
    method = metadata[b"generation_method"].decode()
    assert metadata[b"random_seed"] == b"202410"
    source = home/"062023-062026.parquet"
    cols = ["BTC_y","BTC_yp","ETH_y","BTC_turnover_usdt_proxy","YS"]
    archived = daily_frame(history, cols)
    assert archived.index.equals(pd.date_range("2024-10-01","2024-10-31"))
    merged = daily_frame(source, cols).loc[archived.index]
    assert np.allclose(archived, merged, rtol=1e-10, atol=0, equal_nan=True)
    sep = pd.read_parquet(home/"september_check.parquet")
    names = sorted(sep.asset.unique())
    assert len(names)==12 and len(sep)==360 and not sep.duplicated(["asset","time"]).any()
    assert sorted(sep.time.unique())==list(pd.date_range("2024-09-01","2024-09-30"))
    check = daily_frame(source, [x+s for x in names for s in ("_y", "_turnover_usdt_proxy")])
    table = []
    for name, rows in sep.groupby("asset"):
        observed = check.loc[rows.time]
        y = rows.volume.to_numpy()*rows.close.to_numpy()
        turnover = rows.quote_volume.to_numpy()
        delta = np.max(np.abs(y/observed[name+"_y"].to_numpy()-1))
        delta_t = np.max(np.abs(turnover/observed[name+"_turnover_usdt_proxy"].to_numpy()-1))
        assert max(delta, delta_t)<1e-9
        table.append(dict(asset=name,days=len(rows),max_rel_error_y=delta,max_rel_error_turnover=delta_t))
    results.mkdir(parents=True,exist_ok=True)
    pd.DataFrame(table).to_csv(results/"september_check.csv",index=False)
    print(f"Matched all {len(archived)} simulated days on five fields. Method reported by archive: {method}.")
    print(f"Verified {len(sep)} September candles on both activity measures.")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home",type=Path,default=Path(os.environ.get("NPP_HOME",".")))
    parser.add_argument("--results",type=Path,default=Path(__file__).resolve().parent/"results")
    args = parser.parse_args()
    audit(args.home, args.results)
