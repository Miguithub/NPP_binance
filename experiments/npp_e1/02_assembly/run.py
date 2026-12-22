"""Build a dated BTC path for each function and measure conditional co-trading."""
from pathlib import Path
import os
import pandas as pd
import numpy as np
from scipy.stats import spearmanr
from statsmodels.stats.multitest import multipletests
import statsmodels.api as sm

HERE = Path(__file__).resolve().parent
HOME = Path(os.environ.get("NPP_HOME", HERE.parent / "private"))
OUT = HERE / "results"
OUT.mkdir(exist_ok=True)
quote = pd.read_parquet(HOME / "series/USDT.parquet").set_index("time").close
quote.index = pd.to_datetime(quote.index)
silver = pd.read_csv(HOME / "silver.csv", parse_dates=["time"]).set_index("time")
blocks = []
for part in "AB":
    df = pd.read_parquet(HOME / f"market_{part}.parquet").set_index("time")
    df.index = pd.to_datetime(df.index).astype("datetime64[ns]")
    frame = pd.DataFrame(index=df.index)
    for ticker in ["GLD","XLK","BIL","SPY","UUP","QQQ"]:
        if "b"+ticker in df:
            frame[ticker] = df["b"+ticker]*df["p"+ticker]
    frame["vix"] = df.vix
    frame["spy_return"] = np.log(df.pSPY).diff()
    frame["block"] = part
    blocks.append(frame)
market = pd.concat(blocks).sort_index()
market["SLV"] = silver.volume * silver.close
assert market.index.is_unique and (silver.volume > 0).all()
tickers = ["GLD","SLV","XLK","QQQ","BIL","UUP"]
months = []
def build(file, label):
    z = pd.read_parquet(HOME / file)
    z["time"] = pd.to_datetime(z.time).dt.tz_localize(None).astype("datetime64[ns]")
    assert not z.duplicated(["time","asset"]).any() and (z.y > 0).all()
    venue = z.groupby("time").y.sum()
    btc = z.loc[z.asset.eq("BTC")].set_index("time").y
    assert venue.index.equals(btc.sort_index().index)
    observed = z.source.eq("observed").groupby(z.time).all()
    out = pd.DataFrame({"BTC":btc, "venue":venue}).mul(quote.reindex(venue.index),axis=0)
    out["observed"] = observed
    out["core8"] = z.loc[z.asset.isin("BTC LTC DOGE ETH XRP BNB ADA SOL".split())].groupby("time").y.sum()*quote
    assert out.notna().all().all()
    joined=out.join(market,how="inner")
    assert (joined.venue > joined.BTC).all()
    audit = []
    paths = []
    for k in tickers:
        f = joined.dropna(subset=[k]).copy()
        f["r1"] = f.BTC/f.venue
        f["r2"] = f.venue/(f.venue+f[k])
        f["btc_root"] = f.BTC/(f.venue+f[k])
        f["path_error"] = (f.r1*f.r2-f.btc_root).abs()
        f["information_error"] = (-np.log(f.r1)-np.log(f.r2)+np.log(f.btc_root)).abs()
        f["root_if_core8"] = f.BTC/(f.core8+f[k])
        f["retained"] = f.core8/f.venue
        assert f.path_error.max()<1e-12 and f.information_error.max()<1e-11
        for period,sub in [("observed",f[f.observed]),("October_scenario",f[~f.observed])]:
            if sub.empty: continue
            if period=="observed" and label!="yahoo": continue
            audit.append(dict(scenario=label if period!="observed" else "none",period=period,proxy=k,
                n=len(sub),first=str(sub.index[0].date()),last=str(sub.index[-1].date()),
                median_btc_in_venue=sub.r1.median(),median_venue_in_root=sub.r2.median(),
                median_btc_in_root=sub.btc_root.median(),median_core8_retained=sub.retained.median(),
                median_core8_bias_pp=100*(sub.root_if_core8-sub.btc_root).median(),
                max_product_error=sub.path_error.max(),max_surprisal_error=sub.information_error.max()))
        f["proxy"] = k
        for mo,sub in f.groupby(f.index.strftime("%Y-%m")):
            if label=="yahoo" or mo=="2024-10":
                months.append(dict(month=mo,proxy=k,n=len(sub),source="observed" if sub.observed.all() else label,
                    btc_in_venue=sub.r1.median(),venue_in_parent=sub.r2.median(),btc_in_parent=sub.btc_root.median()))
        paths.append(f[["proxy","observed","r1","r2","btc_root","path_error"]])
    pd.concat(paths).rename_axis("time").reset_index().to_parquet(HOME/f"btc_paths_{label}.parquet",index=False)
    return joined,audit

