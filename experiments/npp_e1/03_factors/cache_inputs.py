"""Build the offline array cache from the original Parquet inputs, one field at a time."""
def build_cache(home):
    import numpy as np
    import pandas as pd
    import pyarrow.parquet as pq
    from zipfile import ZipFile, ZIP_DEFLATED
    from pathlib import Path
    home=Path(home)
    def frame(file,cols):
        src=pq.ParquetFile(home/file)
        return src.read(columns=cols,use_threads=False).to_pandas(use_threads=False)
    with ZipFile(home/"factor_inputs.npz","w",compression=ZIP_DEFLATED,compresslevel=3) as z:
        def put(key,x):
            with z.open(key+".npy","w") as fh:
                np.lib.format.write_array(fh,np.asarray(x),allow_pickle=False)
        src=pq.ParquetFile(home/"062023-062026.parquet")
        names=sorted(c[:-2] for c in src.schema_arrow.names if c.endswith("_y") and c!="USDT_y")
        put("assets",names)
        put("stamp",pd.to_datetime(frame("062023-062026.parquet",["bar_start"]).bar_start,utc=True).dt.tz_localize(None).to_numpy('datetime64[ns]'))
        for key in "y turnover_usdt_proxy observed active_trading activity_trades_proxy range_rel_proxy illiquidity_proxy taker_buy_usdt_proxy taker_sell_usdt_proxy v".split():
            a=src.read(columns=[i+"_"+key for i in names],use_threads=False).to_pandas(use_threads=False)
            put(key,a.to_numpy(float))
            del a
        for name in ("october_panel","october_observed_core"):
            f=frame(name+".parquet",["time","asset","y","turnover","source"])
            f["time"]=pd.to_datetime(f.time)
            if name=="october_panel":
                clean=f.loc[f.source.eq("observed")]
                for k in ("y","turnover"):
                    p=clean.pivot(index="time",columns="asset",values=k).fillna(0.)
                    put("clean_"+k,p.to_numpy(float))
                put("clean_assets",p.columns.to_numpy(str))
                put("clean_dates",p.index.to_numpy('datetime64[ns]'))
            octdata=f[f.time.between("2024-09-03","2024-10-31")].pivot(index="time",columns="asset",values="y").fillna(0.)
            put(name,octdata.to_numpy(float))
            put(name+"_assets",octdata.columns.to_numpy(str))
            put(name+"_dates",octdata.index.to_numpy("datetime64[ns]"))
            del f
        for name,src,cols in [("fx","series/USDT.parquet",["close"]),("market","market_B.parquet",[t+k for k in ["GLD","XLK","QQQ","BIL"] for t in ["p","b"]])]:
            p=frame(src,["time"]+cols).set_index("time")
            put(name,p.to_numpy(float))
            put(name+"_assets",cols)
            put(name+"_dates",p.index.to_numpy("datetime64[ns]"))
        p=frame("october_candles.parquet",["time","asset","quote_volume"]).pivot(index="time",columns="asset",values="quote_volume")
        put("truth",p.to_numpy(float))
        put("truth_assets",p.columns.to_numpy(str))
        put("truth_dates",pd.to_datetime(p.index).to_numpy('datetime64[ns]'))
    return home/"factor_inputs.npz"
