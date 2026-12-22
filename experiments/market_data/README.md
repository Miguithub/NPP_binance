# Daily market data and nested turnover

How much does the choice of crypto basket change Bitcoin's share of measured activity? This pipeline prepares 38 market and macro series and constructs three alternative baskets. The candidate hierarchy is an accounting exercise. Deciding which assets compete for demand requires a separate empirical test.

[Reference coverage](coverage.csv) · [Basket sensitivity](sensitivity.csv) · [Run everything](00_all.ipynb) · [Python module](market_data.py) · [Independent checks](validate.py)

## What the historical run shows

On 1,682 shared US exchange sessions from April 13, 2020 through December 18, 2026, the median BTC share of the final basket fell from 41.76% to 31.50% when the crypto universe expanded from two assets to eight. Every row uses the same dates. These differences arise from changing the denominator.

| Basket | Crypto assets | BTC within crypto | Crypto within the root | BTC within the root |
| --- | --- | ---: | ---: | ---: |
| 2014 | BTC, LTC | 98.18% | 42.98% | 41.76% |
| 2017 | Add ETH, XRP, DOGE, BNB and ADA | 59.19% | 55.37% | 32.21% |
| 2020 | Add SOL | 56.78% | 56.61% | 31.50% |

Each column reports a separate median. The product identity applies to each observation before aggregation. The year indicates the start of the basket's own coverage. These fixed selections are subject to survival and selection bias.

## Run locally

Use Python 3.12 and SQLite 3.35 or later. From this directory, run the following commands in a fresh environment.

```bash
python -m pip install -r requirements.txt
python market_data.py
python validate.py
```

Alternatively, start `python -m jupyter lab` here and run [00_all.ipynb](00_all.ipynb). Each notebook imports the shared Python files in this folder. To work market by market, run 01 through 09, then 10. The equivalent command for a single group is `python market_data.py --group 02_equities`. After all groups complete, use `python market_data.py --sql-only` and `python validate.py`.

| Notebook | Coverage | Role |
| --- | --- | --- |
| [01 Crypto](01_crypto.ipynb) | Eight USD crypto series | Alternative crypto baskets |
| [02 Equities](02_equities.ipynb) | SPY, EFA, EEM | US, other developed and emerging equities |
| [03 Gold](03_gold.ipynb) | GLD | Listed gold exposure |
| [04 Commodities](04_commodities.ipynb) | DBE, DBB, DBA | Energy, industrial metals, agriculture |
| [05 Treasuries and credit](05_treasuries_credit.ipynb) | BIL, IEF, TLT, LQD, HYG | Government and corporate bonds |
| [06 Currency controls](06_fx.ipynb) | UUP, EURUSD=X | Fund turnover and spot price |
| [07 Futures](07_futures.ipynb) | ES=F, NQ=F | Index prices and reported contracts |
| [08 Stablecoins and funds](08_stablecoins_etfs.ipynb) | USDT, USDC, IBIT, ETHA | Separate bridge indicators |
| [09 Macro](09_macro.ipynb) | Ten FRED series | Rates, balance sheets and financial conditions |
| [10 SQL](10_sql.ipynb) | 40 input tables | Assemble and audit date joins |

### Input modes

By default the module requests [Yahoo Finance](https://finance.yahoo.com/) and [FRED](https://fred.stlouisfed.org/) data through the previous completed UTC day. Source availability, revisions, exchange schedules and provider access can change. Check the applicable source terms. The historical validation used offline replay. A live refresh has not been verified for the English release.

| Environment variable | Meaning |
| --- | --- |
| `NPP_CUTOFF` | Inclusive YYYY-MM-DD date. Use a completed UTC day on or after 2024-07-23 for this fixed universe. |
| `NPP_OUTPUT` | Output parent directory, default `runs/`. Repeating a mode and cutoff replaces its generated files. |
| `NPP_SNAPSHOT` | Optional path to an authorized source ZIP for the December 19, 2026 cutoff. This selects offline mode. |

The source ZIP contains `yahoo.csv` with symbol, time, open, high, low, close, adj_close and volume, plus `fred/{series}.csv` with time and value. This original source archive differs from the analysis input bundles. Exact replay requires the original vintage. Only summary results are included here.

### Outputs and interpretation

A run writes to `runs/{mode}_YYYYMMDD/`. Set `NPP_DATA` to the absolute path of its `series/` directory to supply the external market files for the first phase's quality, competition and event notebooks. Binance order-flow inputs and the later sector study use separate datasets.

- `series/` contains 38 source Parquet files and two auxiliary contract tables. Each table has a unique Arrow date32 key named `time` and a weekday label. FRED dates describe reference periods. Use release dates and historical vintages for real-time forecasts.
- `panels/` contains 14 Parquet tables and a generated `build.sql`. The SQL assumes all series and the calendar are already registered in SQLite. The audit script demonstrates the full replay.
- `NPP_daily.sqlite` holds nine continuous tables with primary keys on ISO dates and the `comparison` view. Session-only and native-frequency outputs remain in Parquet. Validation adds `coverage.csv` and `sensitivity.csv`.

```sql
SELECT time, us_session, btc_2, btc_7, btc_8
FROM comparison
ORDER BY time DESC LIMIT 10;
```

For a given basket, $V_1$ sums reported crypto USD activity. $V_2$ adds seven equity, gold and commodity funds. $V_3$ adds five Treasury and credit funds. Fund turnover is shares traded times the unadjusted closing price. Different market hours, repeated trading and overlapping economic exposures limit interpretation. These totals measure activity and cannot identify individual portfolio transfers.

$$q_1 = V_{BTC}/V_1,\quad q_2 = V_1/V_2,\quad q_3 = V_2/V_3,\quad q_1q_2q_3 = V_{BTC}/V_3.$$

The entropy check is $H_{leaves}=H_3+q_3(H_2+q_2 H_1)$ with natural logarithms. Each local entropy uses child shares in its own parent. The lower-bound sensitivity replaces $V_1$ with the larger of the biggest crypto component and half the basket. This diagnostic assumes at most two counts per trade. It cannot correct unknown vendor overlap.

Confirmed US stock-market closures carry zero ETF turnover and an explicit flag. Missing observations during expected sessions stop the build. A missing futures count stays absent. Weekly or monthly macro values retain their original frequency. The session tables use common trading dates. Seven-day tables use complete trailing calendar windows.

The offline reference run checked 129,117 source observations and 17,286 nested rows across three session and three rolling tables. The maximum absolute reconstruction error for the BTC root share was $2.22\times10^{-16}$. Agreement verifies arithmetic only.
