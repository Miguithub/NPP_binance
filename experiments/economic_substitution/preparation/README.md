# Rebuild the eight daily input panels

[prepare.py](prepare.py) transforms local, normalized source exports into `inputs_daily.zip` for the [seven experiments](../README.md). It runs offline and makes no provider requests. Readers who already have the archived inputs can skip this step. See the [source register](../SOURCES.md) for provenance and measurement limits.

## Run

From this directory, install the shared requirements and point the script at the four input locations. The examples use placeholder paths. Use a new output directory outside the repository.

```bash
python -m pip install -r ../requirements.txt
python prepare.py --series /data/series --tables /data/tables --candles /data/candles --universe /data/universe.parquet --output /data/rebuilt
```

The builder uses only NumPy, pandas and PyArrow beyond the standard library. The tested environment used Python 3.12, NumPy 2.5.5, pandas 3.1.2 and PyArrow 26.0.1. The archive contains eight Parquets and a SHA-256 manifest. Existing archives are protected against overwriting. Set `NPP_HOME` to the output directory before starting Jupyter or place the archive beside a notebook.

For verification, append `--reference /data/original/inputs_daily.zip` to the build command. The script checks the reference manifest and compares each reconstructed table with the original, including column order, data types, date labels, missing values and exact numeric values. All eight passed this comparison on the study exports. Parquet encoding and metadata can vary across writers, so each build records hashes for its own files.

## Required exports

Use the original observation windows, column names and units. Keep each daily series sorted with one unique date per row, except the explicitly long tables. Preserve missing observations. Use ISO dates for CSVs.

### 1. Daily series directory

Provide one Parquet file per symbol with a date column named `time`. Retain the full history available through 18 December 2026, starting on 17 September 2014 for the earliest crypto observations. Later listings begin at their first observation.

| Files | Required fields beyond `time` |
| --- | --- |
| BTC, ETH, LTC, XRP, ADA, DOGE, BNB, SOL | `volume`, `close`, `usd`. BTC and ETH also need `adj_close`. Use the provider's reported USD volume for crypto. |
| SPY, EFA, EEM, GLD, DBA, DBB, DBE, BIL, IEF, TLT, LQD, HYG, UUP, ETHA, IBIT | Share `volume` and `close`. SPY, EFA, EEM and GLD also need `usd`. SPY, UUP, IEF and GLD need `adj_close`. |
| VIXCLS | `value` |
| ES_F, NQ_F | `close` and boolean `volumen_reportado` indicating reported contract volume |
| ES_F_contratos, NQ_F_contratos | `contratos` on exactly the flagged dates in the companion files |

The futures field names preserve the upstream schema. SPY defines US trading sessions. The script checks the access calendar against EFA, EEM and GLD. Contract counts stay separate from share and crypto volumes.

### 2. Normalized CSV directory

| File | Schema and coverage |
| --- | --- |
| `spdr.csv` | `time` and pairs of close and share-volume columns, prefixed by `p` and `b` respectively, for XLB, XLC, XLE, XLF, XLI, XLK, XLP, XLRE, XLU, XLV and XLY. Covers 13 April 2020 through 8 May 2026. |
| `replica.csv` | Same sector pairs plus QQQ, IWM, SOXL, TQQQ, GME, MSTR and COIN from 3 July 2025 through 18 December 2026. Overlapping SPY and GLD columns defer to the series directory. Retain the missing first MSTR observation. |
| `flows.csv` | `time,BTC,ETH` with daily US spot ETF net flows in USD millions. Both totals are required from 23 July 2024 through 28 July 2026. |
| `gold.csv` | `Date,GLD Tonnes,GLD Flow (t),GLDM Tonnes,GLDM Flow (t)` from 22 July 2024 through 28 July 2026. The first date seeds the following day's change. |
| `etf_flows.csv` | Long format with `date,ticker,flow_usd` in USD for 51 funds including IBIT, 2 January through 27 March 2026. One record per reported date and ticker. |
| `ibit.csv` | `time,ref_IBIT` with the independent daily IBIT estimates in USD millions for the same 59 sessions. |

Use the original provider overlap to compute volume discrepancies. The sector source switches on 3 July 2025. The two samples stay separate for all growth and lag calculations.

### 3. Candle directory

Supply 60 monthly Parquets named like `ETHUSDC-1d-2025-01.parquet` for ETH, SOL, BNB, BTC and XRP against USDC and USDT, January through June 2025. Each has a UTC timestamp index, `open_time`, `bar_end`, `close_time`, base-asset `volume` and `trades`. This vintage's row index is two days ahead of the UTC opening time. The builder checks that offset and uses the opening time. The exclusive bar end is one microsecond after the reported close.

### 4. Wide universe Parquet

Provide the daily panel covering 1 June 2023 through 30 June 2026. The builder reads `bar_start` in UTC and discovers 593 labels from the `_y` suffix. Each label needs `_observed`, `_active_trading` and `_turnover_usdt_proxy`. The five candle assets also need `_v` for validation against 905 USDT pair-days. Only observed, active, finite and positive turnover enters the panel. Experiment 06 subsequently excludes October 2024 and applies its matched-cohort rules.

## Output checks

| Panel | Rows | Key |
| --- | ---: | --- |
| access | 28,031 | time, asset |
| market_A | 1,313 | time |
| market_B | 369 | time |
| vendor_deltas | 214 | time |
| flows | 505 | time |
| fund_flows | 59 | time |
| routes | 1,810 | time, asset, quote |
| breadth | 1,126 | time |

The date windows and dimensions are fixed to the historical study. Revised exports, a different candle index convention or changed listings may fail the checks. A new vintage requires separate validation of its inputs and notebook assumptions.
