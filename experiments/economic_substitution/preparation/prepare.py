"""Rebuild eight daily panels from normalized local exports. No provider calls."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import zipfile

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq


COINS = "BTC ETH LTC XRP ADA DOGE BNB SOL".split()
ETF = "SPY EFA EEM GLD DBA DBB DBE BIL IEF TLT LQD HYG UUP".split()
ROUTES = "ETH SOL BNB BTC XRP".split()
END = "2026-12-18"
SHAPES = {
    "access": (28031, 4), "breadth": (1126, 594), "flows": (505, 14),
    "fund_flows": (59, 58), "market_A": (1313, 70), "market_B": (369, 88),
    "routes": (1810, 6), "vendor_deltas": (214, 12),
}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def parquet(path, columns=None):
    table = pq.ParquetFile(path).read(columns=columns, use_threads=False)
    return table.to_pandas(use_threads=False, date_as_object=False)


def indexed(frame, key="time"):
    frame.index = pd.to_datetime(frame.pop(key))
    dates = frame.index
    check(dates.is_unique and dates.is_monotonic_increasing and not dates.hasnans,
          f"Invalid {key} index")
    return frame


def access(series):
    sessions = series["SPY"].loc["2014-09-17":END].index
    for ticker in ["SPY", "EFA", "EEM", "GLD"]:
        usd = series[ticker].loc["2014-09-17":END, "usd"]
        check(usd.index.equals(sessions) and usd.gt(0).all(), ticker)
    rows = []
    for ticker in COINS:
        usd = series[ticker].loc["2014-09-17":END, "usd"]
        check(usd.index.equals(pd.date_range(usd.index[0], END)), ticker)
        check(np.isfinite(usd).all() and usd.gt(0).all(), ticker)
        rows.append(pd.DataFrame(dict(time=usd.index, asset=ticker, usd=usd.values.astype(float),
                                      spy_session=usd.index.isin(sessions))))
    return pd.concat(rows).sort_values(["time", "asset"], ignore_index=True)


def markets(series, csv, crypto):
    dates = series["SPY"].loc["2020-04-13":END].index
    cols = {}
    for ticker in COINS + ETF + ["ETHA", "IBIT"]:
        cols["b" + ticker] = series[ticker].volume
        cols["p" + ticker] = series[ticker].close
    for ticker in ["ES", "NQ"]:
        levels = series[ticker + "_F"]
        contracts = series[ticker + "_F_contratos"].contratos
        check(contracts.index.equals(levels.index[levels.volumen_reportado]), ticker)
        cols["b" + ticker] = contracts.astype(float)
        cols["p" + ticker] = levels.close.astype(float)
    cols["vix"] = series["VIXCLS"].value
    base = pd.DataFrame({k: s.reindex(dates) for k, s in cols.items()}, index=dates)
    first, second = csv("spdr"), csv("replica")
    result = {}
    for name, idx, source in [("A", dates[dates < "2025-07-03"], first),
                              ("B", dates[dates >= "2025-07-03"], second)]:
        x = base.loc[idx]
        if name == "A":
            x = x.drop(columns=["bIBIT", "bETHA", "pIBIT", "pETHA"])
        x = x.join(source.drop(columns=source.columns.intersection(x.columns)))
        optional = ["bES", "bNQ", "bMSTR", "pMSTR", "vix"]
        check(x.drop(columns=optional, errors="ignore").notna().all().all(), name)
        check(x.index.equals(idx) and x.vix.iloc[:-1].notna().all(), name)
        check((x.isna() | (x.gt(0) & np.isfinite(x))).all().all(), name)
        result["market_" + name] = x.reset_index()
    overlap = second.index.intersection(first.index)
    delta = {k[1:]: 100 * (second.loc[overlap, k] / first.loc[overlap, k] - 1)
             for k in first.filter(regex="^b")}
    result["vendor_deltas"] = pd.DataFrame(delta, index=overlap).reset_index()

    fund = csv("etf_flows", None).pivot(index="date", columns="ticker", values="flow_usd") / 1e6
    fund = fund.reindex(dates[(dates >= "2026-01-02") & (dates <= "2026-03-27")])
    fund = fund.join(crypto.loc[fund.index]).join(base[["pSPY", "pBTC", "vix"]])
    result["fund_flows"] = fund.join(csv("ibit")).rename_axis("time").reset_index()
    return result


def holdings(series, gold, crypto):
    dates = series["SPY"].loc["2024-07-22":"2026-07-28"].index
    outside = crypto.loc[crypto.index.difference(series["SPY"].index)]
    check(outside.abs().sum().sum() == 0, "Nonzero off-session crypto flow")
    x = crypto.loc[dates[1:]].rename(columns={"BTC": "btc_usdm", "ETH": "eth_usdm"})
    for ticker in ["GLD", "GLDM"]:
        tonnes = gold.loc[dates, ticker + " Tonnes"]
        change = tonnes.diff().iloc[1:]
        reported = gold.loc[change.index, ticker + " Flow (t)"]
        check(tonnes.gt(0).all() and np.allclose(change, reported, rtol=0, atol=1e-9), ticker)
        x[ticker.lower() + "_tonnes"] = tonnes.loc[x.index]
        x[ticker.lower() + "_change"] = change
    for ticker in ["SPY", "UUP", "IEF", "VIXCLS", "BTC", "ETH", "GLD"]:
        values = series[ticker].loc[dates, "value" if ticker == "VIXCLS" else "adj_close"]
        check(values.gt(0).all(), ticker)
        x[ticker.lower() + "_r"] = np.log(values).diff().iloc[1:]
    check(np.isfinite(x).all().all(), "Incomplete gold or fund observations")
    return x.reset_index()


def routes(candles):
    frames = []
    for coin in ROUTES:
        for quote in ["USDC", "USDT"]:
            for month in range(1, 7):
                path = candles / f"{coin}{quote}-1d-2025-{month:02d}.parquet"
                d = parquet(path)
                lag = (d.index - d.open_time) / pd.Timedelta(days=1)
                check(d.open_time.dt.month.eq(month).all() and lag.eq(2).all(), path)
                check((d.bar_end - d.open_time).eq(pd.Timedelta(days=1)).all(), path)
                check((d.bar_end - d.close_time).eq(pd.Timedelta(microseconds=1)).all(), path)
                frames.append(pd.DataFrame(dict(time=d.open_time, asset=coin, quote=quote,
                    volume=d.volume, trades=d.trades, index_lag_days=lag.astype(int))))
    keys = ["time", "asset", "quote"]
    panel = pd.concat(frames).sort_values(keys, ignore_index=True)
    check(not panel.duplicated(keys).any() and panel[["volume", "trades"]].gt(0).all().all(),
          "Invalid route observations")
    return panel


def breadth(path, panel):
    source = pq.ParquetFile(path)
    names = sorted(c[:-2] for c in source.schema.names if c.endswith("_y"))
    fields = ["_observed", "_active_trading", "_turnover_usdt_proxy"]
    columns = ["bar_start"] + [n + s for n in names for s in fields] + [n + "_v" for n in ROUTES]
    data = indexed(parquet(path, columns).sort_values("bar_start"), "bar_start")
    data.index = pd.to_datetime(data.index, utc=True).tz_localize(None)
    check(data.index.equals(pd.date_range("2023-06-01", "2026-06-30")), "Universe dates")
    verify = panel.query("quote == 'USDT'").pivot(index="time", columns="asset", values="volume")
    verify.index = pd.to_datetime(verify.index, utc=True).tz_localize(None)
    check(verify.index.equals(pd.date_range("2025-01-01", "2025-06-30")), "Candle calendar")
    for coin in ROUTES:
        actual = data.loc[verify.index, coin + "_v"]
        check(np.allclose(verify[coin], actual, rtol=1e-8, atol=1e-6), f"Volume mismatch for {coin}")
    observed, active, value = [data[[n + s for n in names]].set_axis(names, axis=1) for s in fields]
    valid = observed.eq(1) & active.eq(1) & np.isfinite(value) & value.gt(0)
    return value.where(valid).copy().rename_axis("time").reset_index()


def save(panels, output, reference):
    check(panels.keys() == SHAPES.keys(), "Unexpected panel list")
    buffers = {}
    for name, frame in sorted(panels.items()):
        check(frame.shape == SHAPES[name], f"Unexpected {name} dimensions {frame.shape}")
        table = pa.Table.from_pandas(frame, preserve_index=False)
        if name == "access":
            table = table.replace_schema_metadata({
                "source": "Daily Yahoo Finance project Parquets, observations through 2026-12-18",
                "time": "UTC date label", "usd": "Reported USD crypto trading volume",
                "spy_session": "Observed SPY session with same date label, checked against EFA, EEM and GLD",
            })
        buf = io.BytesIO()
        codec = "snappy" if name in {"vendor_deltas", "fund_flows"} else "zstd"
        pq.write_table(table, buf, compression=codec)
        buffers[name + ".parquet"] = buf.getvalue()
    hashes = {k: hashlib.sha256(v).hexdigest() for k, v in buffers.items()}
    if reference:
        with zipfile.ZipFile(reference) as archive:
            original = json.loads(archive.read("manifest.json"))
            check(original.keys() == hashes.keys(), "Reference panel list")
            for name, content in buffers.items():
                old = archive.read(name)
                check(hashlib.sha256(old).hexdigest() == original[name], name)
                pd.testing.assert_frame_equal(parquet(io.BytesIO(content)),
                                              parquet(io.BytesIO(old)), check_exact=True)
            print("All eight tables match the reference exactly.")
    output.mkdir(exist_ok=True, parents=True)
    with zipfile.ZipFile(output / "inputs_daily.zip", "x") as archive:
        for name, content in buffers.items():
            archive.writestr(zipfile.ZipInfo(name), content, zipfile.ZIP_DEFLATED)
        archive.writestr(zipfile.ZipInfo("manifest.json"), json.dumps(hashes, indent=2))
    print("Created", output / "inputs_daily.zip")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ["series", "tables", "candles", "universe", "output", "reference"]:
        parser.add_argument("--" + name, type=Path, required=name != "reference")
    args = parser.parse_args()
    tickers = COINS + ETF + ["ETHA", "IBIT", "VIXCLS", "ES_F", "NQ_F", "ES_F_contratos", "NQ_F_contratos"]
    series = {s: indexed(parquet(args.series / (s + ".parquet"))) for s in tickers}

    def csv(name, key="time"):
        frame = pd.read_csv(args.tables / (name + ".csv"), parse_dates=[key or "date"])
        return indexed(frame, key) if key else frame

    crypto = csv("flows")
    panels = markets(series, csv, crypto)
    panels["access"] = access(series)
    panels["flows"] = holdings(series, csv("gold", "Date"), crypto)
    panels["routes"] = routes(args.candles)
    panels["breadth"] = breadth(args.universe, panels["routes"])
    save(panels, args.output, args.reference)


if __name__ == "__main__":
    main()
