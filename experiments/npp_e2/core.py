"""Daily E2 panels. All times are UTC dates. Trailing inputs exclude the decision day."""
import os
from pathlib import Path
import numpy as np
import pandas as pd

def past(x):
    return pd.DataFrame(x).shift().rolling(28,min_periods=28).sum().to_numpy()
def ratio(x,z):
    return np.divide(x,z,out=np.full(np.broadcast_shapes(np.shape(x),np.shape(z)),np.nan),where=np.asarray(z)>0)
def load_panel(home):
    with np.load(home/'factor_inputs.npz',allow_pickle=False) as archive:
        names=archive['assets'].tolist()
        order=archive['stamp'].argsort()
        dt=pd.DatetimeIndex(archive['stamp'][order])
        get=lambda f:archive[f][order]
        y=get('y')
        gap=(dt.year==2024)&(dt.month==10)
        ok=(get('observed')==1)&(get('active_trading')==1)&(y>0)&(get('turnover_usdt_proxy')>0)&~gap[:,None]
        y=np.where(ok,y,0.)
        def prior(key):
            x=get(key+'_proxy')
            return past(np.where(ok&(x>0),x,np.nan))
        C=prior('activity_trades')
        buy,sell=prior('taker_buy_usdt'),prior('taker_sell_usdt')
    if not dt.equals(pd.date_range('2023-06-01',dt.max())):raise ValueError('Incomplete UTC calendar')
    return dt,names,y,C,buy,sell

def group_sum(x,idx,n):
    return np.column_stack([np.where(np.isfinite(x[:,idx==i]),x[:,idx==i],0.).sum(1) for i in range(n)])
def valid_logs(x):
    return np.log(x,where=x>0,out=np.full_like(x,np.nan,dtype=float))
def hierarchy(tax,y,C,buy,sell,Q=None,A=None):
    cat,labels=pd.factorize(tax.category,sort=True)
    block,blocks=pd.factorize(tax.block,sort=True)
    parent=np.array([block[cat==j][0] for j in range(len(labels))])
    assert np.array_equal(parent[cat],block)
    ok=(y>0)&(C>0)&(buy>0)&(sell>0)
    if Q is not None:ok &= (Q>0)&(A>0)
    def stats(idx,n):
        total=lambda z:group_sum(np.where(ok,z,0.),idx,n)
        cnt=total(1.)
        b,s=total(buy),total(sell)
        res={'C':total(C),'B':ratio(2*np.minimum(b,s),b+s)}
        if Q is not None:
            res.update(Q=ratio(total(Q),cnt),A=ratio(total(A),cnt))
        return group_sum(y,idx,n),res,cnt
    cy,cf,nc=stats(cat,len(labels))
    by,bf,nb=stats(block,len(blocks))
    lf={'C':C,'B':ratio(2*np.minimum(buy,sell),buy+sell)}
    if Q is not None:lf.update(Q=Q,A=A)
    lf={k:np.where(ok,v,np.nan) for k,v in lf.items()}
    root=y.sum(1,keepdims=True)
    # Market shares use all eligible observations, including activity outside the history screen.
    def surprise(v,den):return -valid_logs(ratio(v,den))
    edges=[(surprise(y,cy[:,cat]),lf,cat),(surprise(cy,root),cf,np.zeros(len(labels),int)),
           (surprise(cy,by[:,parent]),cf,parent),(surprise(by,root),bf,np.zeros(len(blocks),int))]
    return edges,cat,block,ok,nc,labels
def normalized(edge,combo):
    _,features,idx=edge
    capacity=np.exp(sum(valid_logs(features[k]) for k in combo)/len(combo))
    den=group_sum(capacity,idx,idx.max()+1)
    return ratio(capacity,den[:,idx])
def btc_inputs(frame,home):
    dt,names,y,C,buy,sell=frame
    idx=names.index('BTC')
    edges,cat,_,ok,nc,_=hierarchy(taxonomy(names),y,C,buy,sell)
    btc=pd.DataFrame(dict(time=dt,r=ratio(y[:,idx],y.sum(1))))
    use=ok[:,idx]&(nc.min(1)>=5)
    for k,(edge,j) in enumerate(zip(edges,[idx,cat[idx]]),1):
        btc['s'+str(k)]=np.where(use,edge[0][:,j],np.nan)
        for label,combo in [('C','C'),('B','B'),('G','CB')]:
            btc[label+str(k)]=np.where(use,normalized(edge,combo)[:,j],np.nan)
    return btc
