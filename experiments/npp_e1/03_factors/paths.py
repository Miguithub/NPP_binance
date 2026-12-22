"""Exploratory scale check. Apply a single elasticity after aggregating each child."""
from pathlib import Path
import os
import numpy as np
import pandas as pd

HERE=Path(__file__).resolve().parent
HOME=Path(os.environ.get("NPP_HOME",HERE.parent/"private"))
OUT=HERE/"results"
OUT.mkdir(exist_ok=True)

venue=pd.read_parquet(HOME/"october_panel.parquet")
venue=venue[venue.source.eq("observed")]
y=venue.pivot(index="time",columns="asset",values="y").fillna(0.)
t=venue.pivot(index="time",columns="asset",values="turnover").fillna(0.)
y.index=t.index=pd.to_datetime(y.index).astype("datetime64[ns]")
fx=pd.read_parquet(HOME/"series/USDT.parquet").set_index("time").close
fx.index=pd.to_datetime(fx.index)
y=y.mul(fx.reindex(y.index),axis=0)
t=t.mul(fx.reindex(t.index),axis=0)
assert y.notna().all().all() and t.notna().all().all()

out=[]
record=[]
core="BTC ETH SOL BNB XRP DOGE ADA LTC".split()
def norm(x):
    return x.div(x.sum(axis=1),axis=0)
def tv(x):
    return .5*x.diff().abs().sum(axis=1,min_count=1)
def run(period,proxy,a,v,a2,v2):
    assert a.index.equals(a2.index) and len(a)>35
    # A child must have positive current and previous mean exposure. Report the retained mass.
    hist=a.shift(1).rolling(28).mean()
    known=(hist>0)&(a>0)
    retained=a.where(known,0.).sum(axis=1)/a.sum(axis=1)
    keep=retained.ge(.9)&known.BTC
    if proxy=="internal":
        keep &= known.all(axis=1)
    a=a.where(known)
    v=v.where(known)
    q1=norm(a)
    # Refresh the first leg of the second simplex to keep the identity exact.
    a2=a2.copy()
    v2=v2.copy()
    a2.iloc[:,0]=a.sum(axis=1,min_count=1)
    v2.iloc[:,0]=v.sum(axis=1,min_count=1)
    # Aggregation first. Sum the prior capacities belonging to today's covered universe.
    h2=a2.shift(1).rolling(28).mean()
    h2.iloc[:,0]=hist.where(known).sum(axis=1,min_count=1)
    q2=norm(a2)
    valid=keep & h2.notna().all(axis=1)
    leader=(v2.iloc[:,0]>v2.iloc[:,1])
    flip=(leader!=leader.shift())&valid&valid.shift(1,fill_value=False)
    iq1,iq2=-np.log(q1),-np.log(q2)
    for alpha in (.125,.25,.5,1.):
        g1=norm(hist.where(known).pow(alpha))
        g2=norm(h2.pow(alpha))
        eta1,eta2=g1/iq1,g2/iq2
        rank1=eta1.rank(axis=1,pct=True)
        rankT=v.rank(axis=1,pct=True)
        leader_hit=((eta2.iloc[:,0]>eta2.iloc[:,1])==leader).astype(float)
        eq_hit=((q2.iloc[:,0]>q2.iloc[:,1])==leader).astype(float)
        estimate=np.exp(-g1.BTC/eta1.BTC-g2.iloc[:,0]/eta2.iloc[:,0])
        err=(estimate-a.BTC/a2.sum(axis=1)).abs()[valid].max()
        assert np.isfinite(err) and err<1e-12
        consecutive=valid&valid.shift(1,fill_value=False)
        diff=lambda x:x.fillna(0.).diff().abs().sum(axis=1)[consecutive].mean()/2
        out.append(dict(window=period,proxy=proxy,power=alpha,dates=valid.sum(),
            start=valid[valid].index.min().date(),end=valid[valid].index.max().date(),
            min_retained=retained[valid].min(),max_identity_error=err,
            G1_tv=diff(g1),G2_tv=diff(g2),G2_mean_abs_departure=(g2.iloc[:,0]-.5).abs()[valid].mean(),
            inner_rho=rank1[valid].corrwith(rankT[valid],axis=1).mean(),
            inner_move=rank1.diff(7)[valid.rolling(8).sum()==8].corrwith(rankT.diff(7)[valid.rolling(8).sum()==8],axis=1).mean(),
            upper_leader_accuracy=leader_hit[valid].mean(),share_accuracy=eq_hit[valid].mean(),
            crypto_leads=leader[valid].mean(),switches=flip.sum(),
            switch_accuracy=leader_hit[flip].mean(),share_switch_accuracy=eq_hit[flip].mean()))
        if alpha==.125:
            record.append(pd.DataFrame({"time":q1.index,"window":period,"proxy":proxy,
                "q1":q1.BTC,"G1":g1.BTC,"eta1":eta1.BTC,
                "q2":q2.iloc[:,0],"G2":g2.iloc[:,0],"eta2":eta2.iloc[:,0],
                "leaf_root":estimate})[valid])

