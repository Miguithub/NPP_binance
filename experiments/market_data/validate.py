"""Rebuild the daily panels from SQL and check the recorded market coverage."""
import csv
import sqlite3
from datetime import date
from math import isclose, log
from statistics import median
from urllib.parse import quote

import pyarrow.parquet as pq

import market_data as md


def require(ok, label):
    if not ok:
        raise ValueError(f"Validation failed for {label}")


def export(path, rows):
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def validate(root):
    panels = root / "panels"
    coverage, sensitivity = [], []
    db = md.connection()
    for symbol, group in md.SYMBOLS.items():
        key = md.name(symbol)
        table = pq.read_table(root / "series" / f"{key}.parquet")
        md.register(db, key, table)
        dates = table["time"].to_pylist()
        require(dates == sorted(set(dates)), key)
        require(not any(col.null_count for col in table.columns), key)
        if symbol in md.ETF:
            require(all(abs(x["close"] * x["volume"] - x["usd"]) < 0.011
                        for x in table.to_pylist()), key)
        if symbol in md.FUT:
            aux = key + "_contracts"
            md.register(db, aux, pq.read_table(root / "series" / f"{aux}.parquet"))
        if symbol in md.FRED:
            unit = "native units"
            source = f"https://fred.stlouisfed.org/series/{symbol}"
        else:
            source = f"https://finance.yahoo.com/quote/{quote(symbol, safe='')}/history/"
            unit = ("contracts" if symbol in md.FUT else "price only" if symbol == md.FX
                    else "shares" if symbol in md.ETF else "reported USD")
        coverage.append(dict(group=group, symbol=symbol, series=key, rows=len(dates),
                             start=dates[0], end=dates[-1], measure=unit, source=source))
    md.register(db, "calendar", pq.read_table(panels / "calendar.parquet"))
    db.executescript((panels / "build.sql").read_text(encoding="utf-8"))
    files = sorted(panels.glob("*.parquet"))
    require(len(files) == 14, "panel count")
    for file in files:
        expected = pq.read_table(file)
        actual = md.sql(db, f'SELECT * FROM "{file.stem}" ORDER BY time')
        require(actual.cast(expected.schema).equals(expected), file.name)
    db.close()

    connection = sqlite3.connect((root / "NPP_daily.sqlite").as_uri() + "?mode=ro", uri=True)
    require(connection.execute("PRAGMA integrity_check").fetchone() == ("ok",), "SQLite")
    for (name,) in connection.execute("SELECT name FROM sqlite_master WHERE type IN ('table','view')"):
        n, distinct, span = connection.execute(
            f'SELECT count(*), count(distinct time), julianday(max(time))-julianday(min(time))+1 FROM "{name}"'
        ).fetchone()
        require(n == distinct == span, name)
    connection.close()

    errors = []
    for year, assets in md.BASKETS.items():
        rows = pq.read_table(panels / f"panel_{year}.parquet").to_pylist()
        sessions = pq.read_table(panels / f"npp_{year}_sessions.parquet").to_pylist()
        rolling = pq.read_table(panels / f"npp_{year}_7d.parquet").to_pylist()
        require([r["time"] for r in sessions] == [r["time"] for r in rows if r["us_session"]], year)
        require(len(rolling) == len(rows) - 6, year)
        for i, r in enumerate(rolling):
            require(r["time"] == rows[i + 6]["time"], year)
            for col in ("BTC_usd", "V1_usd", "V2_usd", "V3_usd"):
                require(isclose(r[col], sum(d[col] for d in rows[i:i + 7]), rel_tol=1e-10), col)
        for r in sessions + rolling:
            errors.append(abs(r["BTC_usd"] / r["V3_usd"] - r["q1"] * r["q2"] * r["q3"]))
            require(isclose(r["I_path"], log(r["V3_usd"] / r["BTC_usd"]), abs_tol=1e-10), "path")
            require(isclose(r["H_leaves"], r["H3"] + r["q3"] * (r["H2"] + r["q2"] * r["H1"]),
                            abs_tol=1e-10), "entropy")
        common = [r for r in sessions if r["time"] >= date(2020, 4, 13)]
        cols = ("q1", "q2", "q3", "crypto_root_share", "btc_root_share", "q2_lower_bound")
        sensitivity.append(dict(basket=year, assets=assets, start=common[0]["time"],
                                end=common[-1]["time"], sessions=len(common),
                                **{"median_" + col: median(r[col] for r in common) for col in cols}))
    require(max(errors) < 1e-12, "root share")
    export(root / "coverage.csv", coverage)
    export(root / "sensitivity.csv", sensitivity)
    print(f"Verified {len(coverage)} series, {sum(r['rows'] for r in coverage):,} observations, "
          f"{len(errors):,} nested rows. Maximum share error {max(errors):.3g}.")


if __name__ == "__main__":
    validate(md.settings()[1])
