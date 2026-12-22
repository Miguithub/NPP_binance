def quote_features(dates, assets, home):
    """Return prior-month quote breadth and conservative archive age, UTC days x assets.

    Input rows identify Binance spot kline archive objects with a verified
    symbol mapping. A quote counts once per base per complete calendar month.
    No count or age is assigned if the prior month lacks archive support.
    First observation means the end of the first archived month with this
    ticker as base. It is a lower bound on history and may be left-censored.
    """
    from pathlib import Path
    import numpy as np
    import pandas as pd

    idx = pd.DatetimeIndex(pd.to_datetime(dates, utc=True)).tz_localize(None).normalize()
    labels = pd.Index(assets)
    if idx.hasnans or labels.has_duplicates:
        raise ValueError("Dates must be valid and asset labels must be unique.")
    frame = pd.read_parquet(Path(home) / "quote_catalog.parquet", columns=["month", "base", "quote"])
    if frame.isna().any().any() or frame.duplicated(["month", "base", "quote"]).any():
        raise ValueError("Expected a unique, complete row per archived month, base and quote.")
    frame["month"] = pd.PeriodIndex(frame["month"], freq="M")
    months = idx.to_period("M") - 1
    breadth = frame.groupby(["month", "base"], observed=True)["quote"].nunique().unstack()
    Q = breadth.reindex(index=months, columns=labels).to_numpy(dtype=float)
    first = frame.groupby("base", observed=True)["month"].min().reindex(labels)
    end = pd.PeriodIndex(first, freq="M").to_timestamp(how="end").normalize()
    A = (idx.to_numpy(dtype="datetime64[D]")[:, None] - end.to_numpy(dtype="datetime64[D]")[None, :])
    A = A / np.timedelta64(1, "D")
    A[~np.isfinite(Q)] = np.nan
    return Q, A
