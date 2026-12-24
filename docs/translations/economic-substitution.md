# Which markets compete with crypto?

*English edition of the six-page report on economic substitution and demand · 22 December 2026*

[Seven experiments and notebooks](../../experiments/economic_substitution/) · [Sources and definitions](../../experiments/economic_substitution/SOURCES.md) · [29 result tables](../../experiments/economic_substitution/results/)

## 1. The decision for the NPP

Someone seeking a speculative return might choose between crypto and stocks. Someone saving for the future might compare crypto and gold. Daily observations let us test different consequences of those choices.

All 26 comparable instruments had positive conditional associations with crypto trading activity in both periods. The 11 S&P 500 sectors retained positive signs after controlling for broad equity activity, international markets, gold and the dollar.

The association between crypto fund inflows and changes in physical gold holdings went from negative to positive. Real estate was the only sector showing negative estimates under all five timing assumptions. That estimate was imprecise and the sector flow sample covered only 59 sessions.

Keep the sectors as candidates by economic function. None showed enough evidence of aggregate daily displacement to enter the tree as an established competitive branch. We still need to observe how the same investor's demand responds to a change in the alternative's cost.

Competition depends on use, users and a shared budget. Rising overall demand can increase both volumes while one alternative takes customers from the other. Positive comovement also fails to establish complementarity. The operational test must specify a decision, measure both choices separately and examine a change in access or cost.

This retrospective study involved seven experiments, five specialist reviewers and 29 result tables. Several tests share instruments and dates. Sector ETFs capture only part of equity trading.

## 2. Speculation across all eleven sectors

The table reports partial correlations between log changes in crypto and ETF trading activity. A negative coefficient would be compatible with aggregate displacement. The crypto measure averages log changes for eight assets. ETF volume counts shares traded.

| ETF | Sector | A · 13 Apr 2020–2 Jul 2025 | B · 3 Jul 2025–18 Dec 2026 |
| --- | --- | ---: | ---: |
| XLK | Technology | 0.163 | 0.254 |
| XLY | Consumer discretionary | 0.163 | 0.152 |
| XLC | Communication services | 0.109 | 0.129 |
| XLF | Financials | 0.169 | 0.227 |
| XLI | Industrials | 0.185 | 0.238 |
| XLE | Energy | 0.124 | 0.086 |
| XLB | Materials | 0.172 | 0.221 |
| XLV | Health care | 0.139 | 0.264 |
| XLP | Consumer staples | 0.142 | 0.193 |
| XLRE | Real estate | 0.123 | 0.149 |
| XLU | Utilities | 0.107 | 0.159 |

After differencing and lags, each sector had 1,307 observations in A and 363 in B. In B, a 10% increase in XLK volume was associated with 2.03% higher crypto activity. The marginal 95% interval ran from +1.22% to +2.84%. Adding broad activity controls reduced the XLK partial correlation from 0.254 to 0.177.

Controls included five lags of both series, calendar terms, lagged VIX, and signed and absolute returns for SPY, BTC, ETH and the candidate. The joint test required a negative sign in both periods. We used HAC errors with ten lags and Holm adjustment across 26 candidates.