# Recompute both internal branches as single economic totals before the power.
for period,lo,hi in [("pre_gap","2023-06-01","2024-09-30"),("post_gap","2024-11-01","2026-06-30")]:
    a,v=y.loc[lo:hi],t.loc[lo:hi]
    def two(x):
        return pd.DataFrame(dict(eight=x[core].sum(axis=1),rest=x.drop(columns=core).sum(axis=1)))
    run(period,"internal",a[core],v[core],two(a),two(v))

# Same observed US session labels for each external comparison, without overlapping exposure sums.
b=pd.read_parquet(HOME/"market_B.parquet").set_index("time")
ag=pd.read_csv(HOME/"silver.csv",parse_dates=["time"]).set_index("time")
ex=pd.DataFrame({k:b["p"+k]*b["b"+k] for k in ("GLD","XLK","QQQ","BIL")})
ex["SLV"]=ag.close*ag.volume
ex=ex.loc[ex.index.intersection(y.index)]
assert len(ex)==249 and ex.notna().all().all()
for k in ex:
    def side(x):
        return pd.DataFrame({"crypto":x.loc[ex.index].sum(axis=1),"external":ex[k]})
    run("common_sessions",k,y.loc[ex.index],t.loc[ex.index],side(y),side(t))
results=pd.DataFrame(out)
results.to_csv(OUT/"node_first.csv",index=False)
pd.concat(record).to_csv(OUT/"btc_node_first.csv",index=False)
print(results[results.power.eq(.125)][["window","proxy","dates","G2_tv","inner_rho","upper_leader_accuracy","switches","switch_accuracy"]].round(4).to_string(index=False))

# Keep the October evaluation separate. Rank the same 41 observed names under both y scenarios.
bars=pd.read_parquet(HOME/"october_candles.parquet")
truth=bars.pivot(index="time",columns="asset",values="quote_volume")
def top10(x):
    return x.rank(axis=1,ascending=False,method="first")<=10
tests=[]
for method in ("yahoo","observed_core"):
    name="october_panel" if method=="yahoo" else "october_observed_core"
    f=pd.read_parquet(HOME/(name+".parquet"))
    z=f.pivot(index="time",columns="asset",values="y").fillna(0.)
    prior=z.shift(1).rolling(28).mean().pow(.125).reindex(truth.index)
    share=norm(z.reindex(truth.index))
    eta=(norm(prior.where(share.gt(0)))/(-np.log(share.where(share>0)))).where(share>0,0.)
    for kind,x in [("share",share),("eta",eta)]:
        s=x[truth.columns]
        assert s.notna().all().all()
        tests.append(dict(method=method,score=kind,days=len(truth),assets=s.shape[1],
           rho=s.rank(axis=1).corrwith(truth.rank(axis=1),axis=1).mean(),
           top10_recall=(top10(s)&top10(truth)).sum(axis=1).mean()/10,
           zero_weight_asset_days=int(s.eq(0).sum().sum()),
           median_btc_rank=s.rank(ascending=False,axis=1).BTC.median()))
pd.DataFrame(tests).to_csv(OUT/"october_ranking.csv",index=False)
