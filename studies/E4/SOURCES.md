# Data and measurement

The separate private archive is sufficient for a full offline replay after the dependencies in requirements.txt are installed. Each notebook embeds the analysis code. It verifies SHA-256 digests before reading any input. No original database was modified.

## Binance

- Source is the public [Binance market data service](https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1d&startTime=1796083200000&endTime=1797983999999&limit=22), endpoint /api/v3/klines. Interval 1d, UTC open times, limit 1,000. Use the two half-open millisecond ranges [1682899200000,1769299200000) and [1769299200000,1797984000000). Volume is field 7, executed trade count field 8, taker buy quote activity field 10 and close field 4 using zero-based indexing. October 2024 comes directly from the same API.
- data/candles.parquet contains 240,020 distinct (time, base, quote) observations for 327 routes, May 1 2023 to December 22 2026 inclusive. The route keys USDT, USDC, FDUSD, TUSD and BUSD define nominal dollar-equivalent turnover. A depeg can distort comparisons. For prices choose USDT when present, then the busiest available dollar route for that day. Zero activity does not supply a price. An unavailable route never gets interpolated.
- data/taxonomy.csv is the [E2 formation ranking](https://github.com/Miguithub/NPP_binance/blob/c0901c07137a3c5597fd6717529cad27553766a9/experiments/npp_e2/taxonomy.csv) with 371 names. The first 100 by June–July 2023 measured turnover remain eligible as forecast targets, with seven economic categories under three blocks. Tickers are left as listed. The sample starts August 1 after formation. Daily support can change. We avoid a survivor-only cohort but retrospective taxonomy judgments, delistings and historical API coverage still matter.
- The route inventory draws on the [E2 archive](https://github.com/Miguithub/NPP_binance/tree/main/experiments/npp_e2) monthly catalog and exchange symbol metadata. The core study conditions on this 100-name envelope. The source document reports 909,746 candles. The published document did not include that exact input file, route manifest, free-weight solver or all transformation constants. Our independent implementation reports new estimates. The broader E4 denominator gives a separate coverage check.
- For a live refresh only, the private archive’s refresh directory contains the frozen symbol plan and code. Run collect.py from the refresh directory followed by prepare.py using a new cache. Server rate limits, revisions and retired symbols can prevent a match. Run All always uses the local signed-off snapshot.

## Other markets

- The [earlier daily market study](https://github.com/Miguithub/NPP_binance/tree/main/experiments/economic_substitution) supplied two reduced extracts from Daily2/data/market_A.parquet and Daily2/data/market_B.parquet, included under data/. The time key is a US exchange session, with no weekend or closure filling. The first source comprises 1,313 sessions from April 13 2020 through July 2 2025. The second has 369 sessions from July 3 2025 through December 18 2026. The first 34 sessions initialize histories. The analysis begins June 1 2020. The notebooks reset return histories and gate forecast windows at the provider transition. Descriptive coverage includes the full observed series.
- A uses the [frozen sector ETF history](https://github.com/ovesa/SP500_Analysis_PowerBI/tree/79fd3512e98346c8fe9d4cc4f190b33f45a16c19/data/raw). B uses ChartExchange historical series, for example [XLK](https://chartexchange.com/symbol/nyse-xlk/historical/). pSPY is the broad-market closing price from the original Yahoo Finance snapshot. For sector ticker k, activity is reported share volume bk times the supplied close pk. Close adjustments and provider changes make this approximate dollar turnover. Neither unique investors nor creation/redemption flows are observed.
- We fixed three groups for a transfer test. Cyclical contains XLB, XLE, XLF, XLI, XLY. Defensive contains XLP, XLU, XLV. The remaining group contains XLK, XLC and XLRE. The last grouping deliberately makes no assumption of a single industry. These proxies span 11 US sectors, not all world markets. The chosen categories have no independent status as economic substitutes.
- Binance and ETF volumes never enter a common denominator. A step is an exchange session for ETFs. E4 uses strictly earlier foreign date labels, no more than five calendar days old.

## Score specification

Each daily r divides a node's observed turnover by its parent's. Define s = −ln r. Calculate the following proxies on prior observations t−28 through t−1, with 7 steps for the price-only spectral diagnostic. A price return also uses the preceding close. Restrict history when an input is unavailable. The score cannot be computed for an inactive member.

| Key | Implementation |
| --- | --- |
| C | Mean trade count, equivalent to total up to a common factor |
| T | Total trades divided by total quote volume |
| L | Reciprocal of the mean daily absolute log return per dollar plus a 1e−14 denominator floor |
| B | Twice the lesser of summed taker buy and sell quote amounts divided by their sum |
| P | Reciprocal of the population standard deviation of log returns plus 0.0001 |
| R | Reciprocal of the population standard deviation of log turnover plus 0.0001 |
| K | Taker buy fraction of quote activity |
| M | Exponential of the summed log return |
| Q | Average number of active dollar routes |
| D | Autonomy is sqrt(1.05 − corr²) against BTC or SPY. The QPMD score uses its reciprocal, coupling. The floor bounds the benchmark’s self-correlation. A nearly constant price receives correlation zero. |
| A | Mean observed days since first positive activity in the extracted window, left-censored |

The QPMD capacity uses exponents 0.30, 0.06, 0.47 and 0.17 on Q, P, M and coupling. For ETFs and the event analysis, omit Q and divide the remaining powers by 0.70. Normalize capacities only across siblings with valid history. At higher splits average available leaf capacities before normalizing for the nine tests. The factor screen instead averages each primitive first, so that each primitive has a common node definition across all subsets. Resistance is a measurable proxy, not an observed stock of capital. The 1.2 spectral score weights the price-only PMD factors equally.

## Date conventions and inference

Fit through December 2024, compare in January 2025–June 2026 and replay July–November 2026. Training and validation forecasts finish their labels at least seven observations before the next window. Outcomes in each comparison end inside the named period. The final comparison had already been seen. December 2026 is a short descriptive extension, never a confirmatory test. Observations depend across assets and overlapping windows. Resample dates jointly in blocks of 28. Pointwise intervals and multiplicity-adjusted decisions answer different questions. A sampling model for trade counts cannot identify investor decisions or net capital flows.


## Expanded denominator for 4.4

The wider matrix is constructed from a separate route inventory across all observed base labels, including residual names, newly listed instruments, and tokenized securities if quoted on the selected routes. It is a measured spot venue envelope. We do not equate it to an exhaustive global crypto market. Absence contributes zero to measured volume only, never a traded observation or an imputed close.

- data/wide.parquet gives one row per UTC date in May 2023–December 22 2026, with 714 base columns plus time. Each base is the sum of observed quote turnover across the five selected nominal dollar quotes, with no restriction to the original top 100.
- data/wide_routes.csv lists the 1,589 pairs that returned data, with 909,138 daily records before aggregation. This differs by 608 from the proposal. The reason cannot be resolved without its exact route-day manifest. The fields first and last are routing filters from the source inventory, not verified listing dates. The extra catalog checks use the entire interval. All 100 original asset columns match the independently aggregated main tape within floating-point tolerance.
- To reproduce the full-span median of 0.380392 radians, divide each daily row of the wider matrix by its row sum excluding time, then compute the median of twice arccos of the dot product of consecutive square-root rows. The main 4.4 table instead starts on August 1 after formation and reports separate medians for each period.
- For an optional market refresh, first enter refresh/ inside the private archive and run python collect.py, then python prepare.py. The independent catalogs also need their own cache. Use python -c "from collect import grab; from pathlib import Path; grab(Path('additional')); grab(Path('extra_all'))". Then run python full_data.py. All HTTP requests use public market-data endpoints. These commands rebuild outside the frozen input directory. The offline comparison needs none of them.


## SHA-256 input manifest

- candles.parquet  256ec4019f3fb65aba6cf49faa9d691e3d9c42c5b8856be138b8aa85a18f2e07
- market_A.parquet  40bfcc785deaad0d1bc1af648951fbb9f7b66a3e5eb01396ff75c8b8b3045c14
- market_B.parquet  42d28f1526f584d55b29693815c31bf19a4c443dc98af8e6caf81fc39feafed1
- taxonomy.csv  815c23cd7378ce3ac7970a5298d3ccc28b92a58b5d55987e01e855219787fe07
- wide.parquet  d6539fb3694e17035f0db4958ec59225bbccab943c795e8328f4a9c3189b4729
- wide_routes.csv  b814e0a2748405c8b9808edc97f83e3f688068210923a60d79333b4c6c665348
