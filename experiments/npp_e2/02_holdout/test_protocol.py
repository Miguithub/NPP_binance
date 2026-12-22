"""Verify the frozen input cache, assemble the extension and score exactly one candidate."""
from pathlib import Path
import hashlib, json, zipfile, io
import pandas as pd
import numpy as np
LOCKED=(3,"CBA")

def missing_routes(roster,cache):
    missing=[]
    for base,pairs in roster.items():
        s=pairs[0][0]
        path=public_file(cache,s)
        if not path.exists():
            missing.append(s)
        elif len(json.loads(path.read_bytes()))<153:
            missing.extend(k for k,q in pairs[1:] if not public_file(cache,k).exists())
    return missing

def append_market(home,cache,extended,audit):
    """The raw cache remains read only. No outcome or prediction is computed here."""
    home,cache,extended,audit=map(Path,(home,cache,extended,audit))
    if not (cache/"info.json").exists():raise FileNotFoundError("Missing the frozen public symbol register.")
    roster=routes(cache,home)
    lack=missing_routes(roster,cache)
    if lack:raise FileNotFoundError(f"{len(lack)} public routes missing. No partial scores allowed.")
    archive=home/"factor_inputs.npz"
    with np.load(archive,allow_pickle=False) as saved:
        old=saved["assets"].tolist()
        time0=saved["stamp"]
    dates=pd.date_range("2026-07-01","2026-11-30")
    assert len(dates)==153 and pd.DatetimeIndex(time0).max()==pd.Timestamp('2026-06-30')
    audit.mkdir(parents=True,exist_ok=True)
    extended.mkdir(parents=True,exist_ok=True)
    labels=old+sorted(set(roster)-set(old))
    dest={x:j for j,x in enumerate(labels)}
    daily=[{} for _ in dates]
    receipts=[]
    presence=[]
    def read(s,b,q):
        data=public_file(cache,s).read_bytes()
        raw=json.loads(data)
        receipts.append(dict(symbol=s,base=b,quote=q,rows=len(raw),short_final_bar=0,sha256=hashlib.sha256(data).hexdigest()))
        if not raw:return
        v=np.array(raw,dtype=float)
        if v.shape!=(len(raw),12) or not np.isfinite(v[:,:11]).all():raise ValueError(s)
        t,op,hi,lo,cl,vol,end,turn,cnt,buybase,buy=v.T[:11]
        ii=((t-FIRST_MS)//86400000).astype(int)
        # Some routes ceased within their terminal UTC date. Preserve actual activity.
        receipts[-1]['short_final_bar']=int(end[-1]<t[-1]+86400000-1)
        if (len(np.unique(ii))!=len(ii) or (ii<0).any() or (ii>=153).any() or (t%86400000!=0).any()
            or (np.diff(t)<=0).any() or (end[:-1]!=t[:-1]+86400000-1).any() or end[-1]<t[-1] or end[-1]>=t[-1]+86400000
            or (lo<=0).any() or (lo>np.minimum(op,cl)).any()
            or (hi<np.maximum(op,cl)).any() or (np.minimum.reduce([vol,turn,cnt,buybase,buy])<0).any()
            or (cnt%1!=0).any() or (buy>turn+np.maximum(1,turn)*1e-7).any()):
            raise ValueError("Invalid candles for "+s)
        for i,row in zip(ii,v):daily[i][s]=(b,q,row)
        for m in sorted(set(dates[ii].strftime("%Y-%m"))):presence.append((m,s,b,q))
    for b,pairs in roster.items():
        for s,q in pairs:
            if public_file(cache,s).exists():read(s,b,q)
    # Independent check of all November BTC dates against the published monthly ZIP.
    if (cache/'btc.zip').is_file():
        content=(cache/'btc.zip').read_bytes()
        if hashlib.sha256(content).hexdigest()!='df3ba0e39dbec673a17de89459a745efec95e03265146ed73013cce6bfeecc94':
            raise ValueError("The reference BTC archive differs from its published checksum.")
        with zipfile.ZipFile(io.BytesIO(content)) as z:
            ref=pd.read_csv(z.open(z.namelist()[0]),header=None).to_numpy(float)
        live=np.array([v['BTCUSDT'][2] for v in daily[-30:]])
        np.testing.assert_allclose(ref[:,[1,2,3,4,5,7,8,9,10]],live[:,[1,2,3,4,5,7,8,9,10]],rtol=1e-11,atol=1e-10)
        assert np.array_equal(ref[:,0],live[:,0]*1000)
    fields=['y','turnover_usdt_proxy','activity_trades_proxy','observed','active_trading','taker_buy_usdt_proxy','taker_sell_usdt_proxy']
    data={k:np.full((len(dates),len(labels)),np.nan) for k in fields}
    selected=[]
    priority="USDT USDC FDUSD BUSD TUSD BTC ETH BNB".split()
    def preference(key):
        q=day[key][1]
        return (priority.index(q) if q in priority else 99,q,key)
    for i,day in enumerate(daily):
        if "BTCUSDT" not in day or "ETHUSDT" not in day:raise ValueError("Missing anchor")
        keys=sorted(day,key=preference)
        fx={'USDT':1.}
        while True:
            n=len(fx)
            for key in keys:
                b,q,row=day[key]
                if q in fx and b not in fx:fx[b]=row[4]*fx[q]
                elif b in fx and q not in fx:fx[q]=fx[b]/row[4]
            if n==len(fx):break
        seen=set()
        for s in keys:
            b,q,row=day[s]
            if b in seen or q not in fx:continue
            seen.add(b)
            _,op,hi,lo,close,vol,_,turn,n,_,buy=row[:11]
            values=[(close*fx[q])*vol,turn*fx[q],n,1.,float(n>0),buy*fx[q],turn*fx[q]-buy*fx[q]]
            for k,value in zip(fields,values):data[k][i,dest[b]]=value
            selected.append((dates[i],b,s,q,fx[q]))
    active=(data['active_trading']==1)&(data['y']>0)&(data['turnover_usdt_proxy']>0)
    if not active[:,dest['BTC']].all() or not active[:,dest['ETH']].all():raise ValueError("Anchor gaps")
    daily_counts=pd.DataFrame(dict(time=dates,active=active.sum(1),reported=np.isfinite(data['observed']).sum(1),
          other_quotes=[sum(1 for row in selected if row[0]==d and row[3]!='USDT') for d in dates]))
    daily_counts.to_csv(audit/'calendar.csv',index=False)
    pd.DataFrame(receipts).sort_values('symbol').to_csv(audit/'receipts.csv',index=False)
    pd.DataFrame(selected,columns=['time','base','symbol','quote','fx']).to_parquet(extended/'chosen_pairs.parquet',index=False)
    cat=pd.read_parquet(home/'quote_catalog.parquet')
    extension=pd.DataFrame(presence,columns=['month','symbol','base','quote'])
    pd.concat([cat,extension],ignore_index=True).to_parquet(extended/'quote_catalog.parquet',index=False)
    with np.load(archive,allow_pickle=False) as saved:
        for k in fields:
            past_values=np.full((len(time0),len(labels)),np.nan)
            past_values[:,:len(old)]=saved[k]
            data[k]=np.vstack((past_values,data[k]))
    np.savez_compressed(extended/'factor_inputs.npz',assets=np.asarray(labels),
        stamp=np.concatenate((time0,dates.to_numpy(dtype="datetime64[ns]"))),**data)
    print("Verified public responses",len(receipts),"UTC dates",len(dates),
          "active bases",int(daily_counts.active.min()),"to",int(daily_counts.active.max()))
    return extended

def diagnostic(loss):
    # Resample entire dates in overlapping contiguous blocks. Weekday series are diagnostics.
    y=loss[['M0','M2','placebo']].to_numpy()
    if not (loss.time.diff().dropna()==pd.Timedelta(days=1)).all():
        return pd.DataFrame([dict(status="Noncontiguous dates. No block interval calculated.")])
    rng=np.random.default_rng(20261222)
    n=len(y)
    idx=rng.integers(0,n,(4999,(n+13)//14,1))
    idx=((idx+np.arange(14))%n).reshape(len(idx),-1)[:,:n]
    stats=y[idx].mean(axis=1)
    records=[]
    for j in (0,2):
        est=100*(1-stats[:,1]/stats[:,j])
        lo,hi=np.quantile(est,[.025,.975])
        records.append(dict(against=loss[['M0','M2','placebo']].columns[j],gain_pct=100*(1-y[:,1].mean()/y[:,j].mean()),lo95=lo,hi95=hi))
    return pd.DataFrame(records)

def test_locked(extended,out):
    frame=load_panel(extended)
    design=make_design(frame,extended,stop='2026-11-30')
    cov=design[-1]
    check=cov[cov.time.between('2026-07-01','2026-11-23')]
    check.to_csv(out/'eligibility.csv',index=False)
    if len(check)!=146 or not (check.included>0).all():
        raise ValueError("Missing test origins. Inspect eligibility before making a claim.")
    selected,loss=evaluate(LOCKED,design,'test')
    if selected['training_rows']!=42725 or selected['training_days']!=446:
        raise ValueError("Frozen training data changed.")
    pd.DataFrame([selected]).to_csv(out/'locked_result.csv',index=False)
    loss.to_csv(out/'daily.csv',index=False)
    week=loss.groupby(loss.time.dt.day_name()).mean(numeric_only=True)
    week['gain_pct']=100*(1-week.M2/week.M0)
    week.to_csv(out/'weekday.csv')
    interval=diagnostic(loss)
    interval.to_csv(out/'blocks.csv',index=False)
    print(pd.DataFrame([selected]).round(6).to_string(index=False))
    print(interval.round(5).to_string(index=False))
    return selected
