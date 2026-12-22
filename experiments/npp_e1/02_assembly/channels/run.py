"""Companion channels for the BTC assembly experiment. No network unless --download is set."""
import argparse
import hashlib
import os
from pathlib import Path
from urllib.request import urlopen

import numpy as np
import pandas as pd
from scipy.stats import norm

HERE = Path(__file__).resolve().parent
RAW = "https://raw.githubusercontent.com/"
MM = RAW + "AlienShuffle/CashOptimizer/95899810cf73b82eee8a00f06c5d242f2f3e6c50/"
AAVE = RAW + "AldanJJay/vaxai/6b063a69c05bdb73a668cc0c9c1e6174f52d6de7/data/raw/defillama/"
MORPHO = RAW + "Igluminati/recursive-leverage-defi/c4e84b4700583ce76b49b5ca42c4d1b732d5e3ab/"
SOURCES = {
    "morpho.csv": (MORPHO + "feature_engineering/data/morpho/morpho_supply_rates.csv",
                   "8883aa273a3c0332821a79181784180c97b5fce5c7e83fb12d30b4bc8afc2927"),
    "vmfxx.csv": (MM + "public/MM/VMFXX/VMFXX-rate-history.csv",
                  "f35ff07a873d33adc32be55efb0ad77d922ae0aea80e42ba286dc0ca0fe2501e"),
    "vmfxx_monthly.csv": (MM + "public/EDGAR/VMFXX/EDGAR-VMFXX-reports.csv",
                          "7bebe332607e33d940af8ce4884f906e7c89312960a5b749a441d68e58a882a5"),
    "defi_dai.csv": (AAVE + "aave_v3_dai.csv",
                     "14a7e58738d2698136d552646d26748156235d6e1d5cf1eea1e0be59af88c84e"),
    "defi_usdc.csv": (AAVE + "aave_v3_usdc.csv",
                      "9d4edbe003d69abb9d150c99e602a5cd28616e00433621b9b0c40bc0c68e840d"),
}


def verify_sources(directory, download):
    directory.mkdir(exist_ok=True, parents=True)
    for name, (url, digest) in SOURCES.items():
        path = directory / name
        if not path.exists() and download:
            with urlopen(url, timeout=60) as stream:
                data = stream.read()
        else:
            data = path.read_bytes()
        if hashlib.sha256(data.replace(b"\r\n", b"\n").strip()).hexdigest() != digest:
            raise ValueError(f"Source checksum mismatch for {name}")
        if not path.exists():
            path.write_bytes(data)


def remittances():
    # Country, nominal USD millions. Within-release yearly pairs, EFE citing BCR (see README).
    years = pd.date_range("2022-12-31", periods=4, freq=pd.offsets.YearEnd())
    wallet = np.array([126.72, 82.93, 85.50, 57.67])
    total = np.array([7819.57, 8181.79, 8479.70, 9987.91])
    q = wallet / total
    other = total - wallet
    simplex = np.column_stack([q, 1-q])
    info = -np.log(simplex)
    if not np.allclose(np.exp(-info).sum(axis=1), 1):
        raise ValueError("Remittance shares do not close")
    shares = pd.DataFrame(dict(time=years, wallet_share_pct=100*q, other_share_pct=100*(1-q),
                               entropy_nats=(simplex * info).sum(axis=1),
                               wallet_surprisal_nats=info[:, 0],
                               min_pct_if_unmeasured_10pct=90*q,
                               max_pct_if_unmeasured_10pct=90*q+10))
    eta = simplex[:-1] / info[1:]
    changes = pd.DataFrame(dict(time=years[1:], delta_wallet_usdm=np.diff(wallet),
                                delta_other_usdm=np.diff(other), delta_share_pp=100*np.diff(q),
                                opposite_directions=np.diff(wallet)*np.diff(other) < 0,
                                eta_wallet_lag_weight=eta[:, 0], eta_other_lag_weight=eta[:, 1]))
    return shares, changes


