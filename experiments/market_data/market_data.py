"""Daily market series and nested turnover panels with PyArrow and SQLite."""
from pathlib import Path
from datetime import date, datetime, timezone, timedelta
from collections import defaultdict
from functools import lru_cache
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen
from zipfile import ZipFile
from io import StringIO
import csv, json, math, sqlite3, time as clock, os
import pyarrow as pa
import pyarrow.parquet as pq

REFERENCE = date(2026, 12, 19)
START = date(2010, 1, 1)
DAY = timedelta(days=1)
WEEKDAYS = 'Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split()
GROUPS = {
    '01_crypto': 'BTC-USD LTC-USD ETH-USD XRP-USD DOGE-USD BNB-USD ADA-USD SOL-USD',
    '02_equities': 'SPY EFA EEM',
    '03_gold': 'GLD',
    '04_commodities': 'DBE DBB DBA',
    '05_treasuries_credit': 'BIL IEF TLT LQD HYG',
    '06_fx': 'UUP EURUSD=X',
    '07_futures': 'ES=F NQ=F',
    '08_stablecoins_etfs': 'USDT-USD USDC-USD IBIT ETHA',
    '09_macro': 'WALCL WDTGAL WLRRAL NFCI M2SL DGS10 DFII10 DGS3MO DTWEXBGS VIXCLS'
}
SYMBOLS = {s:g for g,ss in GROUPS.items() for s in ss.split()}
FRED = set(GROUPS['09_macro'].split())
FUT = {'ES=F','NQ=F'}
FX = 'EURUSD=X'
ETF = [s for s in SYMBOLS if s not in FRED | FUT | {FX} and not s.endswith('-USD')]
TRAD = [s for s in ETF if s not in ('IBIT','ETHA')]
BASKETS = {'2014':'BTC LTC', '2017':'BTC LTC ETH XRP DOGE BNB ADA',
            '2020':'BTC LTC ETH XRP DOGE BNB ADA SOL'}
LISTED = {s:date(2017,11,9) for s in SYMBOLS if s.endswith('-USD')}
LISTED.update({'BTC-USD':date(2014,9,17), 'LTC-USD':date(2014,9,17),
              'SOL-USD':date(2020,4,10),'USDC-USD':date(2018,10,8),
              'IBIT':date(2024,1,11),'ETHA':date(2024,7,23)})



def name(s):
    return s.replace('-USD','').replace('=X','').replace('=F','_F')


def dates(a,b):
    return [a+i*DAY for i in range((b-a).days+1)]


def weekday(d):
    return WEEKDAYS[d.weekday()]

