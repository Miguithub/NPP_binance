# Does a nested turnover hierarchy reveal competition?

**Neither proposed hierarchy met the daily competition criterion.** Across two panels, none of 12 directional tests passed. An exploratory search found no eligible tree among 315 alternatives. In a separate forecast test, adding the signed negentropy index to a model that already used its ingredients raised mean prediction loss by 0.092% over 546 days. The uncertainty interval includes zero.

This retrospective study tests two specific hypotheses about the Nested Proportionality Principle (NPP). Do sibling markets displace one another's trading activity? Does the index help predict the next day's distribution of turnover? The [research plan](protocol.md) sets out the decision rules. The panels share assets and dates, so their results are dependent.

## What the accounting identity establishes

Let $V_{i,0}$ denote turnover at leaf $i$ and $V_{i,K}$ turnover at its root. Each parent sums disjoint children measured in the same units and time interval. Along a path of positive volumes,

$$
q_{ik}=\frac{V_{i,k-1}}{V_{i,k}},\qquad I_{ik}=-\ln q_{ik},\qquad
\frac{V_{i,0}}{V_{i,K}}=\prod_{k=1}^{K}q_{ik}=\exp\left(-\sum_{k=1}^{K}I_{ik}\right).
$$

The path product reproduces the observed share for any such partition. It supplies no evidence that the same traders allocate a scarce budget across the two branches. To test that proposition, we examine changes in each branch's absolute turnover without conditioning on the contemporaneous parent total.

| Split | Across markets | Within Binance |
| --- | --- | --- |
| 1 | BTC vs. ALT6 | SOL vs. ADA |
| 2 | Crypto vs. equity ETFs | SOL + ADA vs. ETH |
| 3 | Crypto + equity ETFs vs. GLD | SOL + ADA + ETH vs. BTC |

ALT6 combines LTC, ETH, XRP, DOGE, BNB and ADA. Crypto adds BTC. The equity basket combines SPY, EFA and EEM. GLD represents gold exposure through an ETF. Reported crypto turnover can count both sides of a cross-asset trade. ETF turnover uses closing price times shares traded. Basket sums describe gross activity and can exceed the capital committed.

## 01 · Are the series comparable over time?

The [data audit](01_quality/) matched seven daily crypto series to **2,289 US sessions** from 9 November 2017 through 18 December 2026 without imputation. A UTC day and a US trading session with the same date end at different times. A fixed list of coins also favors assets with long trading histories.

The first differences of all three log turnover ratios were compatible with stationarity under both ADF and KPSS diagnostics. In levels, only BTC relative to ALT6 passed both checks with an intercept, and that conclusion changed when we included a trend. Only BTC and ALT6 met the integration-order criteria for interpreting the Engle–Granger test. Its fitted slope was 0.825 and the Holm-adjusted p-value for no cointegration was 0.00031. Long-run co-movement leaves the direction of substitution unresolved.

[Coverage](results/01_coverage.csv) · [Stationarity](results/01_stationarity.csv) · [Breaks](results/01_breaks.csv) · [Cointegration](results/01_engle_granger.csv)

## 02 · Does activity move from one market to another?

For each direction $B\to A$, the [cross-market test](02_competition/) projects next-session log growth in $A$ on current log growth in $B$ after residualizing both series against controls. Forward ridge fits use past observations, with a five-session gap before each evaluation block. We test $H_0:\beta_{B\to A}\geq 0$ against $H_1:\beta_{B\to A}<0$ using HAC standard errors with ten lags. All six directions must pass Holm at 5% and retain negative signs across periods.

Across 1,498 test sessions, a one-standard-deviation crypto innovation, scaled to 2019–2020, predicted a **0.49% lower equity turnover growth factor**. The marginal 95% interval ranged from −1.48% to +0.51%. The estimate shifted from −1.23% in 2021–2022 to −0.95% in 2023–2024 and +0.56% in 2025–2026. All six directions changed sign across periods. Each adjusted p-value was 1.

[Primary estimates](results/02_primary.csv) · [Period and control checks](results/02_sensitivity.csv)

## 03 · Does signed negentropy improve forecasts?

The [forecast experiment](03_forecast/) aggregates taker-initiated buys $B$ and sells $S$ within each child. It uses signed imbalance $g=(B-S)/(B+S)$ and the index $\eta=g/I$ for $0<q<1$. Near $q=1$, small changes in the share can strongly affect the ratio. The forecast never inverts $\eta$.

