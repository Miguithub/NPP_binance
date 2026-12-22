"""Normalize the historical spot exports using the actual daily open, never a file index."""
from pathlib import Path
import argparse, os
import pandas as pd


def prepare(source, output):
    fields = ["open_time", "open", "high", "low", "close", "volume", "quote_volume", "trades", "taker_buy_quote"]
    dates = pd.date_range("2024-10-01","2024-10-31")
    chunks = []
    for path in sorted(source.glob("*USDT-1d-2024-10.parquet")):
        f = pd.read_parquet(path, columns=fields)
        if pd.api.types.is_numeric_dtype(f.open_time):
            raise ValueError("Normalize open_time to a timestamp before importing.")
        f["time"] = pd.to_datetime(f.open_time,utc=True).dt.tz_localize(None).astype("datetime64[ns]")
        f["asset"] = path.name.removesuffix("USDT-1d-2024-10.parquet")
        f = f[["time","asset",*fields[1:]]].sort_values("time")
        assert pd.DatetimeIndex(f.time).equals(dates) and f.notna().all().all(), path.name
        assert f.volume.gt(0).all() and f.quote_volume.gt(0).all()
        chunks.append(f)
    result = pd.concat(chunks,ignore_index=True).sort_values(["time","asset"])
    assert len(result) == 41*31 and not result.duplicated(["time","asset"]).any()
    output.parent.mkdir(parents=True,exist_ok=True)
    result.to_parquet(output,index=False,compression="zstd")
    print(f"Validated {result.asset.nunique()} pairs and {len(result)} daily candles.")


if __name__=="__main__":
    root = Path(os.environ.get("NPP_HOME",".")).expanduser()
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--source",type=Path,default=root/"october_source")
    cli.add_argument("--output",type=Path,default=root/"october_candles.parquet")
    a=cli.parse_args()
    prepare(a.source,a.output)