df, audit = build("october_panel.parquet","yahoo")
if (HOME/"october_observed_core.parquet").exists():
    _, checks = build("october_observed_core.parquet","observed_core")
    audit.extend(checks)
pd.DataFrame(audit).to_csv(OUT/"path_audit.csv",index=False)
pd.DataFrame(months).to_csv(OUT/"monthly_shares.csv",index=False)

# Controls are common to both series. The parent sum is never a regressor.
df["other"] = df.venue-df.BTC
rows=[]
for k in tickers+["other"]:
    for base in (["BTC"] if k=="other" else ["BTC","venue"]):
        ok = df.observed & df[k].notna()
        group = ((~ok) | (df.block!=df.block.shift())).cumsum()
        def diff(col):
            return np.log(df[col].where(ok)).groupby(group).diff()
        x = pd.DataFrame({"lhs":diff(base),"rhs":diff(k),"spy":diff("SPY"),
                          "abs_ret":df.spy_return.abs(),"lag_vix":np.log(df.vix).groupby(group).shift(1)})
        for l in (1,2,3,4,5):
            for v in ("lhs","rhs"):
                x[f"{v}{l}"]=x[v].groupby(group).shift(l)
        x = x.join(pd.get_dummies(df.index.day_of_week,prefix="dow",drop_first=True,dtype=float).set_axis(df.index))
        x["new_vendor"]=df.block.eq("B").astype(float)
        x = x.dropna()
        y = x.pop("lhs")
        a = x.pop("rhs")
        controls = x.loc[:,x.nunique()>1]
        Z = sm.add_constant(controls)
        ay, ax = [sm.OLS(v,Z).fit().resid for v in (y,a)]
        reg = sm.OLS(y,Z.assign(rival=a)).fit(cov_type="HAC",cov_kwds={"maxlags":10,"use_correction":True})
        beta = reg.params.rival
        lo,hi = reg.conf_int().loc["rival"]
        rows.append(dict(response=base,rival=k,n=len(x),first=str(x.index[0].date()),last=str(x.index[-1].date()),
            partial_rho=ay.corr(ax),beta=beta,lo95=lo,hi95=hi,p_negative=(1-reg.pvalues.rival/2 if beta>=0 else reg.pvalues.rival/2),
            pct_for_10pct=100*np.expm1(beta*np.log(1.1)),negative_share_months=float(
                (pd.Series({s:r.corr(ax.loc[r.index]) for s,r in ay.groupby(ay.index.strftime("%Y-%m")) if len(r)>=10})<0).mean())))
tests=pd.DataFrame(rows)
tests["holm13"]=multipletests(tests.p_negative,method="holm")[1]
tests.to_csv(OUT/"activity.csv",index=False)
# Separate financing comparison. Fully covered quarters only. Neither line is secondary trading.
fund = pd.read_parquet(HOME/"flows.parquet").set_index("time")
net = (fund.btc_usdm+fund.eth_usdm).groupby(fund.index.to_period("Q")).sum()/1000
vc = pd.Series([84.5,89.8,85.8,70.2,73.4,268.9,143.9],index=pd.period_range("2024Q4",periods=7,freq="Q"))
pair=pd.concat([vc.rename("us_vc_deal_value_usd_bn"),net.reindex(vc.index).rename("btc_eth_etf_net_flow_usd_bn")],axis=1)
assert pair.notna().all().all()
def rho(d): return spearmanr(d.iloc[:,0],d.iloc[:,1]).statistic
pd.DataFrame([dict(first=str(pair.index.min()),last=str(pair.index.max()),quarters=len(pair),rho_levels=rho(pair),rho_differences=rho(pair.diff().dropna()),
      leave_one_out_min=min(rho(pair.drop(q)) for q in pair.index),leave_one_out_max=max(rho(pair.drop(q)) for q in pair.index))]).to_csv(OUT/"venture.csv",index=False)
print("Observed venue sessions",int(df.observed.sum()),"scenario sessions",int((~df.observed).sum()))
print(tests[["response","rival","n","partial_rho","holm13"]].round(4).to_string(index=False))
