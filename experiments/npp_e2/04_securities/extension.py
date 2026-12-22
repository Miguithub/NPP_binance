"""Conditional extension of the fixed June roster. No fit, downloads or forecasts."""
from pathlib import Path
import numpy as np
import pandas as pd


def run_extension(frame, outdir):
    """Inputs are UTC calendar rows and strictly prior 28-day C, buy and sell sums."""
    dt, names, y, C, buy, sell = frame
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    dt = pd.DatetimeIndex(dt)
    if dt.tz is not None:
        dt = dt.tz_convert("UTC").tz_localize(None)
    dates = pd.date_range("2026-07-01", "2026-11-30")
    if not dt.equals(pd.date_range(dt.min(),dt.max())) or dt.min()>dates[0]-pd.Timedelta(28,"D") or dt.max()<dates[-1]:
        raise ValueError("Need a complete UTC calendar through November and 28 prior days.")
    roster = "PAXG CRCLB MUB NVDAB SNDKB TSLAB SPCXB AMDB EWYB INTCB MSTRB LITEB METAB MSFTB PLTRB QQQB".split()
    if len(names)!=len(set(names)) or not set(roster).issubset(names):
        raise ValueError("Require unique labels and every June roster column.")
    inside = np.isin(names,roster)
    history = pd.DataFrame(y>0).shift().rolling(28,min_periods=28).sum().to_numpy()==28
    daily, branches, assets = [], [], []

    def capacities(c,b,s):
        balance = 2*np.minimum(b,s)/(b+s)
        raw = np.sqrt(c*balance)
        return balance,raw/raw.sum()

    for i in dt.get_indexer(dates):
        day = dt[i]
        v,c,b,s = y[i],C[i],buy[i],sell[i]
        if not np.isfinite(v).all() or (v<0).any() or v.sum()<=0:
            raise ValueError(f"Invalid observed volume on {day.date()}.")
        active = v>0
        eligible = active & history[i] & np.isfinite(c+b+s) & (c>0) & (b>0) & (s>0)
        groups = [inside,~inside]
        mature = [eligible & mask for mask in groups]
        n,m = [int(g.sum()) for g in mature]
        pool,rest = [v[g].sum() for g in groups]
        scored = min(n,m)>=5
        daily.append(dict(time=day,active_pool=int((active&inside).sum()),eligible_pool=n,
                         active_rest=int((active&~inside).sum()),eligible_rest=m,
                         pool_y=pool,panel_y=v.sum(),pool_in_panel=pool/v.sum(),
                         pool_retained=v[mature[0]].sum()/pool if pool>0 else 0.,
                         rest_retained=v[mature[1]].sum()/rest if rest>0 else 0.,scored=scored))
        if not scored:
            continue
        c2,b2,d2 = [np.array([z[g].sum() for g in mature]) for z in (c,b,s)]
        B2,G2 = capacities(c2,b2,d2)
        r2 = np.array([pool,rest])/v.sum()
        s2 = -np.log(r2)
        eta2 = G2/s2
        for k,group in enumerate(("June roster","Rest of panel")):
            branches.append(dict(time=day,branch=group,eligible=int(mature[k].sum()),C2=c2[k],
                                 B2=B2[k],r2=r2[k],s2=s2[k],G2=G2[k],eta2=eta2[k]))
        j = np.flatnonzero(mature[0])
        B1,G1 = capacities(c[j],b[j],s[j])
        r1 = v[j]/pool
        s1 = -np.log(r1)
        eta1 = G1/s1
        if not np.allclose([G1.sum(),G2.sum(),r2.sum()],[1,1,1]) or not np.allclose(
                np.exp(-G1/eta1-G2[0]/eta2[0]),v[j]/v.sum(),rtol=1e-11,atol=1e-15):
            raise AssertionError("Invalid conditional reconstruction.")
        assets.append(pd.DataFrame(dict(time=day,asset=np.asarray(names)[j],eligible_pool=n,
            C1=c[j],B1=B1,r1=r1,s1=s1,G1=G1,eta1=eta1,r2=r2[0],s2=s2[0],G2=G2[0],eta2=eta2[0],
            r_panel=v[j]/v.sum(),eta_geometric=np.sqrt(eta1*eta2[0]))))
    result = {"extension_daily":pd.DataFrame(daily),
              "extension_nodes":pd.DataFrame(branches,columns="time branch eligible C2 B2 r2 s2 G2 eta2".split()),
              "extension_paths":pd.concat(assets,ignore_index=True) if assets else pd.DataFrame(
                  columns="time asset eligible_pool C1 B1 r1 s1 G1 eta1 r2 s2 G2 eta2 r_panel eta_geometric".split())}
    for name,table in result.items():
        if not np.isfinite(table.select_dtypes(include="number").to_numpy()).all():
            raise ValueError(f"Non-finite value in {name}")
        table.to_csv(out/(name+".csv"),index=False)
    print(f"June roster. {len(branches)//2} of {len(dates)} dates scored, {len(result['extension_paths'])} asset-days.")
    return result