@lru_cache(None)
def holidays(y):
    """Full US exchange closures, including exceptional days. Weekends are checked separately."""
    def nth(m,w,n=1):
        d=date(y,m,1)
        return d+((w-d.weekday())%7+7*(n-1))*DAY
    def obs(m,d):
        t=date(y,m,d)
        return t+{5:-1,6:1}.get(t.weekday(),0)*DAY
    # Gregorian Easter using Meeus, Jones and Butcher
    a,b,c=y%19,y//100,y%100
    h=(19*a+b-b//4-(b-(b+8)//25+1)//3+15)%30
    l=(32+2*(b%4)+2*(c//4)-h-c%4)%7
    n=h+l-7*((a+11*h+22*l)//451)+114
    good_friday=date(y,n//31,n%31+1)-2*DAY
    f={date(y,1,1),nth(1,0,3),nth(2,0,3),good_friday,nth(6,0)-7*DAY,obs(7,4),
       nth(9,0),nth(11,3,4),obs(12,25),date(2012,10,29),date(2012,10,30),
       date(2018,12,5),date(2025,1,9)}
    if date(y,1,1).weekday()==6: f.add(date(y,1,2))
    if y>=2022: f.add(obs(6,19))
    return f


def is_session(d):
    return d.weekday()<5 and d not in holidays(d.year)


def check_calendar(s,ds,end):
    if not ds or ds!=sorted(set(ds)): raise ValueError(f'{s} has missing, duplicate or unsorted rows')
    if s in FRED|FUT|{FX}: return
    expected={d for d in dates(LISTED.get(s,START),end) if s not in ETF or is_session(d)}
    dif=expected.symmetric_difference(ds)
    if dif: raise ValueError(f'{s} differs from the calendar on {len(dif)} days. Check {sorted(dif)[:8]}')



def table(rows):
    if not rows: raise ValueError('The result must contain observations')
    return pa.Table.from_pylist(rows)


def save(t,path):
    path=Path(path)
    if not t.num_rows or t.column_names[:2]!=['time','weekday']: raise ValueError(path)
    ds=t['time'].to_pylist()
    if not pa.types.is_date32(t['time'].type) or ds!=sorted(set(ds)): raise ValueError(path)
    if t['weekday'].to_pylist()!=[weekday(d) for d in ds]: raise ValueError('Incorrect weekday')
    for col in t.columns:
        if col.null_count or (pa.types.is_floating(col.type) and not all(map(math.isfinite,col.to_pylist()))):
            raise ValueError(f'Invalid value in {path}')
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix('.tmp')
    pq.write_table(t,tmp,compression='zstd',compression_level=6)
    if not pq.read_table(tmp).equals(t): raise IOError(tmp)
    tmp.replace(path)
    print(f'{path.stem:23} {len(ds):5}   {ds[0]} to {ds[-1]}')


def sql(con,q):
    cur=con.execute(q)
    names=[e[0] for e in cur.description]
    data=[dict(zip(names,r)) for r in cur.fetchall()]
    for r in data: r['time']=date.fromisoformat(r['time'])
    return table(data)


def register(con,n,t):
    cols=t.column_names
    spec={'date32[day]':'TEXT PRIMARY KEY','string':'TEXT','double':'REAL','int64':'INTEGER','bool':'INTEGER'}
    ddl=','.join(f'"{c}" {spec[str(t[c].type)]} NOT NULL' for c in cols)
    con.execute(f'CREATE TABLE "{n}" ({ddl}) WITHOUT ROWID')
    con.executemany(f'INSERT INTO "{n}" VALUES ({",".join("?" for _ in cols)})',
                    ((r["time"].isoformat(),*list(r.values())[1:]) for r in t.to_pylist()))


def connection():
    con=sqlite3.connect(':memory:')
    con.create_function('ln',1,math.log,deterministic=True)
    return con

# Source access


def read_url(url):
    req=Request(url,headers={'User-Agent':'Mozilla/5.0','Accept':'application/json,text/csv,*/*'})
    with urlopen(req,timeout=40) as r: return r.read().decode('utf-8-sig')


def fetch(s,end):
    """Keep Yahoo Chart nulls until validation. The right boundary is exclusive."""
    if s in FRED:
        txt=read_url('https://fred.stlouisfed.org/graph/fredgraph.csv?'+urlencode({'id':s,'cosd':START,'coed':end}))
        return [dict(time=d,value=v) for d,v in list(csv.reader(StringIO(txt)))[1:] if v not in ('','.')]
    begin=date(2014,1,1) if s.endswith('-USD') else START
    def epoch(d): return int(datetime(d.year,d.month,d.day,tzinfo=timezone.utc).timestamp())
    args=urlencode(dict(period1=epoch(begin),period2=epoch(end+2*DAY),interval='1d',includePrePost='false',includeAdjustedClose='true'))
    for k,host in enumerate(('query1','query2','query1')):
        try:
            txt=read_url(f'https://{host}.finance.yahoo.com/v8/finance/chart/{quote(s,safe="")}?{args}')
            z=json.loads(txt)['chart']['result'][0]
            if z['meta']['symbol'].upper()!=s: raise ValueError('Unexpected symbol')
            if z['meta'].get('currency')!='USD': raise ValueError('Unexpected currency')
            q=z['indicators']['quote'][0]
            adj=z['indicators'].get('adjclose',[{}])[0].get('adjclose')
            from zoneinfo import ZoneInfo
            tz=timezone.utc if s.endswith('-USD') else ZoneInfo(z['meta']['exchangeTimezoneName'])
            rows=[]
            for j,ts in enumerate(z['timestamp']):
                d=datetime.fromtimestamp(ts,tz).date()
                if begin<=d<=end:
                    r={c:q[c][j] for c in ('open','high','low','close','volume')}
                    rows.append(dict(time=str(d),adj_close=adj[j] if adj else None,**r))
            return rows
        except Exception:
            if k==2: raise
            clock.sleep(2**(k+1))


def read_snapshot(archive,selected):
    data=defaultdict(list)
    with ZipFile(archive) as z:
        def reader(fn): return csv.DictReader(StringIO(z.read(fn).decode('utf-8-sig')))
        if any(s not in FRED for s in selected):
            for r in reader('yahoo.csv'):
                if r['symbol'] in selected: data[r['symbol']].append(r)
        for s in set(selected)&FRED: data[s]=list(reader(f'fred/{s}.csv'))
    return data


def transform(s,reg,end):
    rows=[]; contracts=[]
    for r in sorted(reg,key=lambda r:r['time']):
        d=date.fromisoformat(r['time'])
        if not START<=d<=end: continue
        f=dict(time=d,weekday=weekday(d))
        if s in FRED: f['value']=float(r['value'])
        else:
            for c in ('open','high','low','close','adj_close'):
                f[c]=float(r[c])
            consistent=0<f['low']<=min(f['open'],f['close'])<=max(f['open'],f['close'])<=f['high']
            if s in FUT|{FX}: f['ohlc_consistent']=consistent
            elif not consistent:
                raise ValueError(f'{s} inconsistent OHLC on {d}')
            if s in FUT:
                ok=r['volume'] not in ('','-',None,0,'0')
                f['volume_reported']=ok
                if ok:
                    v=int(r['volume'])
                    if v<=0: raise ValueError(s)
                    contracts.append(dict(time=d,weekday=weekday(d),contracts=v))
            elif s!=FX:
                v=int(r['volume'])
                if v<=0: raise ValueError(f'{s} nonpositive volume on {d}')
                f['volume']=v
                f['usd']=float(v) if s.endswith('-USD') else round(v*f['close'],2)
        rows.append(f)
    check_calendar(s,[r['time'] for r in rows],end)
    if s in FRED:
        t=[r['time'] for r in rows]
        if s in ('WALCL','WDTGAL','WLRRAL','NFCI'):
            dow=4 if s=='NFCI' else 2
            if t!=[d for d in dates(START,t[-1]) if d.weekday()==dow] or (end-t[-1]).days>21: raise ValueError(s)
        elif s=='M2SL':
            if t!=[d for d in dates(START,t[-1]) if d.day==1] or (end-t[-1]).days>105: raise ValueError(s)
        elif (end-t[-1]).days>21 or t[0]>date(2010,1,10): raise ValueError(s)
    out={name(s):table(rows)}
    if s in FUT: out[name(s)+'_contracts']=table(contracts)
    return out


def extract(archive,output,groups,mode,end):
    if mode not in ('snapshot','refresh'): raise ValueError(mode)
    if mode=='snapshot' and end!=REFERENCE: raise ValueError('The snapshot has a fixed cutoff')
    if mode=='refresh' and end>=datetime.now(timezone.utc).date(): raise ValueError('The cutoff must be a completed UTC day')
    sel=[s for s,g in SYMBOLS.items() if g in groups]
    if not sel: raise ValueError(groups)
    data=read_snapshot(archive,sel) if mode=='snapshot' else {}
    errors=[]
    for s in sel:
        try:
            rows=data[s] if mode=='snapshot' else fetch(s,end)
            for n,t in transform(s,rows,end).items():
                save(t,output/'series'/f'{n}.parquet')
        except Exception as e:
            errors.append(f'{s} {type(e).__name__} {e}')
        if mode=='refresh': clock.sleep(0.7)
    if errors: raise RuntimeError('\n'.join(errors))

# Build panels with SQL


def integrate(output,end):
    series=output/'series'
    panel=output/'panels'
    panel.mkdir(parents=True,exist_ok=True)
    con=connection()
    sources=[name(s) for s in SYMBOLS]+['ES_F_contracts','NQ_F_contracts']
    indices={}
    for n in sources:
        t=pq.read_table(series/f'{n}.parquet')
        ds=t['time'].to_pylist()
        if n in [name(s) for s in SYMBOLS]:
            s=next(s for s in SYMBOLS if name(s)==n)
            check_calendar(s,ds,end)
        if ds[-1]>end or ds!=sorted(set(ds)) or any(c.null_count for c in t.columns):
            raise ValueError(f'Date or null error in {n}')
        register(con,n,t)
        indices[n]=set(ds)
    calendar_dates=dates(START,end)
    calendar=table([dict(time=d,weekday=weekday(d),iso=d.isoweekday(),us_session=is_session(d),
                       us_status='open' if is_session(d) else 'weekend' if d.weekday()>=5 else 'closure') for d in calendar_dates])
    register(con,'calendar',calendar)
    save(calendar,panel/'calendar.parquet')
    queries=[]
    def create(n,q,date_filter=None):
        t=sql(con,q)
        if date_filter is not None and t['time'].to_pylist()!=date_filter: raise ValueError(f'Date coverage error in {n}')
        save(t,panel/(n+'.parquet'))
        register(con,n,t)
        queries.append(f'CREATE TABLE {n} AS\n{q};\nCREATE UNIQUE INDEX idx_{n} ON {n}(time);')
        return t
    flags=','.join(f'EXISTS(SELECT 1 FROM "{n}" x WHERE x.time=c.time) AS has_{n}' for n in sources)
    create('availability',f'SELECT c.*, {flags} FROM calendar c ORDER BY c.time',calendar_dates)
    external=',\n'.join(f'CASE WHEN c.us_session=0 THEN 0.0 ELSE {n}.usd END AS {n}_usd' for n in TRAD)
    joins='\n'.join(f'LEFT JOIN {n} USING(time)' for n in TRAD)
    create('external_2010',f'SELECT c.*,\n{external}\nFROM calendar c\n{joins}\nORDER BY c.time',calendar_dates)
    for s in ('ES_F','NQ_F'):
        if set(r[0] for r in con.execute(f'SELECT time FROM {s} WHERE volume_reported'))!={str(d) for d in indices[s+'_contracts']}:
            raise ValueError(f'Volume availability mismatch for {s}')
    for n in ('WDTGAL','WLRRAL'):
        if indices[n]!=indices['WALCL']: raise ValueError('Mismatched H.4.1 observations')
    for n in ('DGS3MO','DFII10'):
        if indices[n]!=indices['DGS10']: raise ValueError('Inconsistent rate dates')
    create('fed_weekly',"""SELECT a.time,a.weekday,a.value AS assets_musd,b.value AS tga_musd,
r.value AS rrp_total_musd,a.value-b.value-r.value AS liquidity_proxy_musd
FROM WALCL a JOIN WDTGAL b USING(time) JOIN WLRRAL r USING(time) ORDER BY a.time""", sorted(indices['WALCL']))
    create('rates_daily',"""SELECT a.time,a.weekday,a.value AS nominal_10y_pct,b.value AS real_10y_pct,
c.value AS nominal_3m_pct,a.value-c.value AS slope_pp
FROM DGS10 a JOIN DFII10 b USING(time) JOIN DGS3MO c USING(time) ORDER BY a.time""",sorted(indices['DGS10']))
    # Each fund is a leaf. UUP serves as a control and stays outside all totals.
    layer2='SPY EFA EEM GLD DBE DBB DBA'.split()
    layer3='BIL IEF TLT LQD HYG'.split()
    def total_sql(ns): return '('+' + '.join(n+'_usd' for n in ns)+')'
    def entropy_sql(ns,total):
        p=[f'({n}_usd/{total})' for n in ns]
        return '('+' + '.join(f'(-{x}*ln({x}))' for x in p)+')'
    for label,basket in BASKETS.items():
        crypto=basket.split()
        days=dates(max(min(indices[n]) for n in crypto),end)
        joined=' '.join(f'JOIN {n} USING(time)' for n in crypto)
        usd=', '.join(f'{n}.usd AS {n}_usd' for n in crypto)
        base=f'panel_{label}'
        # Only ETF turnover is zero on confirmed closures. Prices are never filled.
        q=f"""WITH activity AS (
 SELECT e.*, {usd} FROM external_2010 e {joined}
), total AS (
 SELECT *, {total_sql(crypto)} AS V1_usd, {total_sql(layer2)} AS alternatives_usd,
 {total_sql(layer3)} AS debt_usd FROM activity
)
SELECT *, V1_usd+alternatives_usd AS V2_usd, V1_usd+alternatives_usd+debt_usd AS V3_usd,
 BTC_usd/V1_usd AS q1, {entropy_sql(crypto,'V1_usd')} AS H1
FROM total ORDER BY time"""
        create(base,q,days)
        leaves=crypto+layer2+layer3
        for period in ('sessions','7d'):
            if period=='sessions':
                prep=f'SELECT * FROM {base} WHERE us_session=1'
                expected=[d for d in days if is_session(d)]
            else:
                roll=',\n'.join(f'SUM({n}_usd) OVER w AS {n}_usd' for n in leaves+['V1','V2','V3'])
                prep=f"""SELECT * FROM (SELECT time,weekday,us_session,{roll}, COUNT(*) OVER w AS n
FROM {base} WINDOW w AS (ORDER BY time ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)) WHERE n=7"""
                expected=days[6:]
            q=f"""WITH a AS ({prep}), b AS (
SELECT time,weekday,us_session,BTC_usd,V1_usd,V2_usd,V3_usd,
 BTC_usd/V1_usd AS q1,V1_usd/V2_usd AS q2,V2_usd/V3_usd AS q3,
 {entropy_sql(crypto,'V1_usd')} AS H1, {entropy_sql(['V1']+layer2,'V2_usd')} AS H2,
 {entropy_sql(['V2']+layer3,'V3_usd')} AS H3, {entropy_sql(leaves,'V3_usd')} AS H_leaves,
 max({','.join(n+'_usd' for n in crypto)},V1_usd/2.0) AS lower_bound_usd
FROM a)
SELECT *, -ln(q1) AS I1,-ln(q2) AS I2,-ln(q3) AS I3,
 -ln(q1)-ln(q2)-ln(q3) AS I_path, q2*q3 AS crypto_root_share, q1*q2*q3 AS btc_root_share,
 lower_bound_usd/(lower_bound_usd+(V2_usd-V1_usd)) AS q2_lower_bound,
 ln(V1_usd/(V2_usd-V1_usd)) AS log_ratio_crypto_alternatives
FROM b ORDER BY time"""
            n=f'npp_{label}_{period}'
            create(n,q,expected)
            failures=con.execute(f"""SELECT COUNT(*) FROM {n} WHERE NOT
 (0<q1 AND q1<1 AND 0<q2 AND q2<1 AND 0<q3 AND q3<1 AND q2_lower_bound<=q2+1e-12
 AND H1 BETWEEN 0 AND ln({len(crypto)})+1e-12 AND H2 BETWEEN 0 AND ln(8)+1e-12
 AND H3 BETWEEN 0 AND ln(6)+1e-12 AND abs(H_leaves-(H3+q3*H2+q2*q3*H1))<1e-10
 AND abs(btc_root_share-BTC_usd/V3_usd)<1e-12 AND abs(I_path+ln(BTC_usd/V3_usd))<1e-10)""").fetchone()[0]
            if failures: raise ValueError(f'{n} {failures} failed accounting identities')
    if con.execute('PRAGMA integrity_check').fetchone()[0]!='ok': raise ValueError('Invalid database')
    con.commit()
    (panel/'build.sql').write_text('-- SQLite 3.35+ with ln(). Register all series and the calendar first.\n\n'+'\n\n'.join(queries),encoding='utf-8')
    con.close()
    print('Verified dates, keys, shares, the Shannon chain rule and BTC reconstruction')


    database=output/'NPP_daily.sqlite'
    # Save each continuous calendar table over its own observed date range.
    import tempfile, shutil
    with tempfile.TemporaryDirectory(dir=output) as td:
        local=Path(td)/database.name
        with sqlite3.connect(str(local)) as db:
            for n in ['calendar','availability','external_2010']+[f'panel_{a}' for a in BASKETS]+[f'npp_{a}_7d' for a in BASKETS]:
                t=pq.read_table(panel/(n+'.parquet'))
                ds=t['time'].to_pylist()
                if ds!=dates(ds[0],end): raise ValueError(n)
                register(db,n,t)
            db.execute("""CREATE VIEW comparison AS
SELECT a.time,a.weekday,a.us_session,a.q1 AS btc_2,b.q1 AS btc_7,c.q1 AS btc_8,
a.crypto_root_share AS crypto_2,b.crypto_root_share AS crypto_7,c.crypto_root_share AS crypto_8
FROM npp_2014_7d a JOIN npp_2017_7d b USING(time) JOIN npp_2020_7d c USING(time)""")
            if db.execute('PRAGMA integrity_check').fetchone()[0]!='ok': raise ValueError('SQLite')
        db.close()
        tmp=database.with_suffix('.partial')
        shutil.copyfile(local,tmp)
        tmp.replace(database)
    print('Verified daily database',database.name)



def settings():
    """Return an optional snapshot, output directory, input mode and last included UTC date."""
    raw = os.environ.get("NPP_SNAPSHOT")
    archive = Path(raw).expanduser().resolve() if raw else None
    if archive is not None and not archive.is_file():
        raise FileNotFoundError(archive)
    mode = "snapshot" if archive else "refresh"
    default = REFERENCE if archive else datetime.now(timezone.utc).date() - DAY
    end = date.fromisoformat(os.environ.get("NPP_CUTOFF", default.isoformat()))
    if archive and end != REFERENCE:
        raise ValueError("The reference archive ends on 2026-12-19")
    if not archive and end >= datetime.now(timezone.utc).date():
        raise ValueError("Live requests require a completed UTC day")
    if end < date(2024, 7, 23):
        raise ValueError("This fixed universe includes ETHA and needs a cutoff from 2024-07-23")
    root = Path(os.environ.get("NPP_OUTPUT", "runs")).expanduser().resolve()
    return archive, root / f"{mode}_{end:%Y%m%d}", mode, end


def run(group=None, *, sql_only=False):
    """Build one group or run the complete workflow. SQL-only mode reads saved files."""
    archive, output, mode, end = settings()
    if group is not None and (group not in GROUPS or sql_only):
        raise ValueError("Specify a valid group or use SQL-only mode")
    print(f"Working with {mode} inputs through {end}")
    if not sql_only:
        extract(archive, output, [group] if group else GROUPS, mode, end)
    if group is None:
        integrate(output, end)
    return output


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--group", choices=GROUPS)
    choice.add_argument("--sql-only", action="store_true")
    args = parser.parse_args()
    run(args.group, sql_only=args.sql_only)
