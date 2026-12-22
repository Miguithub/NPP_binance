"""Daily resistance, ranking coherence, and path identities. Local execution only."""
import os
from pathlib import Path
import numpy as np
import pandas as pd
import pyarrow.parquet as pq

HERE = Path(__file__).resolve().parent
HOME = Path(os.environ.get("NPP_HOME", HERE.parent / "private"))
OUT = HERE/"results"
OUT.mkdir(exist_ok=True)
source = pq.ParquetFile(HOME/"062023-062026.parquet")
assets = sorted(c[:-2] for c in source.schema_arrow.names if c.endswith("_y") and c!="USDT_y")
core = "BTC ETH SOL BNB XRP DOGE ADA LTC".split()
ix = [assets.index(i) for i in core]
stamp = pd.DatetimeIndex(source.read(columns=["bar_start"]).column(0).to_pandas()).tz_convert(None)
order = np.argsort(stamp)
dates = stamp[order]
assert dates.equals(pd.date_range("2023-06-01","2026-06-30"))
gap = (dates.year==2024)&(dates.month==10)
def matrix(field):
    cols = [i+"_"+field for i in assets]
    return source.read(columns=cols).to_pandas().to_numpy(float)[order]
Y = matrix("y")
T = matrix("turnover_usdt_proxy")
eligible = (matrix("observed")==1)&(matrix("active_trading")==1)&(Y>0)&(T>0)&~gap[:,None]
def read(field):
    return np.where(eligible,matrix(field),np.nan)
Y,T = [np.where(eligible,x,np.nan) for x in (Y,T)]
C,R,L = [read(k+"_proxy") for k in ("activity_trades","range_rel","illiquidity")]
B,S = [read("taker_"+k+"_usdt_proxy") for k in ("buy","sell")]
V = read("v")
A = np.where((matrix("observed")==1)&~gap[:,None],matrix("active_trading"),np.nan)
def lag(v,n=1):
    return pd.DataFrame(v).shift(n).to_numpy()
def roll(v,n=28,prior=True):
    t = pd.DataFrame(v).rolling(n,min_periods=n).mean()
    return (t.shift(1) if prior else t).to_numpy()
def vstability(v):
    d = np.diff(np.log(v),axis=0,prepend=np.nan)
    out = np.full_like(d,np.nan)
    w = np.lib.stride_tricks.sliding_window_view(d,28,axis=0)
    for i in range(0,len(w),48):
        a=w[i:i+48]
        out[i+27:i+27+len(a)] = np.exp(-np.median(np.abs(a-np.median(a,axis=-1,keepdims=True)),axis=-1))
    return out
def unit(x):
    a=np.nansum(x,axis=1,keepdims=True)
    return np.divide(x,a,out=np.full_like(x,np.nan),where=a>0)
def ew(x):
    # Separate segments keep October out of all observation histories.
    y=np.full_like(x,np.nan)
    for mask in (dates<"2024-10-01",dates>="2024-11-01"):
        y[mask]=pd.DataFrame(x[mask]).ewm(span=28,adjust=False,min_periods=28).mean().to_numpy()
    return y
def ranks(x):
    return pd.DataFrame(x).rank(axis=1,pct=True,method="average").to_numpy()
def rho(x,y):
    k=np.isfinite(x)&np.isfinite(y)
    def center(z):
        a=np.where(k,z,0)
        return (a-a.sum(1,keepdims=True)/np.maximum(k.sum(1,keepdims=True),1))*k
    a,b=center(x),center(y)
    den=np.sqrt((a*a).sum(1)*(b*b).sum(1))
    return np.divide((a*b).sum(1),den,out=np.full(len(a),np.nan),where=den>1e-14)
def tv(u):
    a,b=u,lag(u)
    d=np.nansum(np.abs(np.nan_to_num(a)-np.nan_to_num(b)),axis=1)/2
    d[~(np.isfinite(a).any(1)&np.isfinite(b).any(1))]=np.nan
    return d
