"""E2 fixed design. Training and validation are separate from the locked test."""
from itertools import combinations
import json
COMBOS=[''.join(c) for size in [2,3] for c in combinations("CBQA",size)]
SEED=20261222

def lagged_proxies(dt,names,home):
    # A monthly file is eligible on the day after the following first Monday.
    # Use the average of 28 prior daily information sets.
    first=dt.to_period("M").to_timestamp()
    monday=first+pd.to_timedelta((-first.day_of_week)%7,unit="D")
    effective=first.where(dt>monday,first-pd.offsets.MonthBegin(1))
    q,a=quote_features(effective,names,home)
    a=a+(dt-effective).days.to_numpy()[:,None]
    return past(q)/28,past(a)/28

def permutation(tax):
    # Preserve every branch size and keep the residual outside the forecast universe.
    z=tax.copy()
    ix=np.where(z.top100)[0]
    # Sort before the seeded shuffle to keep assignments fixed when new names enter.
    ix=ix[np.argsort(z.asset.to_numpy()[ix])]
    z.loc[ix,['category','block']]=z.loc[np.random.default_rng(SEED).permutation(ix),['category','block']].to_numpy()
    return z

def features(h,day,asset,combo,p):
    edges,cat,block=h[:3]
    cols=[(0,asset),(1,cat[asset])] if p==2 else [(0,asset),(2,cat[asset]),(3,block[asset])]
    ls=np.column_stack([valid_logs(edges[e][0][day,j]) for e,j in cols])
    lg=np.column_stack([valid_logs(normalized(edges[e],combo)[day,j]) for e,j in cols])
    assert np.isfinite(ls).all() and np.isfinite(lg).all()
    return ls,lg,lg-ls

def ridge(x,target,day,train,evaluate):
    # Give equal weight to every UTC day. Minimize weighted SSE + sum(beta**2).
    tr=x[train]
    d=day[train]
    w=1./np.bincount(d)[d]
    u=np.average(tr,axis=0,weights=w)
    v=np.sqrt(np.average((tr-u)**2,axis=0,weights=w))
    v=np.where(v>1e-12,v,1.)
    a=(tr-u)/v
    m=np.average(target[train],weights=w)
    b=np.linalg.solve((a.T*w)@a+np.eye(a.shape[1]),(a.T*w)@(target[train]-m))
    return m+((x[evaluate]-u)/v)@b

def ranks_by_day(v,d):
    return pd.Series(v).groupby(d).rank(pct=True).to_numpy()
def daily_ic(score,target,d):
    a,b=ranks_by_day(score,d),ranks_by_day(target,d)
    n=np.bincount(d)
    a=a-np.bincount(d,weights=a)[d]/n[d]
    b=b-np.bincount(d,weights=b)[d]/n[d]
    return ratio(np.bincount(d,weights=a*b),np.sqrt(np.bincount(d,weights=a*a)*np.bincount(d,weights=b*b)))[np.unique(d)]

def make_design(frame,home,stop='2026-06-30'):
    dt,names,y,C,buy,sell=frame
    assert dt[-1]==pd.Timestamp(stop)
    tax=taxonomy(names)
    Q,A=lagged_proxies(dt,names,home)
    H=[hierarchy(t,y,C,buy,sell,Q,A) for t in (tax,permutation(tax))]
    root=y.sum(1,keepdims=True)
    R=ratio(y,root)
    # Missing one constituent is zero measured share if the venue reported that date.
    # A whole missing market day stays undefined. Full exits are counted and excluded.
    anchors=tax.top100.to_numpy()
    r=pd.DataFrame(R[:,anchors])
    mean28=r.rolling(28).mean().to_numpy()
    r7=r.rolling(7).mean().to_numpy()
    f7=r.rolling(7).mean().shift(-7).to_numpy()
    target=valid_logs(f7)-valid_logs(r7)
    mask=(dt>='2023-08-01') & ((dt<='2024-12-24')|((dt>='2025-01-01')&(dt<='2026-06-23'))|((dt>='2026-07-01')&(dt<='2026-11-23')))
    size=[h[4].min(1) for h in H]
    ok=H[0][3]
    keep=(size[0]>=5)&(size[1]>=5)
    eligible=ok[:,anchors]&mask[:,None]&keep[:,None]&np.isfinite(mean28)&np.isfinite(f7)
    include=eligible&np.isfinite(target)
    coverage=pd.DataFrame(dict(time=dt,minimum_category=size[0],minimum_random=size[1],
           top100_mass=np.nansum(r.to_numpy(),axis=1),scoreable_mass=ratio((y*ok).sum(1),root[:,0]),
           included=include.sum(1),exit_exclusions=(eligible&(f7==0)).sum(1)))
    coverage.loc[root[:,0]==0,'top100_mass']=np.nan
    d,j=np.where(include)
    a=np.flatnonzero(anchors)[j]
    lr=valid_logs(R[d,a])
    x=np.column_stack([lr,valid_logs(-lr),mean28[d,j]])
    rev=valid_logs(mean28[d,j])-valid_logs(r7[d,j])
    return dt,names,H,d,a,x,target[d,j],rev,coverage