Ridge models predict changes in each split's log turnover ratio. A logistic transformation gives conditional shares, which multiply along paths to yield the next day's four-asset distribution. The matched model includes surprisal, imbalance, its magnitude, interactions, history and calendar controls. Adding $\eta$ changes the functional form while preserving the underlying information.

We tuned penalties on April–September 2024, excluded October 2024 and all windows crossing it, then refit monthly using only outcomes available before each month's first forecast origin. The holdout covers 1 January 2025 through 30 June 2026. We score distributions with $D_{\mathrm{KL}}(p\Vert\hat p)=\sum_i p_i\ln(p_i/\hat p_i)$. Lower loss is better.

| Model | Mean KL in nats | Relative loss reduction from using the full model | Marginal 95% interval |
| --- | ---: | ---: | ---: |
| Repeat yesterday's shares | 0.014152 | +20.823% | +14.584% to +26.158% |
| Flat share model | 0.010888 | −2.916% | −5.711% to −0.401% |
| Local model with the index | 0.010924 | −2.568% | −4.361% to −0.510% |
| Matched ingredients | 0.011195 | −0.092% | −0.369% to +0.153% |
| Full model with the index | 0.011205 | Reference | — |

Only the comparison with persistence passed the one-sided Holm test across four benchmarks. We used 4,999 paired circular bootstrap draws with 14-day blocks. The upper bound against matched ingredients stayed below the 1% practical threshold with 7-, 14- and 28-day blocks. The index improved on its ingredients in only five of 18 months. It increased pooled loss in all 15 possible four-leaf trees. These percentages measure predictive loss, with no interpretation as investment returns.

[Forecast scores](results/03_performance.csv) · [Paired inference](results/03_paired.csv) · [Tree comparisons](results/03_topologies.csv) · [Interval coverage](results/03_intervals.csv)

## 04 · Does the conclusion change within one venue?

The [Binance test](04_veto/) used 1,077 usable daily observations across June 2023–September 2024 and November 2024–June 2026. Lags restart at the gap. This design requires negative effects in both directions at every split, stable signs across periods and after tail clipping, and support from within-segment circular shifts and Holm-adjusted tests.

The strongest negative estimate ran from ETH to SOL + ADA. The log-growth slope was −0.050 with a 95% interval of −0.133 to +0.033. The reverse slope was +0.110. None of the three pairs passed the reciprocal criterion.

[Directional estimates](results/04_veto.csv) · [Sensitivity checks](results/04_sensitivity.csv)

## 05 · Can a rising share hide declining activity?

The [ETF event study](05_event/) compares geometric mean turnover before and after the [10 January 2024 US spot bitcoin approval order](https://www.sec.gov/files/rules/sro/nysearca/2024/34-99306.pdf), excluding the announcement date. The BTC-to-ALT6 ratio fell 19.75% over five-session windows and 8.27% over ten-session windows. Over twenty sessions it rose 6.28% as BTC turnover fell 15.24% and ALT6 turnover fell 20.25%.

The ratio improved because BTC activity declined less. Anticipation, a [false announcement](https://www.sec.gov/newsroom/speeches-statements/gensler-x-account) and a [US inflation release](https://www.bls.gov/news.release/archives/cpi_01112024.htm) complicate attribution. The historical Wednesday windows overlap, so their ranks are descriptive.

[Event estimates](results/05_summary.csv) · [Alternative windows](results/05_contrasts.csv)

## 06 · Could another hierarchy pass?

The [exploratory search](06_search/) enumerated all 315 balanced binary trees over ADA, AVAX, BNB, ETH, NEAR, SOL, SUI and TRX. Deduplicating shared branches left 273 sibling comparisons and 546 directions. Just two directions passed an unadjusted 5% test. Neither had support in reverse. No tree passed even before adjustment. A simulation recovered a slope of −0.347 when the imposed effect was −0.350. That check leaves power against small effects uncertain.

[Search results](results/06_summary.csv) · [Tree survival](results/06_survival.csv) · [Simulation](results/06_simulation.csv)

## What could change the conclusion?

These tests rule out treating either proposed hierarchy as established evidence of stable, reciprocal daily displacement. Asymmetric substitution, intraday switching, other resistance factors and investor-specific effects remain open. A stronger design would randomly assign fee discounts to comparable traders eligible for both alternatives. Measuring activity on both sides and across venues would help distinguish a portfolio change from a switch in execution venue.

[Study guide and replication instructions](README.md)
