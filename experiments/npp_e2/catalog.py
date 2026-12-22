"""Construct the private quote catalog from the archive manifest and pair identity lookup."""
from pathlib import Path
import pandas as pd

def prepare_catalog(plan_file, pair_file, home):
    """Collapse Binance Vision monthly keys and daily fallbacks to distinct quote markets."""
    plan = pd.read_csv(plan_file, dtype=str, keep_default_na=False)
    mapping = pd.read_csv(pair_file, dtype=str, keep_default_na=False)[["symbol","base","quote"]]
    monthly = "data/spot/monthly/klines/" + plan.symbol + "/1d/" + plan.symbol + "-1d-" + plan.month + ".zip"
    daily = "data/spot/daily/klines/" + plan.symbol + "/1d/" + plan.symbol + "-1d-" + plan.month + "-"
    if not ((plan.key == monthly) | ((plan.key.str[:-6] == daily) & plan.key.str[-6:].str.fullmatch(r"\d{2}\.zip"))).all():
        raise ValueError("The catalog contains unexpected archive keys.")
    if plan.key.duplicated().any() or (mapping.symbol != mapping.base + mapping.quote).any():
        raise ValueError("Duplicate keys or inconsistent Binance symbol decomposition.")
    pairs = plan[["month","symbol"]].drop_duplicates().merge(mapping, how="left", validate="many_to_one", on="symbol")
    unmapped = pairs.loc[pairs.base.isna(),"symbol"].unique().tolist()
    if unmapped:
        print(f"Excluded {len(unmapped)} symbols without verified asset identities")
    catalog = pairs.dropna().sort_values(["month","base","quote"]).reset_index(drop=True)
    if catalog.duplicated(["month","base","quote"]).any():
        raise ValueError("Duplicate markets found after quote matching.")
    catalog.to_parquet(Path(home) / "quote_catalog.parquet", compression="zstd", index=False)
    return catalog

