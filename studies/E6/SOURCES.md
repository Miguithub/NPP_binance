# Data and measurement

The separate private archive is sufficient for a full offline replay after the dependencies in requirements.txt are installed. Each notebook embeds the analysis code. It verifies SHA-256 digests before reading any input. No original database was modified.

## Binance

- Source is the public [Binance market data service](https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1d&startTime=1796083200000&endTime=1797983999999&limit=22), endpoint /api/v3/klines. Interval 1d, UTC open times, limit 1,000. Use the two half-open millisecond ranges [1682899200000,1769299200000) and [1769299200000,1797984000000). Volume is field 7, executed trade count field 8, taker buy quote activity field 10 and close field 4 using zero-based indexing. October 2024 comes directly from the same API.
- data/candles.parquet contains 240,020 distinct (time, base, quote) observations for 327 routes, May 1 2023 to December 22 2026 inclusive. The route keys USDT, USDC, FDUSD, TUSD and BUSD define nominal dollar-equivalent turnover. A depeg can distort comparisons. For prices choose USDT when present, then the busiest available dollar route for that day. Zero activity does not supply a price. An unavailable route never gets interpolated.
- data/taxonomy.csv is the [E2 formation ranking](https://github.com/Miguithub/NPP_binance/blob/c0901c07137a3c5597fd6717529cad27553766a9/experiments/npp_e2/taxonomy.csv) with 371 names. The first 100 by June–July 2023 measured turnover remain eligible as forecast targets, with seven economic categories under three blocks. Tickers are left as listed. The sample starts August 1 after formation. Daily support can change. We avoid a survivor-only cohort but retrospective taxonomy judgments, delistings and historical API coverage still matter.
- The route inventory draws on the [E2 archive](https://github.com/Miguithub/NPP_binance/tree/main/experiments/npp_e2) monthly catalog and exchange symbol metadata. The core study conditions on this 100-name envelope.

## Other markets

- The [earlier daily market study](https://github.com/Miguithub/NPP_binance/tree/main/experiments/economic_substitution) supplied two reduced extracts from Daily2/data/market_A.parquet and Daily2/data/market_B.parquet, included under data/. The time key is a US exchange session, with no weekend or closure filling. The first source comprises 1,313 sessions from April 13 2020 through July 2 2025. The second has 369 sessions from July 3 2025 through December 18 2026. The first 34 sessions initialize histories. The analysis begins June 1 2020. The notebooks reset return histories and gate forecast windows at the provider transition. Descriptive coverage includes the full observed series.
- A uses the [frozen sector ETF history](https://github.com/ovesa/SP500_Analysis_PowerBI/tree/79fd3512e98346c8fe9d4cc4f190b33f45a16c19/data/raw). B uses ChartExchange historical series, for example [XLK](https://chartexchange.com/symbol/nyse-xlk/historical/). pSPY is the broad-market closing price from the original Yahoo Finance snapshot. For sector ticker k, activity is reported share volume bk times the supplied close pk. Close adjustments and provider changes make this approximate dollar turnover. Neither unique investors nor creation/redemption flows are observed.
- We fixed three groups for the sector analysis. Cyclical contains XLB, XLE, XLF, XLI, XLY. Defensive contains XLP, XLU, XLV. The remaining group contains XLK, XLC and XLRE. The last grouping deliberately makes no assumption of a single industry. These proxies span 11 US sectors, not all world markets. The chosen categories have no independent status as economic substitutes.
- Binance and ETF volumes never enter a common denominator. A step is an exchange session for ETFs. A Binance step is a UTC calendar day. The experiment studies the two trees separately.

## Score specification

Each daily r divides a node's observed turnover by its parent's. Define s = −ln r. Calculate the following proxies on prior observations t−28 through t−1, with 7 steps for the PMD7 sensitivity check. A price return also uses the preceding close. Restrict history when an input is unavailable. The score cannot be computed for an inactive member.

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

The main capacity applies exponents 0.30, 0.06, 0.47 and 0.17 to Q, P, M and the coupling D. For ETFs omit Q and divide the other powers by 0.70. Average valid active leaf capacities in each higher node. Normalize across eligible siblings. PMD7 and PMD28 use the geometric mean of P, M and coupling over 7 or 28 prior steps. Binance LR28 uses the geometric mean of L and R. Other primitives are available in the shared panel builder and do not enter the main capacity.

## Snapshot lineage and boundaries

The four packaged files are byte-identical to the matching inputs used in [E3](https://github.com/Miguithub/NPP_binance/tree/main/studies/E3) and [E4](https://github.com/Miguithub/NPP_binance/tree/main/studies/E4). They are the research inputs for both E5 and E6. The wider E4 denominator is outside this experiment. The linked sources document origin. Reproduction reads the frozen extracts and requires no live endpoint. A fresh download can differ as listings and vendor histories change.

Missing or invalid Binance routes supply no measured turnover in the observed sum. Absence of a quote leaves the price unavailable. No synthetic replacement for a missing route is included. A zero measured share therefore describes this tape only. The coverage and route_coverage tables expose the available support. Real economic activity outside the venue, bilateral trades and unobserved investors remain outside these denominators.

## Calendar

Fit through December 2024 where fitting is required. Compare January 2025 through June 2026 and replay July through November 2026. Training and validation forecast labels finish at least seven observations before the next window. The last replay outcome matures by 30 November. Those historical periods had already been inspected in earlier work. December 2026 only extends the descriptive record.

## Input fingerprints

- candles.parquet  256ec4019f3fb65aba6cf49faa9d691e3d9c42c5b8856be138b8aa85a18f2e07
- market_A.parquet  40bfcc785deaad0d1bc1af648951fbb9f7b66a3e5eb01396ff75c8b8b3045c14
- market_B.parquet  42d28f1526f584d55b29693815c31bf19a4c443dc98af8e6caf81fc39feafed1
- taxonomy.csv  815c23cd7378ce3ac7970a5298d3ccc28b92a58b5d55987e01e855219787fe07
