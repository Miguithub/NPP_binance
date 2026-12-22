# 01 · Reconstructing October 2024 without reducing Binance to eight assets

[PDF brief](01_october.pdf) · [Python notebook](01_october.ipynb) · [Study guide](../README.md)

**Use the direct-candle scenario for the main October sensitivity check.** We recovered 1,271 daily Binance candles for 41 USDT pairs. These names accounted for 80.43% of measured activity over the preceding 60 days. The actual October market total is unknown. The requested Yahoo-based scenario is provided separately, with every inferred amount labelled.

[Source audit](results/source_audit.csv) · [September measurement check](results/september_check.csv) · [October validation](results/october_validation.csv) · [Scenario estimates](results/scenarios.csv) · [Masked months](results/pseudo_gaps.csv) · [Medians](results/pseudo_gap_medians.csv) · [Ranges](results/pseudo_gap_ranges.csv)

## Why the original month needs special treatment

The extraction log recorded a failed monthly build after two file errors. The archived October file reports a September innovation bootstrap conditioned on the November endpoint, with seed 202410. For all 31 days, its BTC activity, BTC share, ETH activity, BTC quote turnover and system total match the consolidated panel within relative tolerance $10^{-10}$. The original month already satisfies the share identity. That test cannot distinguish simulated quantities from observations.

The old month averaged 284 eligible non-self labels per day, compared with 398 across the other 1,095 days. It contained 164 positive asset-days that failed the joint eligibility check and eight ineligible observations among the eight anchors. Other dates had no such failures. The [audit code](audit.py) checks archived values and the [reconstruction code](run.py) discards October before fitting. All other dates retain source activity for eligible assets.

We use the UTC `bar_start` of the project panel and the `open_time` of individual Binance bars. Some archived file indexes are two days ahead of the candle open. A September control sample of 12 USDT pairs and 360 pair-days matched both measurement conventions within relative tolerance $10^{-9}$.

- `y` equals base-asset volume times the closing USDT price.
- `turnover` equals the quote volume. It can differ from `y` because trading occurs throughout the day.
- `yp` equals `y` divided by the sum of eligible `y` values that day. We exclude the USDT self-reference and retain other stablecoins. The denominator covers the venue panel only.
- A source observation requires positive, finite values for both measures and active and observed flags equal to one. Empty asset-days are absent from the long table. The time axis retains all 1,126 dates from 1 June 2023 to 30 June 2026.

## Reconstruction rules

**Yahoo anchors.** BTC, ETH, SOL, BNB, XRP, DOGE, ADA and LTC have daily USD activity measures available from Yahoo Finance. To account for differences in venue and unit, calibrate each series independently on 2 August–30 September 2024. For either Binance measure $X$ and Yahoo activity $U$,

$$
\widehat X_{i,t}=U_{i,t}\operatorname{median}_{s\in W}\frac{X_{i,s}}{U_{i,s}}.
$$

The eight assets accounted for 44.20% of prior activity. Treating them as the whole market would raise the October median BTC share to 48.58%. With the estimated residual it is 20.14%.

**Direct anchors.** Rank labels by the preceding 60 days of cumulative `y`. Take the shortest prefix reaching 80% of measured activity and include every Yahoo anchor. Forty labels cover 80.11%. Adding LTC brings the total to 41. We found complete daily USDT bars for every selected name in the historical archive. In this scenario the 41 observed series replace calibrated estimates. The selected group formed 80.14% of the reconstructed October total. This last percentage depends on the synthetic residual.

**Allocate the residual by asset.** Keep labels trading on 30 September. Match each October day to the five closest pre-gap days using standardized log Yahoo activity and its daily changes for the eight anchors. Fit all scales on the earlier window. The feature vector uses same-day Yahoo information and is appropriate for retrospective reconstruction. For each remaining label $j$, let $C$ denote the chosen anchor set and $N_t$ the matched days. Estimate

$$
\widehat X_{j,t}
=\left(\sum_{i\in C}\widehat X_{i,t}\right)
\frac{1}{5}\sum_{s\in N_t}\frac{X_{j,s}}{\sum_{i\in C}X_{i,s}}.
$$

Both reconstructions retain labels that accounted for **99.59% of prior activity**. This measures how much historical mass belongs to names with positive reconstructed values somewhere during October. It says nothing about true October coverage. New listings, delistings and idiosyncratic shocks can evade this approach. No future Binance endpoint enters the fit. The two scenarios share the same Yahoo matching information.

## How closely do the simulated values track observations?

The independent check below compares the Yahoo-based reconstruction with actual October USDT candles. Neither October candle values nor November data enter the Yahoo estimates. Weighted absolute percentage error (WAPE) divides absolute errors summed over dates by total observed activity. The pooled measure takes absolute errors before aggregating across assets. The aggregate measure takes them after summing across assets.