Period A uses a [historical sector archive](https://github.com/ovesa/SP500_Analysis_PowerBI/tree/79fd3512e98346c8fe9d4cc4f190b33f45a16c19/data/raw). Period B uses [ChartExchange](https://chartexchange.com/symbol/nyse-xlk/historical/). Transformations restart at the source change. Across 214 common dates the largest difference in reported volume was 4.56%.

[Two-period tests](../../experiments/economic_substitution/results/01_replication.csv) · [Vendor comparison](../../experiments/economic_substitution/results/01_vendor.csv) · [Controls](../../experiments/economic_substitution/results/01_robustness.csv)

## 3. Does the crypto universe matter?

The first comparison uses BTC, ETH, LTC, XRP, DOGE, BNB, ADA and SOL. We repeated it using the names available on Binance at each date without requiring them to survive through the sample end.

| Symbol | Exposure | Eight A | Eight B | Broad A | Broad B |
| --- | --- | ---: | ---: | ---: | ---: |
| SPY | US equities | 0.189 | 0.205 | 0.204 | 0.240 |
| XLK | Technology | 0.163 | 0.254 | 0.181 | 0.267 |
| XLY | Consumer discretionary | 0.163 | 0.152 | 0.231 | 0.179 |
| EEM | Emerging markets | 0.140 | 0.139 | 0.151 | 0.142 |
| NQ | Nasdaq-100 futures | 0.115 | 0.141 | 0.096 | 0.059 |
| GLD | Gold | 0.123 | 0.210 | 0.134 | 0.116 |
| HYG | High-yield credit | 0.099 | 0.145 | 0.139 | 0.183 |

These are partial correlations. The broader Binance study starts in June 2023, splits in July 2025 and ends in June 2026. Futures volumes count contracts. Fund volumes count shares.

Of 593 Binance series, 222 were active on every eligible day. We matched only the 364–448 names present on both dates in each pair of consecutive US sessions. The main test excluded the USDT self-reference and anomalous October 2024 observations. Differences and lags restarted after the gap.

No instrument had a negative association in both windows. Removing stablecoins, equally weighting individual growth rates and restoring the USDT self-reference preserved that conclusion. The scope is the local venue and its historical listings and labels.

Four lagged findings in A survived adjustment across 488 auxiliary tests. Higher energy and industrials activity preceded declines in crypto. Higher crypto activity preceded declines in technology and consumer discretionary. All four lost significance after controlling for the response series' most recent change. None replicated in B.

In B, TQQQ and SOXL had partial correlations of 0.237 and 0.216. For COIN and MSTR they were 0.424 and 0.438. Direct crypto exposure limits the latter two as independent alternatives.

[Broader replication](../../experiments/economic_substitution/results/06_replication.csv) · [Nine extensions](../../experiments/economic_substitution/results/01_extensions.csv) · [610 composition checks](../../experiments/economic_substitution/results/01_coins.csv)

## 4. Accumulating a position

ETF shares can trade repeatedly without any new share creation. Here the outcomes are net flows into BTC and ETH funds and changes in the physical gold held by GLD and GLDM.

| Window | Sessions | Tonnes of gold per additional USD 100 million of crypto flows | Marginal 95% interval |
| --- | ---: | ---: | ---: |
| Full sample | 505 | −0.031 | −0.112 to +0.049 |
| Through 22 Jul 2025 | 250 | −0.149 | −0.244 to −0.054 |
| From 23 Jul 2025 | 255 | +0.039 | −0.076 to +0.155 |
| Gold one session later | 504 | −0.078 | −0.159 to +0.002 |

The sample spans 23 July 2024 through 28 July 2026. Holdings changes also reflect expenses and settlement. None of the 15 combinations of three gold measures and five alignments passed Holm adjustment at 5%. The one-session estimate's one-sided p-value rose from 0.028 to 0.421 after adjustment. The weekly slope was −0.019 tonnes. An exploratory test found a slope change of +0.188 tonnes across subsamples, with adjusted p = 0.041.

### Net flows across the eleven sectors

From 2 January to 27 March 2026 there were 59 sessions. We excluded IBIT from the potential competitors and required at least 45 reports per instrument. Thirty-five of 50 funds met the coverage rule. The regressions retained 44–58 observations after alignment and controls.

For IBIT, the two sources correlated at 0.395 on the same date and nearly one using the next external observation. That evidence supports the convention for IBIT. Issuers may report with different delays, so the study keeps five alignments.

XLRE was the only sector with negative estimates at all five alignments. At the reference offset, an additional USD 100 million entering crypto funds coincided with USD 2.75 million less in XLRE flows. The marginal interval ran from −7.02 to +1.52 million. None of the 175 fund and timing comparisons passed Holm correction. Missing reports remained missing. Coverage may itself depend on activity.

[Gold timing](../../experiments/economic_substitution/results/03_timing.csv) · [Weekly estimates](../../experiments/economic_substitution/results/03_robustness.csv) · [Sector signs](../../experiments/economic_substitution/results/05_sector_signs.csv) · [All fund tests](../../experiments/economic_substitution/results/05_tests.csv)

## 5. Three changes in access or cost

If an alternative becomes cheaper, the predicted response is higher demand for that alternative and lower demand for its rival relative to a credible comparison.

### US equities closed while crypto kept trading

Across 45 US closures between April 2020 and December 2026, crypto activity was 14.82% below comparable open weekdays one, two or three weeks away. It rose on only 12 closures. The descriptive interval based on seven annual blocks ran from −20.40% to −6.34%.

On bank holidays with equities open, the difference was +3.84%. A longer BTC and LTC comparison covered 78 closures and gave −10.09%. Leisure time and reduced liquidity could also explain the decline.

### Vanguard expanded access to crypto funds

We compared ten sessions on each side of 2 December 2025, excluding the announcement day and preceding shortened session. Average daily BTC and ETH fund flows improved from −327.85 to −16.93 million USD. Redemptions still exceeded subscriptions. Daily changes in gold holdings rose from −0.006 to +0.868 tonnes.

The geometric mean of trading volume in IBIT and ETHA fell 28.21%. Activity fell in all eleven sector ETFs too. The test required a joint expansion in crypto activity and flows. The policy affected one platform while the data cover the broader market.

### A different quote currency for the same asset

| Binance fee change | USDC route | USDT route | Expected movement |
| --- | ---: | ---: | --- |
| Promotion begins | +445.14% | +2.64% | USDC up, USDT down |
| Promotion expires | −64.68% | +13.06% | USDC down, USDT up |

The [waiver](https://www.binance.com/en/support/announcement/detail/8f7491ddcec04b309cb7b5c7d3411e8b) ran from 10 March to 9 May 2025. The estimates compare ETH, SOL and BNB with BTC and XRP in 14-day windows. At entry, raw USDT volume fell 26.93% for the affected assets and 28.81% for controls. After adjustment only three of the four directions matched, with approximate joint p = 0.584.

The promotion targeted high-volume users and coincided with other incentives and European restrictions. Switching the execution route and changing the underlying investment are different decisions. We used UTC bar opening times in all 60 Binance files because the stored index was two days ahead.

[Closure estimates](../../experiments/economic_substitution/results/02_summary.csv) · [Access event](../../experiments/economic_substitution/results/03_event.csv) · [Sector windows](../../experiments/economic_substitution/results/07_windows.csv) · [Fee estimates](../../experiments/economic_substitution/results/04_primary.csv)

## 6. When to admit a new competitive layer

A proposed branch requires a defined economic use, access for a comparable population and evidence that both choices compete for the same resource. Let $Q_i$ measure demand for the relevant service and $c_j$ the cost of accessing its alternative. Holding other conditions fixed, gross substitution requires

$$
\frac{\partial\mathbb{E}[Q_i]}{\partial c_j}>0.
$$

A market price change may alter expectations at the same time. An external change in access cost or eligibility is a stronger source of variation.

If every parent sums comparable, disjoint children, the root share of a leaf equals the product of its conditional shares. That accounting property holds even without competition. This study evaluates the market boundary. It leaves the index's predictive value to a separate test. Speculation, accumulation and execution require different measurements. Adding contracts, fund shares, tonnes and net inflows in one denominator would obscure their economic meaning.

With anonymized trades and positions, compare eligible and unaffected accounts before and after a fee change. Track net purchases of both alternatives, external transfers, balances and exposure. This would help distinguish a portfolio shift from growth of the overall budget.

The [reproduction guide](../../experiments/economic_substitution/README.md) describes the private daily inputs and notebooks. The [source register](../../experiments/economic_substitution/SOURCES.md) records units, vintages and limitations. Other sources include the project data, Yahoo Finance, FRED, the NYSE calendar and M. A. Arnold Barroso's NPP manuscript, definition of a competitive domain and equations 2 and 11.

[BTC flows](https://farside.co.uk/bitcoin-etf-flow-all-data/) · [ETH flows](https://farside.co.uk/ethereum-etf-flow-all-data/) · [Physical gold](https://www.spdrgoldshares.com/usa/gld/) · [Sector flows](https://github.com/isaergun/etf-flows-data/blob/bb369f3f6b4f85bbf0a9c498240db71ab40bc77c/data/etf_flows.csv)