def total(a):
    return np.column_stack((a[:,ix].sum(1),np.nansum(np.delete(a,ix,axis=1),axis=1)))
def winner(x):
    return np.argmax(np.nan_to_num(x,nan=-np.inf),axis=1)
def comparison(x,y):
    return (winner(x)==winner(y)).astype(float)
def ci(a):
    a=np.asarray(a)
    if len(a)<28:return (np.nan,np.nan)
    rng=np.random.default_rng(20261222)
    ids=(rng.integers(len(a),size=(999,(len(a)+13)//14,1))+np.arange(14))%len(a)
    return np.quantile(a[ids.reshape(999,-1)[:,:len(a)]].mean(1),[.025,.975])
def avg(x):
    s=x[np.isfinite(x)]
    return s.mean() if len(s) else np.nan

# One endowment at a time. Raw daily formulas use positive denominators.
def factors():
    yield "A_rel", C
    yield "ABS", np.log1p(C)/np.where(R>0,R,np.nan)
    yield "ABS_S", np.log1p(S)/np.where(R>0,R,np.nan)
    yield "RLIQ", np.log1p(C)/(1+np.log1p(L))
    yield "RLIQ_S", np.log1p(S)/(1+np.log1p(L))
    yield "BIL", 2*np.minimum(B,S)/(B+S)
    yield "AST_S", S/np.where(C>0,C,np.nan)
    yield "VSTAB", vstability(V)
    yield "CA", ew(A)
    yield "logC", np.log1p(C)
    yield "C28", roll(C)
    yield "USD28", roll(Y)
    yield "uniform",np.ones_like(C)
    yield "current_y",Y
    # Exploratory single-input strength curves after the first holdout review.
    for power in (.125,.25,.5):
        yield f"Cpow{power}", C**power
        yield f"Y28pow{power}", roll(Y)**power

# Hold the support fixed across specifications. The four-week history rule rejects incomplete windows.
support = eligible & (R>0)&(L>=0)&(C>0)&(B>0)&(S>0)&(V>0)&np.isfinite(roll(Y))
support &= np.isfinite(roll(C)) & (roll(C)>0) & np.isfinite(ew(A)) & np.isfinite(vstability(V))
d = np.nan_to_num(Y).sum(1)
mass = np.where(support,Y,0).sum(1)/np.where(d>0,d,np.nan)
use = np.all(support[:,ix],axis=1)&(mass>=.90)
assert not use[gap].any()
mask = support & use[:,None]
Y0,T0 = [np.where(mask,x,np.nan) for x in (Y,T)]
rows,half,history,checks = [],[],[],[]
trajectory={}
def score(level,key,y,t,c):
    q,g=unit(y),unit(c)
    eta=g/(-np.log(q))
    active = np.isfinite(eta).sum(1)>=2
    assert np.nanmin(eta)>0 and np.allclose(np.nansum(q,1)[active],1)
    ri,rq,rt = ranks(eta),ranks(q),ranks(t)
    changes=lambda x:x-lag(x,7)
    score_now=rho(ri,rt)
    score_move=rho(changes(ri),changes(rt)) if y.shape[1]>2 else np.full(len(y),np.nan)
    reference_move=rho(changes(rq),changes(rt)) if y.shape[1]>2 else np.full(len(y),np.nan)
    # This continuation target never enters selection. Require future support for every included name.
    future=lag(roll(t,7,False),-7)
    known=np.isfinite(future)&np.isfinite(eta)
    fr=ranks(np.where(known,future,np.nan))
    f=rho(ranks(np.where(known,eta,np.nan)),fr)
    baseline=rho(ranks(np.where(known,q,np.nan)),fr)
    turn=tv(g)
    distance=np.nansum(np.abs(g-unit(np.where(np.isfinite(g),1.,np.nan))),axis=1)/2
    leader=comparison(eta,t)
    flip=(winner(t)!=np.roll(winner(t),1))&active&np.r_[False,active[:-1]]
    good7=pd.Series(active).rolling(8).sum().eq(8).to_numpy()
    dev=(dates<"2025-01-01")&active
    hold=(dates>="2025-01-01")&active
    for phase,z in [("development",dev),("holdout",hold)]:
        move=z&good7&np.roll(z,7)
        ft=z&np.isfinite(f)&np.isfinite(baseline)&(dates+pd.Timedelta(days=7)<=pd.Timestamp("2024-12-31" if phase=="development" else "2026-06-30"))
        diff=f[ft]-baseline[ft]
        low,high=ci(diff)
        rows.append(dict(level=level,G=key,sample=phase,days=z.sum(),mean_G_TV=avg(turn[z]),mean_TV_from_uniform=avg(distance[z]),
             mean_rank_rho=avg(score_now[z]),mean_change_correlation=avg(score_move[move]),move_days=np.isfinite(score_move[move]).sum(),
             share_change_correlation=avg(reference_move[move]),leader_hit=avg(leader[z]),leader_changes=int((z&flip).sum()),
             changed_leader_hit=avg(leader[z&flip]),future_days=ft.sum(),future_rho=avg(f[ft]),future_share_rho=avg(baseline[ft]),
             future_gain=avg(diff),lo95=low,hi95=high))
    for start in ("2025-01-01","2025-07-01","2026-01-01"):
        z=hold&(dates>=start)&(dates<pd.Timestamp(start)+pd.DateOffset(months=6))
        half.append(dict(level=level,G=key,start=start,days=z.sum(),mean_G_TV=avg(turn[z]),mean_rank_rho=avg(score_now[z]),
                         move_rho=avg(score_move[z&good7]),leader_hit=avg(leader[z])))
    path_col=assets.index("BTC") if level=="venue" else 0
    return q[:,path_col],g[:,path_col],eta[:,path_col]
for key,raw in factors():
    c=np.where(mask,raw,np.nan)
    assert np.all(np.isfinite(c[mask])&(c[mask]>0)),key
    one=score("venue",key,Y0,T0,c)
    inner=score("eight",key,Y0[:,ix],T0[:,ix],c[:,ix])
    # Sum endowments over covered leaves. Use one equal weight per child for the null.
    upper=total(c) if key!="uniform" else np.where(use[:,None],np.ones((len(use),2)),np.nan)
    outer=score("eight_vs_rest",key,total(Y0),total(T0),upper)
    # Reconstruct via G/eta at each edge. No scalar path index is assumed.
    z=use
    err1=np.abs(np.exp(-one[1][z]/one[2][z])-one[0][z])
    err2=np.abs(np.exp(-inner[1][z]/inner[2][z]-outer[1][z]/outer[2][z])-one[0][z])
    assert max(err1.max(),err2.max())<1e-11
    checks.append(dict(G=key,days=z.sum(),p1_max_error=err1.max(),p2_max_error=err2.max()))
    trajectory[key]=(one,inner,outer)
stats=pd.DataFrame(rows)
stats.to_csv(OUT/"factor_scores.csv",index=False)
pd.DataFrame(half).to_csv(OUT/"half_years.csv",index=False)
pd.DataFrame(checks).to_csv(OUT/"identity.csv",index=False)
dev=stats[stats["sample"]=="development"]
# Require differentiation and coherence before comparing smoothness. The upper split is binary.
def choose(levels):
    s=dev[dev.level.isin(levels)].groupby("G").agg(worst_TV=("mean_G_TV","max"),
         min_dispersion=("mean_TV_from_uniform","min"),min_rho=("mean_rank_rho","min"))
    move=dev[dev.level==levels[0]].set_index("G").mean_change_correlation
    s["move_rho"]=move
    s["exploratory"]=s.index.str.contains("pow")
    s["eligible"]=(s.min_dispersion>=.05)&(s.min_rho>=.80)&(s.move_rho>=.50)&~s.index.isin(["current_y","uniform"])&~s.exploratory
    s=s.sort_values("worst_TV")
    s["p"]=len(levels)
    return s
select=pd.concat([choose(["venue"]),choose(["eight","eight_vs_rest"])])
select.to_csv(OUT/"selection.csv")
winners={}
for p in [1,2]:
    sub=select[(select.p==p)&select.eligible]
    winners[p]=sub.index[0] if len(sub) else "none"
    print("p",p,"selected",winners[p],"eligible",sub.index.tolist())
    if sub.empty:continue
    one,inner,outer=trajectory[winners[p]]
    for node,(q,g,e) in zip(["venue","eight","eight_vs_rest"],[one,inner,outer]):
        if (p==1)!=(node=="venue"):continue
        history.append(pd.DataFrame(dict(time=dates[use],p=p,node=node,G=winners[p],q=q[use],Gr=g[use],eta=e[use])))
if history:pd.concat(history).to_csv(OUT/"btc_history.csv",index=False)
coverage=[]
for name,span in [("development",dates<"2025-01-01"),("holdout",dates>="2025-01-01")]:
    z=use&span
    coverage.append(dict(sample=name,retained=int(z.sum()),calendar=int(span.sum()),min_coverage=np.nanmin(mass[z]),
          median_coverage=np.nanmedian(mass[z]),min_assets=mask[z].sum(1).min(),max_assets=mask[z].sum(1).max()))
pd.DataFrame(coverage).to_csv(OUT/"coverage.csv",index=False)
print(pd.DataFrame(coverage).to_string(index=False))

grid=[]
for p,levels in [(1,["venue"]),(2,["eight","eight_vs_rest"])]:
    for sample in ("development","holdout"):
        subset=stats[(stats["sample"]==sample)&stats.level.isin(levels)]
        for key,g in subset.groupby("G"):
            if key in ("current_y","uniform"): continue
            h=g.loc[g.level==levels[0]].iloc[0]
            for threshold in (.025,.05,.10):
                ok=(g.mean_TV_from_uniform.min()>=threshold and g.mean_rank_rho.min()>=.8 and h.mean_change_correlation>=.5)
                grid.append(dict(p=p,sample=sample,G=key,min_dispersion=threshold,worst_TV=g.mean_G_TV.max(),passes=ok))
grid=pd.DataFrame(grid)
grid.to_csv(OUT/"sensitivity.csv",index=False)
both=grid[grid.passes & grid.min_dispersion.eq(.05)].groupby(["p","G"]).filter(lambda x:len(x)==2)
print("Descriptive survivors in both periods")
print(both[both["sample"].eq("holdout")].sort_values(["p","worst_TV"]).to_string(index=False))

# A matched two-input control separates the effect of smoothing from the ratio.
cur=unit(Y0)
prior=unit(np.where(mask,roll(Y),np.nan))
future=lag(roll(T0,7,False),-7)
known=np.isfinite(future)&np.isfinite(cur)
target=ranks(np.where(known,future,np.nan))
def rank_score(x):
    return rho(ranks(np.where(known,x,np.nan)),target)
blend=rank_score(np.sqrt(cur*prior))
plain=rank_score(cur)
summary=[]
for alpha in (.125,.25,.5,1.):
    eta=unit(prior**alpha)/(-np.log(cur))
    tested=rank_score(eta)
    for window,z in [("development",dates<"2024-12-25"),("holdout",dates>="2025-01-01")]:
        z=z&np.isfinite(tested)&np.isfinite(blend)
        diff=tested[z]-blend[z]
        lo,hi=ci(diff)
        summary.append(dict(power=alpha,window=window,n=int(z.sum()),share=avg(plain[z]),blend=avg(blend[z]),
          eta=avg(tested[z]),eta_minus_blend=avg(diff),lo95=lo,hi95=hi))
    if alpha==.125:
        b=assets.index("BTC")
        pd.DataFrame(dict(time=dates[use],share=cur[use,b],Gr=unit(prior**alpha)[use,b],
          eta=eta[use,b],rank=pd.DataFrame(eta).rank(axis=1,ascending=False).to_numpy()[use,b],
          retained=mass[use])).to_csv(OUT/"btc_exploratory.csv",index=False)
pd.DataFrame(summary).to_csv(OUT/"matched_control.csv",index=False)