| Measured group | Prior activity share | Aggregate WAPE | Pooled asset-day WAPE | Aggregate bias |
| --- | ---: | ---: | ---: | ---: |
| Eight Yahoo anchors | 44.20% | 9.14% | 12.05% | +1.42% |
| Additional 33 names | 36.23% | 25.00% | 44.25% | −6.44% |
| Combined 41 names | 80.43% | 11.52% | 27.84% | −2.44% |

Daily aggregate volume ranks for the 41 tracked assets had Spearman correlation 0.897 across dates. The 44.25% individual error among the additional names is a warning against interpreting artificial changes in individual ranks.

## Whole-month falsification tests

We masked 31 complete months from September 2023 to June 2026. We skipped October 2024 and months whose 60-day calibration window touched it. Each fit uses only pre-gap Binance history. The conditional direct-core benchmark also receives the contemporaneous values of the leading prior names, as in the actual partial recovery. Each cell reports the median of monthly statistics.

| Method | Total WAPE | BTC share MAE, percentage points | Daily total variation | Top-20 activity recall |
| --- | ---: | ---: | ---: | ---: |
| Eight calibrated assets only | 54.96% | 24.80 | 0.550 | 33.33% |
| Repeat each asset's prior mean | 34.07% | 4.15 | 0.226 | 67.33% |
| Yahoo plus full-window residual | 11.47% | 3.02 | 0.210 | 68.00% |
| Yahoo plus five matching days | 13.35% | 2.88 | 0.206 | 68.39% |
| Yahoo plus five matches over 30 days | 13.26% | 2.74 | 0.202 | 69.33% |
| Observed core plus five matching days | 5.30% | 1.05 | 0.116 | 82.10% |

Total variation is half the sum of absolute differences in activity shares over the union of labels. Top-20 recall is the average daily fraction of the 20 highest-activity names recovered. This evaluates turnover ranks. A negentropy ranking requires a separate test of the chosen resistance factor.

The full-window estimate has the lowest aggregate error among the Yahoo alternatives. The 30-day estimate does slightly better on composition. We retain the 60-day five-match scenario for comparability. Its monthly aggregate errors range from 9.47% to 22.71% between the empirical 10th and 90th percentiles. These are descriptive quantiles across partly dependent windows. There is no full-market October ground truth.

## Run locally

Use Python 3.12 with NumPy, pandas and PyArrow. Set `NPP_HOME` to the directory containing the following authorized source files.

| Input | Contract |
| --- | --- |
| `062023-062026.parquet` | Original project daily panel with UTC `bar_start`, `bar_end`, `YS` and the fields `_y`, `_turnover_usdt_proxy`, `_observed` and `_active_trading` for each label |
| `series/{symbol}.parquet` | The eight Yahoo series, one unique `time` key and positive `usd` values. Derive these with the project's daily market pipeline. |
| `october_candles.parquet` | Normalized daily USDT candles for the 41 selected names with `time`, `asset`, `volume`, `close` and `quote_volume` |
| `archived_october.parquet` and `september_check.parquet` | Optional archival and control sources for [audit.py](audit.py). The control stores `time`, `asset`, `volume`, `close` and `quote_volume` for September 2024. |

For archived project exports named `october_source/{asset}USDT-1d-2024-10.parquet`, [prepare_candles.py](prepare_candles.py) can rebuild the normalized candle file. Its schema uses typed UTC `open_time` plus OHLC, `volume`, `quote_volume`, `trades` and `taker_buy_quote`. The symbol list is determined by `prior_core` in the script. The [Binance public data archive](https://data.binance.vision/) and [Yahoo Finance](https://finance.yahoo.com/) are upstream sources. This workflow reads local inputs and makes no network requests.

```bash
python run.py
python audit.py
```

The optional `audit.py` requires both control files. The main command accepts `--input`, `--series`, `--candles`, `--output` and `--results` overrides. Rerunning replaces the generated panels and summaries at the chosen output paths. The input archive is left untouched.

| Local output | October source labels |
| --- | --- |
| `october_panel.parquet` | `yahoo_calibrated` for eight assets and `synthetic_residual` for the rest |
| `october_observed_core.parquet` | `binance_candle` for 41 assets and `synthetic_residual` for the rest |

Both panels have a unique `(time, asset)` key, with `observed` outside October. They preserve the date and asset labels of other eligible observations. Report sensitivity with October excluded and with both scenarios. Missing resistance-factor inputs such as buyer imbalance should remain unavailable unless observed in the direct candles. An accounting identity reconstructed on either panel supplies no independent evidence of competition.