def comparators(data, series):
    # Dates must occur in all three sources. Exclude imputed rates and incomplete market panels.
    mm = pd.read_csv(data / "vmfxx.csv", parse_dates=["asOfDate"]).set_index("asOfDate")
    mm = mm[~mm.source.str.contains("gapFiller", case=False, na=True)]
    mm = (100 * mm.sevenDayYield).rename("mm")
    tb = pd.read_parquet(series / "DGS3MO.parquet", columns=["time","value"]).set_index("time").value
    tb.index = pd.to_datetime(tb.index)
    tb = tb.rename("tb")
    assert tb.index.is_unique and mm.index.is_unique
    return tb, mm


def yields(data, series):
    tb, mm = comparators(data, series)
    raw = pd.read_csv(data / "morpho.csv", parse_dates=["date"])
    panel = raw.pivot(index="date", columns="market_id", values="supply_apy_pct")
    assert panel.shape[1] == 7 and tb.index.is_unique and mm.index.is_unique
    cohorts = {"balanced7": panel.dropna().median(axis=1)}
    oldest = panel.loc[:,panel.iloc[0].notna()].dropna()
    assert oldest.shape[1] == 2
    cohorts["oldest2"] = oldest.median(axis=1)
    cohorts["oldest2_same_dates"] = cohorts["oldest2"].reindex(cohorts["balanced7"].index)
    cohorts["oldest2_prior"] = cohorts["oldest2"].loc[lambda s: s.index < cohorts["balanced7"].index.min()]
    cohorts.update({k[:10]: v.dropna() for k,v in panel.items()})
    output = []
    for name, s in cohorts.items():
        df = pd.concat([s.rename("defi"), tb, mm], axis=1, join="inner").dropna().sort_index()
        assert len(df) >= 80 and df.index.is_unique
        for b in ("tb", "mm"):
            spread = df.defi - df[b]
            # Continuous compounding equivalent for Morpho. This is a convention sensitivity.
            sensitivity = np.log1p(df.defi/100)*100 - df[b]
            output.append(dict(market=name, comparator={"tb":"DGS3MO", "mm":"VMFXX"}[b],
                               first=df.index.min().date(), last=df.index.max().date(), n=len(df),
                               defi_above_pct=100*(spread>0).mean(),
                               log_rate_above_pct=100*(sensitivity>0).mean(),
                               median_spread_pp=spread.median(), p10_pp=spread.quantile(.1),
                               p90_pp=spread.quantile(.9), sign_switches=int((spread.shift()*spread<0).sum())))
    return pd.DataFrame(output)


def pool_table(data, token):
    raw = pd.read_csv(data / f"defi_{token}.csv")
    raw["time"] = pd.to_datetime(raw.timestamp, utc=True, format="mixed").dt.tz_localize(None).dt.normalize()
    assert not raw.time.duplicated().any()
    return raw.set_index("time").sort_index()