def evaluate(spec,design,phase):
    dt,names,H,d,a,x,t,rev,cov=design
    z=dt[d]
    train=z<='2024-12-24'
    test=(z>='2026-07-01') if phase=='test' else ((z>='2025-01-01')&(z<='2026-06-23'))
    if not test.any():raise ValueError("Missing evaluation dates")
    p,combo=spec
    ls,lg,eta=features(H[0],d,a,combo,p)
    random=features(H[1],d,a,combo,p)[2]
    err=float(np.max(np.abs(np.exp(-np.exp(ls).sum(1))-np.exp(x[:,0]))))
    assert err<2e-12
    mats={'M0':x,'M1':np.c_[x,ls],'M2':np.c_[x,eta],'M3':np.c_[x,ls,lg],'placebo':np.c_[x,random]}
    dv=d[test]
    days=np.unique(dv)
    loss=pd.DataFrame(dict(time=dt[days],n=np.bincount(dv)[days]))
    row=dict(p=p,q=len(combo),factors=combo,training_days=len(np.unique(d[train])),training_rows=train.sum(),
             dates=len(days),rows=test.sum(),max_path_error=err)
    for name,m in mats.items():
        pred=ridge(m,t,d,train,test)
        loss[name]=np.bincount(dv,weights=(pred-t[test])**2)[days]/loss.n
        row[name]=loss[name].mean()
    row['gain_pct']=100*(1-row['M2']/row['M0'])
    row['vs_placebo_pct']=100*(1-row['M2']/row['placebo'])
    row['clears_thresholds']=bool(row['gain_pct']>=1 and row['M2']<row['placebo'])
    gap=ranks_by_day(eta[test].mean(1),dv)-ranks_by_day(x[test,0],dv)
    loss['compact_ic']=daily_ic(gap,t[test],dv)
    loss['reversion_ic']=daily_ic(rev[test],t[test],dv)
    row.update(compact_ic=loss.compact_ic.mean(),reversion_ic=loss.reversion_ic.mean())
    return row,loss

def selection(frame,home,out):
    out.mkdir(parents=True,exist_ok=True)
    design=make_design(frame,home)
    rows=[]
    for p in (2,3):
        for combo in COMBOS:
            row,_=evaluate((p,combo),design,'validation')
            rows.append(row)
    scores=pd.DataFrame(rows).sort_values(['M2','p','factors'],kind='stable').reset_index(drop=True)
    w=scores.iloc[0]
    spec=(int(w.p),w.factors)
    _,daily=evaluate(spec,design,'validation')
    scores.to_csv(out/'validation.csv',index=False)
    daily.to_csv(out/'selected_daily.csv',index=False)
    design[-1].to_csv(out/'eligibility.csv',index=False)
    # Weekly sampling sensitivity. No selection on the weekday.
    week=daily.groupby(daily.time.dt.day_name()).mean(numeric_only=True)
    week['gain_pct']=100*(1-week.M2/week.M0)
    week.to_csv(out/'weekday.csv')
    print(scores[['p','factors','gain_pct','vs_placebo_pct','compact_ic','reversion_ic']].round(5).to_string(index=False))
    return spec,design

def describe(design,spec,out):
    dt,names,H,d,a,x,t,rev,cov=design
    # Descriptions do not require an outcome, a feasible placebo or a forecasting split.
    h=H[0]
    tax=taxonomy(names)
    ok=h[3]&tax.top100.to_numpy()[None,:]&(h[4].min(1)[:,None]>=5)&(dt>='2023-08-01')[:,None]
    di,ai=np.where(ok)
    p,combo=spec
    s,g,e=features(h,di,ai,combo,p)
    rr=np.exp(-np.exp(s))
    z=pd.DataFrame(dict(time=dt[di],asset=np.asarray(names)[ai],category=tax.category.to_numpy()[ai],
                        block=tax.block.to_numpy()[ai],r=rr.prod(1),eta_bar=np.exp(e.mean(1))))
    for k in range(p):
        for title,values in [('r',rr),('s',np.exp(s)),('G',np.exp(g)),('eta',np.exp(e))]:
            z[title+str(k+1)]=values[:,k]
    z.to_parquet(out.parent/'node_scores.parquet',index=False)
    z[z.asset=='BTC'].to_csv(out/'btc_edges.csv',index=False)
    assert not z.duplicated(['asset','time']).any()
    print("Daily asset paths",len(z),"through",z.time.max().date())
