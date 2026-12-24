# Data and measurement

The separate private archive is sufficient for a full offline replay after the dependencies in requirements.txt are installed. Each notebook embeds the analysis code. It verifies SHA-256 digests before reading any input. No original database was modified.

## Binance

- Source is the public [Binance market data service](https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1d&startTime=1796083200000&endTime=1797983999999&limit=22), endpoint /api/v3/klines. Interval 1d, UTC open times, limit 1,000. Use the two half-open millisecond ranges [1682899200000,1769299200000) and [1769299200000,1797984000000). Volume is field 7, executed trade count field 8, taker buy quote activity field 10 and close field 4 using zero-based indexing. October 2024 comes directly from the same API.
- data/candles.parquet contains 240,020 distinct (time, base, quote) observations for 327 routes, May 1 2023 to December 22 2026 inclusive. The route keys USDT, USDC, FDUSD, TUSD and BUSD define nominal dollar-equivalent turnover. A depeg can distort comparisons. For prices choose USDT when present, then the busiest available dollar route for that day. Zero activity does not supply a price. An unavailable route never gets interpolated.
- data/taxonomy.csv is the [E2 formation ranking](https://github.com/Miguithub/NPP_binance/blob/c0901c07137a3c5597fd6717529cad27553766a9/experiments/npp_e2/taxonomy.csv) with 371 names. The first 100 by June–July 2023 measured turnover remain eligible as forecast targets, with seven economic categories under three blocks. Tickers are left as listed. The sample starts August 1 after formation. Daily support can change. We avoid a survivor-only cohort but retrospective taxonomy judgments, delistings and historical API coverage still matter.
- The route inventory draws on the [E2 archive](https://github.com/Miguithub/NPP_binance/tree/main/experiments/npp_e2) monthly catalog and exchange symbol metadata. The core study conditions on this 100-name envelope.

## Other markets

- The [earlier daily market study](https://github.com/Miguithub/NPP_binance/tree/main/experiments/economic_substitution) supplied two reduced extracts from Daily2/data/market_A.parquet and Daily2/data/market_B.parquet, included under data/. The time key is a US exchange session, with no weekend or closure filling. The first source comprises 1,313 sessions from April 13 2020 through July 2 2025. The second has 369 sessions from July 3 2025 through December 18 2026. The first 34 sessions initialize histories. The analysis begins June 1 2020. The notebooks restart return histories and exclude forecast windows that cross the provider transition.
- A uses the [frozen sector ETF history](https://github.com/ovesa/SP500_Analysis_PowerBI/tree/79fd3512e98346c8fe9d4cc4f190b33f45a16c19/data/raw). B uses ChartExchange historical series, for example [XLK](https://chartexchange.com/symbol/nyse-xlk/historical/). pSPY is the broad-market closing price from the original Yahoo Finance snapshot. For sector ticker k, activity is reported share volume bk times the supplied close pk. Close adjustments and provider changes make this approximate dollar turnover. Neither unique investors nor creation/redemption flows are observed.
- We fixed three groups for the sector analysis. Cyclical contains XLB, XLE, XLF, XLI, XLY. Defensive contains XLP, XLU, XLV. The remaining group contains XLK, XLC and XLRE. The last grouping deliberately makes no assumption of a single industry. These proxies span 11 US sectors, not all world markets. The chosen categories have no independent status as economic substitutes.
- Binance and ETF volumes never enter a common denominator. A step is an exchange session for ETFs. A Binance step is a UTC calendar day. The experiment studies the two trees separately.

## E8 capacity

For each active leaf use the preceding 28 records, ending one step before the observation. The return calculation also uses the preceding close. Define Q as mean active dollar routes, P as the reciprocal of the population standard deviation of log returns plus 0.0001 inside the denominator, M as the exponential of the sum of log returns and D as $1/\sqrt{1.05-\rho^2}$, where $\rho$ is the return correlation with BTC for crypto or SPY for funds. The code handles numerically constant returns by assigning zero correlation.

Binance uses $C=Q^{0.30}P^{0.06}M^{0.47}D^{0.17}$. For US sector funds omit Q and divide the remaining exponents by 0.70. At higher nodes, average the valid capacities of active scored leaves. Normalize C across eligible siblings to form G. Compute r from measured turnover and s from its negative log. These denominators describe the observed trees. Price and coverage restrictions also affect forecast eligibility. No interpolation, artificial redistribution or Yahoo fill of missing Binance volumes enters this experiment.

## Snapshot

The four inputs in the private replication package are identical to their counterparts in the private E7 replication archive. That ZIP has SHA-256 608e8ae1b81fcdd9111d6acecaac224ba536c7ca098eea030e9369e04ba3aed2. The analysis begins from these snapshots. The source links record provenance. A live re-download may change past values. No previous study's estimated models or forecast tables are inputs to these notebooks.

## Input SHA-256

- candles.parquet  256ec4019f3fb65aba6cf49faa9d691e3d9c42c5b8856be138b8aa85a18f2e07
- market_A.parquet  40bfcc785deaad0d1bc1af648951fbb9f7b66a3e5eb01396ff75c8b8b3045c14
- market_B.parquet  42d28f1526f584d55b29693815c31bf19a4c443dc98af8e6caf81fc39feafed1
- taxonomy.csv  815c23cd7378ce3ac7970a5298d3ccc28b92a58b5d55987e01e855219787fe07