def tvl_test(data, series):
    """Seven-day stock response. Scores outside the matched calendar have zero weight."""
    tb, mm = comparators(data, series)
    output = []
    conditional = []
    for token in ("dai", "usdc"):
        table = pool_table(data, token).asfreq("D")
        y = np.log(table.tvl_usd)
        dates = pd.concat([table.apy, tb, mm, y.diff(7).rename("prior"),
                           (y.shift(-7)-y).rename("next")],axis=1,sort=False).dropna().sort_index()
        for b in ("tb", "mm"):
            spread = dates.apy - dates[b]
            x = (spread - spread.mean()).to_numpy()
            ss = x@x
            for period in ("next","prior"):
                r = dates[period].to_numpy()
                beta = x@r / ss
                residual = r-r.mean()-x*beta
                scores = pd.Series(residual*x/ss,index=dates.index).asfreq("D",fill_value=0).to_numpy()
                variance = scores@scores + 2*sum((1-k/15)*(scores[k:]@scores[:-k]) for k in range(1,15))
                se = np.sqrt(variance)
                output.append(dict(pool=token.upper(), benchmark={"tb":"DGS3MO", "mm":"VMFXX"}[b],
                                   window=period, first=dates.index.min().date(), last=dates.index.max().date(),
                                   n=len(r), beta_log_pct_per_pp=100*beta, lower95=100*(beta-1.96*se),
                                   upper95=100*(beta+1.96*se), p_two=2*norm.sf(abs(beta/se)),
                                   spearman=spread.rank().corr(dates[period].rank())))
            # Separate external pricing from the pool's own rate and mean reversion.
            # Month indicators remove common low-frequency shifts.
            months = pd.get_dummies(dates.index.to_period("M"),dtype=float).to_numpy()
            X = np.column_stack([dates[b],dates.apy,dates.prior,months])
            assert np.linalg.matrix_rank(X) == X.shape[1]
            inv = np.linalg.pinv(X)
            r = dates.next.to_numpy()
            coef = inv@r
            scores = pd.Series((r-X@coef)*inv[0],index=dates.index).asfreq("D",fill_value=0).to_numpy()
            se = np.sqrt(scores@scores + 2*sum((1-k/15)*(scores[k:]@scores[:-k]) for k in range(1,15)))
            conditional.append(dict(pool=token.upper(),benchmark={"tb":"DGS3MO","mm":"VMFXX"}[b],
                                    n=len(r),external_log_pct_per_pp=100*coef[0],
                                    lower95=100*(coef[0]-1.96*se), upper95=100*(coef[0]+1.96*se),
                                    own_log_pct_per_pp=100*coef[1],p_two=2*norm.sf(abs(coef[0]/se))))
    def holm(records):
        t = pd.DataFrame(records)
        order = t.p_two.argsort().to_numpy()
        adjusted = np.maximum.accumulate(t.p_two.to_numpy()[order]*np.arange(len(t),0,-1))
        t[f"holm{len(t)}"] = np.minimum(1,adjusted[np.argsort(order)])
        return t
    return holm(output), holm(conditional)


def stocks(data):
    # Exact report dates, consecutive months only. Changes in stocks include valuation effects.
    v = pd.read_csv(data / "vmfxx_monthly.csv", parse_dates=["reportDate"])
    v = v.set_index("reportDate").totalNetAssets.sort_index()
    assert v.index.is_unique and (v>0).all()
    out=[]
    for token in ("dai","usdc"):
        d = pool_table(data, token).tvl_usd
        matched = pd.concat([v.rename("fund"), d.rename("pool")],axis=1,join="inner").dropna().sort_index()
        assert (matched > 0).all().all()
        changes = np.log(matched).diff()
        steps = np.diff(matched.index.to_period("M").asi8)
        diffs = changes.iloc[1:].loc[steps == 1]
        out.append(dict(pool=token.upper(), first=matched.index.min().date(), last=matched.index.max().date(),
                        matched_dates=len(matched), consecutive_changes=len(diffs),
                        opposite_directions=int((diffs.pool*diffs.fund < 0).sum()),
                        pearson_log_change=diffs.pool.corr(diffs.fund),
                        spearman_log_change=diffs.pool.rank().corr(diffs.fund.rank())))
    return pd.DataFrame(out)


def main(home, results=HERE / "results", download=False):
    home, results = Path(home), Path(results)
    results.mkdir(parents=True, exist_ok=True)
    verify_sources(home / "channels", download)
    shares, changes = remittances()
    response, conditional = tvl_test(home / "channels",home / "series")
    tables = {"remittance_shares":shares, "remittance_changes":changes,
              "yield_comparisons":yields(home / "channels",home / "series"),
              "stock_comparisons":stocks(home / "channels"),
              "pool_response":response, "external_rate_control":conditional}
    for key,t in tables.items():
        if t.isna().any().any():
            raise ValueError(f"Undefined results in {key}")
        t.to_csv(results / (key+".csv"),index=False,float_format="%.9g")
    print(shares[["time","wallet_share_pct"]].to_string(index=False))
    print(tables["yield_comparisons"].head(8).to_string(index=False))
    print(tables["stock_comparisons"].to_string(index=False))
    print(tables["pool_response"].to_string(index=False))
    print(conditional.to_string(index=False))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--home",type=Path,default=os.environ.get("NPP_HOME", "."))
    cli.add_argument("--results",type=Path,default=HERE / "results")
    cli.add_argument("--download",action="store_true")
    args = cli.parse_args()
    main(args.home,args.results,args.download)
