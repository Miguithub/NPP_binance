"""Frozen E2 taxonomy. The 61-day formation sample ends on 2023-07-31 UTC.
Treat the miscellaneous residual as accounting mass only. No lookups or network IO.
"""
import numpy as np
import pandas as pd
import pyarrow.parquet as pq

# Ex ante economic labels are judgments about the assets' primary uses.
E2_GROUPS = {
    "Money": {
        "Transferable coins": "BTC LTC BCH DOGE PEPE SHIB XVG XMR XEC",
        "Settlement and payment rails": "USDC TUSD BUSD EUR USDP USTC XRP XLM MTL ACH STMX",
    },
    "Infrastructure": {
        "Base networks": "ETH BNB SOL ADA SUI AVAX FTM APT TRX CFX WAVES LUNC ETC EOS NEAR TOMO FLOW LUNA ALGO VET HBAR ICP SXP",
        "Scaling and interoperability": "ARB MATIC OP DOT STX ATOM KAVA ACA",
        "Data, computation and identity": "LINK FIL RNDR ID AGIX WLD FET ARPA GRT STORJ KEY OCEAN ANKR MDT AMB",
    },
    "Applications": {
        "Financial services": "LINA COMP INJ FTT DYDX MKR SNX LDO AAVE RDNT CRV UNI MAV 1INCH SRM LQTY CAKE JOE",
        "Games, media and consumer tools": "APE GALA EDU MASK SAND MAGIC AXS MANA GMT OGN CHZ ARKM HOOK OG AGLD HIGH",
    },
}

# Preserve the full denominator and two children in Other at depth three.
E2_SECOND_HUNDRED = frozenset((
    "JASMY NEO ROSE FLOKI ALPHA VGX ZIL COMBO AUCTION IMX QNT FLM TROY RAD SSV STG MINA RUNE EGLD WOO "
    "ONG BEL CELO SUSHI GMX SNM LRC FXS ONE ZEC T TWT THETA PHB PNT ONT KNC ZEN DASH CTSI "
    "MULTI SFP PENDLE TRU UNFI BTS ASTR NKN RAY REN AR QTUM WING WRX GAL OMG DAR RSR DUSK QUICK "
    "ENS KLAY CITY ANT RVN SYN PEOPLE AUDIO POND OOKI HFT FUN CHR ENJ AMP PAXG EPX BNX YFI AKRO "
    "ARK FIDA LEVER C98 CLV PLA MBL ICX BOND IDEX REEF XTZ FORTH CELR HIFI BAND LIT IOTA LOOM ALPINE"
).split())


def taxonomy(assets):
    """Return the fixed tree labels in input order. Unseen names stay in Other."""
    assets = list(assets)
    if len(set(assets)) != len(assets) or "USDT" in assets:
        raise ValueError("Provide unique base tickers excluding USDT.")
    mapping = {symbol: (cat, block, True) for block, cats in E2_GROUPS.items()
               for cat, names in cats.items() for symbol in names.split()}
    if len(mapping) != 100 or len(E2_SECOND_HUNDRED) != 100 or not E2_SECOND_HUNDRED.isdisjoint(mapping):
        raise ValueError("Frozen classification invalid.")
    rows = [(a, *mapping.get(a, ("Other 101-200" if a in E2_SECOND_HUNDRED else "Other remainder",
                                  "Other", False))) for a in assets]
    return pd.DataFrame(rows, columns=["asset", "category", "block", "top100"])


def validate_taxonomy(panel_path):
    """Recompute the fixed groups' membership using only June and July 2023."""
    src = pq.ParquetFile(panel_path)
    names = sorted(c[:-2] for c in src.schema_arrow.names if c.endswith("_y") and c != "USDT_y")
    days = pd.DatetimeIndex(pd.to_datetime(src.read(columns=["bar_start"]).column(0).to_pandas(), utc=True))
    select = (days >= "2023-06-01") & (days < "2023-08-01")
    if not days[select].sort_values().equals(pd.date_range("2023-06-01", "2023-07-31", tz="UTC")):
        raise ValueError("Formation requires 61 distinct UTC days.")
    def matrix(field):
        return src.read(columns=[a + "_" + field for a in names]).to_pandas().to_numpy(float)[select]
    y, turn = matrix("y"), matrix("turnover_usdt_proxy")
    ok = ((matrix("observed") == 1) & (matrix("active_trading") == 1)
          & np.isfinite(y) & np.isfinite(turn) & (y > 0) & (turn > 0))
    out = taxonomy(names)
    out["observed_days"] = ok.sum(axis=0)
    out["formation_y"] = np.where(ok, y, 0).sum(axis=0)
    out = out[out.formation_y > 0].sort_values(["formation_y", "asset"], ascending=[False, True]).reset_index(drop=True)
    out["formation_rank"] = np.arange(1, len(out) + 1)
    out["formation_share"] = out.formation_y / out.formation_y.sum()
    if not out.top100.equals(out.formation_rank <= 100) or set(out.asset.iloc[100:200]) != E2_SECOND_HUNDRED:
        raise ValueError("The formation data no longer match the frozen E2 taxonomy.")
    if out.groupby("category").size().min() < 5 or out.groupby("block").category.nunique().min() < 2:
        raise ValueError("A split fails the minimum sibling requirement.")
    return out
