"""Refresh the E2 July-November candles. Only symbols and public historical dates leave the computer."""
from pathlib import Path
import datetime as datetime_module
import time as clock
import json
import hashlib
import concurrent.futures as futures
from urllib.request import urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError
import numpy as np
import pandas as pd

API="https://data-api.binance.vision/api/v3/"
FIRST_MS=1782864000000
LAST_MS=1796083199999
def public_file(cache,s):
    if '/' in s or '\\' in s or s in ('','.','..'):raise ValueError('Invalid symbol')
    return cache/(s+'.json')
def download_one(cache,s):
    dest=public_file(cache,s)
    if dest.is_file():return True
    endpoint='exchangeInfo' if s=='info' else 'klines?'+urlencode(dict(symbol=s,interval='1d',startTime=FIRST_MS,endTime=LAST_MS,limit=200))
    for trial in range(3):
        try:
            with urlopen(API+endpoint,timeout=45) as r:
                b=r.read(60000000 if s=='info' else 250000)
            obj=json.loads(b)
            if s=='info':
                if len(obj['symbols'])<1000:raise ValueError("Short exchange symbol list")
            elif not isinstance(obj,list) or len(obj)>153 or any(len(z)!=12 or not FIRST_MS<=int(z[0])<=LAST_MS for z in obj):
                raise ValueError('Invalid candle response')
            tmp=dest.with_suffix('.partial')
            tmp.write_bytes(b)
            tmp.replace(dest)
            return True
        except HTTPError as e:
            if e.code in (418,429):raise RuntimeError("Public API rate limit. Stop and resume later.") from e
            if e.code==400:break
        except (OSError,ValueError,KeyError):pass
        clock.sleep(2**trial)
    return False

def routes(cache,home):
    download_one(cache,'info')
    raw=json.loads((cache/'info.json').read_bytes())['symbols']
    old=pd.read_parquet(home/'quote_catalog.parquet')
    June=set(old.loc[old.month.eq('2026-06'),'symbol'])
    prior=set(old.symbol)
    preferred="USDT USDC FDUSD BUSD TUSD BTC ETH BNB".split()
    def rank(t):
        s,b,q=t
        return (preferred.index(q) if q in preferred else 99,q,s)
    mapping={t['symbol']:(t['baseAsset'],t['quoteAsset']) for t in raw}
    active=set(t['symbol'] for t in raw if t['status']=='TRADING')
    # Current and June markets, plus all previously unseen pairs, including later closures.
    candidates=active|June|(set(mapping)-prior)
    items=[(s,b,q) for s,(b,q) in mapping.items() if s in candidates and b!='USDT']
    for s,b,q in old.loc[old.month.eq('2026-06'),['symbol','base','quote']].itertuples(index=False,name=None):
        if s not in mapping and b!='USDT':items.append((s,b,q))
    roster={}
    for s,b,q in sorted(items,key=rank):roster.setdefault(b,[]).append((s,q))
    return roster
def pull(cache,symbols,workers=10):
    cache.mkdir(exist_ok=True,parents=True)
    todo=[s for s in sorted(set(symbols)) if not public_file(cache,s).exists()]
    print("Pending public symbols",len(todo),flush=True)
    missed=[]
    with futures.ThreadPoolExecutor(max_workers=workers) as pool:
        runs={pool.submit(download_one,cache,s):s for s in todo}
        try:
            for i,f in enumerate(futures.as_completed(runs),1):
                if not f.result():missed.append(runs[f])
                if i%50==0:print("Processed",i,"missing",len(missed),flush=True)
        except BaseException:
            for f in runs:f.cancel()
            raise
    if missed:print("Unresolved symbols",len(missed),missed[:12],flush=True)
    return missed
def get_public(home,cache):
    cache.mkdir(exist_ok=True,parents=True)
    roster=routes(cache,home)
    missed=pull(cache,[routes[0][0] for routes in roster.values()])
    # Look for a lower priority pair on any day outside a primary route's coverage.
    extra=[]
    for b,pairs in roster.items():
        s=pairs[0][0]
        if s in missed or len(json.loads(public_file(cache,s).read_bytes()))<153:
            extra.extend(k for k,q in pairs[1:])
    return roster,missed+pull(cache,extra)
