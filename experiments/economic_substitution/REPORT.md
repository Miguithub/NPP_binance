# Which markets compete with crypto?

**Decision for the Nested Proportionality Principle (NPP).** Keep the proposed cross-market layer open. All 26 instruments in the main comparison had positive conditional associations with crypto trading in both periods. The fund data tell a less uniform story. Real estate was the only sector with negative flow estimates under all five date alignments, but its reference interval included zero. The gold estimate changed sign across periods.

These seven retrospective experiments test whether displacement is visible in aggregate daily data. They cannot rule out investors switching between markets while total demand grows.

[Reproduction instructions](README.md) · [Sources and measurement](SOURCES.md) · [Results](results/)

## What qualifies as a substitute?

Consider investors who can use either market for the same purpose and draw on a common budget. Let $Q_i$ be demand for service $i$, $c_j$ the effective cost of access to alternative $j$, and $X$ the relevant budget and other conditions held fixed. Gross substitution requires a positive response to an exogenous cost increase.

$$
\frac{\partial \mathbb{E}[Q_i\mid X]}{\partial c_j}>0.
$$

A fee change can alter trading costs. A change in an asset's price can also alter expected returns. The experiments therefore distinguish **trading activity**, **net accumulation** and **execution route**. One investor can switch from USDT to USDC to buy exactly the same asset. ETF shares can trade repeatedly without any net creation of shares.

For positive, comparable volumes with disjoint children, the identity $V_i/V_R=(V_i/V_P)(V_P/V_R)$ holds for any parent $P$ between a leaf $i$ and root $R$. It cannot establish competition. Combining ETF shares, futures contracts, physical tonnes and signed fund flows into one denominator would make the resulting shares hard to interpret. This study tests the economic boundary of the NPP. It leaves the predictive performance of the negentropy index outside its scope.

## Trading activity

### [01 · Cross-market comparison](01_markets/01_markets.ipynb)

The fixed basket C8 measures the geometric mean of reported USD trading volumes for BTC, ETH, LTC, XRP, DOGE, BNB, ADA and SOL. We compare changes in its log volume with each of 11 sector ETFs and 15 other instruments covering equities, commodities, credit, government debt, the dollar and index futures.

| Sample | First and last US sessions | Sessions | Usable observations per sector |
| --- | --- | ---: | ---: |
| A | 13 Apr 2020 – 2 Jul 2025 | 1,313 | 1,307 |
| B | 3 Jul 2025 – 18 Dec 2026 | 369 | 363 |

The sector data provider changes at the boundary. We restart differences and lags there. Across 214 overlapping sessions, the largest absolute [volume discrepancy](results/01_vendor.csv) was 4.56%. Crypto days use UTC, so matching date labels does not align trading hours exactly.

For each market, the partial correlation removes calendar effects, five lags of both growth rates, lagged VIX measures and contemporaneous signed and absolute returns for SPY, BTC, ETH and the candidate. The directional test requires a negative association in **both** samples. We take the larger of the two one-sided p-values, use heteroskedasticity and autocorrelation consistent standard errors with ten lags, and apply Holm's correction across 26 candidates.

**None passed.** All 11 sector correlations stayed positive after adding controls for broader trading activity. In B, 10% more technology ETF volume coincided with 2.03% more C8 activity, with a pointwise 95% interval of 1.22% to 2.84%. The partial correlation fell from 0.254 to 0.177 with the extra controls. These estimates describe comovement. They cannot identify the response to an external cost change.

Four lagged associations survived Holm correction across 488 auxiliary comparisons in A. Higher energy and industrials activity preceded lower crypto activity, while higher crypto activity preceded lower technology and consumer discretionary activity. All four lost significance after controlling for the responding series' latest change. None replicated in B. Nine additional instruments were available only in B, including leveraged ETFs and crypto-linked equities.

[Main estimates](results/01_estimates.csv) · [Two-period tests](results/01_replication.csv) · [Sensitivity checks](results/01_robustness.csv) · [Additional instruments](results/01_extensions.csv)

### [06 · A broader crypto universe](06_breadth/06_breadth.ipynb)

The Binance panel covers June 2023 through June 2026. Of 593 series, 222 were active on every eligible day. For each pair of adjacent US sessions, we computed growth in total activity using only the 364–448 names observed on both dates. This avoids requiring every asset to survive the entire sample. We excluded the USDT self-reference and anomalous October 2024 observations, restarting differences and lags after the gap.

**No candidate had negative correlations in both windows.** The conclusion held when excluding stablecoin labels, equally weighting individual log changes and restoring the USDT self-reference. This is a robustness check on a shorter, overlapping sample from one venue. The fixed and broader baskets share the same external market references.

[Universe coverage](results/06_universe.csv) · [Replication and alternative constructions](results/06_replication.csv)

### Sector results across measures

![Partial volume correlations and sector flows per USD 100 million of additional crypto fund flows. Horizontal bars show pointwise 95% intervals.](sectors.svg)

The first four numeric columns are partial correlations of trading activity from experiments 01 and 06. The last two show net sector fund flows in USD millions per additional USD 100 million of crypto fund flows, using the reference alignment in experiment 05. The intervals are pointwise. Each sector ETF represents one vehicle within its sector.

| Sector | ETF | C8 A | C8 B | Broad A | Broad B | Flow slope | 95% interval |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Materials | XLB | 0.172 | 0.221 | 0.168 | 0.224 | −6.22 | −13.60 to 1.16 |
| Communication services | XLC | 0.109 | 0.129 | 0.198 | 0.203 | 8.54 | 3.34 to 13.73 |
| Energy | XLE | 0.124 | 0.086 | 0.122 | 0.125 | 16.24 | −9.01 to 41.48 |
| Financials | XLF | 0.169 | 0.227 | 0.200 | 0.228 | 2.22 | −11.77 to 16.20 |
| Industrials | XLI | 0.185 | 0.238 | 0.245 | 0.243 | 2.71 | −3.37 to 8.79 |
| Technology | XLK | 0.163 | 0.254 | 0.181 | 0.267 | −2.95 | −15.34 to 9.44 |
| Consumer staples | XLP | 0.142 | 0.193 | 0.170 | 0.286 | 3.83 | −4.93 to 12.59 |
| Real estate | XLRE | 0.123 | 0.149 | 0.129 | 0.147 | −2.75 | −7.02 to 1.52 |
| Utilities | XLU | 0.107 | 0.159 | 0.105 | 0.166 | −2.64 | −9.95 to 4.66 |
| Health care | XLV | 0.139 | 0.264 | 0.152 | 0.305 | 6.36 | −6.64 to 19.36 |
| Consumer discretionary | XLY | 0.163 | 0.152 | 0.231 | 0.179 | 3.34 | −7.96 to 14.65 |

## Net accumulation

### [03 · Crypto funds and physical gold](03_accumulation/03_accumulation.ipynb)

We regress the change in physical gold held by GLD and GLDM on combined net flows into US spot BTC and ETH funds, controlling for market conditions. The sample runs from 23 July 2024 to 28 July 2026. Gold balances can also change through settlement and expenses.

| Comparison | Sessions | Tonnes per additional USD 100 million | Pointwise 95% interval |
| --- | ---: | ---: | ---: |
| Same session, full sample | 505 | −0.031 | −0.112 to 0.049 |
| Through 22 Jul 2025 | 250 | −0.149 | −0.244 to −0.054 |
| From 23 Jul 2025 | 255 | 0.039 | −0.076 to 0.155 |
| Gold one session later | 504 | −0.078 | −0.159 to 0.002 |

None of the 15 combinations of three gold measures and five timing conventions survived Holm correction at 5%. The one-session lead of crypto flows had a one-sided p-value of 0.028 before correction and 0.421 afterward. A separate exploratory test found a slope change of +0.188 tonnes between periods, with p = 0.041 after adjusting for three measures. The evidence points to instability in the association.

[Timing tests](results/03_timing.csv) · [Subsamples and weekly estimates](results/03_robustness.csv) · [Stability test](results/03_stability.csv)

### [05 · Sector and crypto fund flows](05_sector_flows/05_sector_flows.ipynb)

Between 2 January and 27 March 2026, 35 of 50 candidate funds had observations for at least 45 of 59 sessions. The regressions used 44–58 observations each. Missing reports remained missing, which may favor days with greater activity.

For IBIT, the correlation between two data sources rose from 0.395 on matching dates to nearly 1 when comparing the next session's external estimate with the current Farside figure. That check supports the reference offset for IBIT alone. We retained five alignments for every candidate and excluded IBIT from the competing funds.

**None of the 175 one-sided tests survived Holm correction at 5%.** Real estate was the only sector with negative estimates in all five alignments. Its reference estimate of −2.75 million USD rests on 56 observations. A longer independent series would help distinguish a persistent effect from sampling variation.

[Fund coverage](results/05_coverage.csv) · [Date validation](results/05_timing.csv) · [Sector signs](results/05_sector_signs.csv) · [All estimates](results/05_tests.csv)

## Access and trading costs

### [02 · US exchange closures](02_access/02_access.ipynb)

If US closures redirect enough speculation to increase global crypto activity, C8 should rise relative to comparable open weekdays. We matched 45 closures to the same weekdays one, two or three weeks away. Activity rose on 12 dates. The average log contrast translated into a **14.82% decline**, with a descriptive interval of −20.40% to −6.34% based on seven annual blocks. The contrast was +3.84% on bank holidays with equity markets open. Holidays also change leisure time and liquidity, so the comparison cannot isolate market access.

The seven annual blocks allow only 128 sign patterns. Even the smallest attainable one-sided p-value, 1/128, exceeds the first Holm cutoff of 0.05/9 in the nine-test family. The sign and size of the observed contrast are more informative here than the adjusted rejection count.

[Closure estimates](results/02_summary.csv) · [Sensitivity checks](results/02_sensitivity.csv)

### [04 · Binance fee waiver](04_routes/04_routes.ipynb)

From 10 March to 9 May 2025, selected high-volume users received a USDC fee waiver for ETH, SOL and BNB. We compared 14-day windows around entry and expiry against BTC and XRP trading in the same quote currencies. We used candle opening times in UTC after detecting a two-day offset in the stored index.

| Policy change | Adjusted USDC volume | Adjusted USDT volume | Expected directions |
| --- | ---: | ---: | --- |
| Waiver begins | +445.14% | +2.64% | USDC up, USDT down |
| Waiver expires | −64.68% | +13.06% | USDC down, USDT up |

At entry, raw USDT volume fell 26.93% in the exposed group and 28.81% in the comparison group. Adjustment reversed the apparent decline. Only three of four signs matched the prediction, with an approximate joint p-value of 0.584. Concurrent incentives, European restrictions and selective eligibility complicate causal interpretation.

[Route estimates](results/04_primary.csv) · [Joint decision](results/04_decision.csv) · [Alternative specifications](results/04_checks.csv)

### [07 · Expanded access through Vanguard](07_access_sectors/07_access_sectors.ipynb)

We compared ten sessions before and after the platform opened access on 2 December 2025, omitting the announcement date and preceding shortened session. Net BTC and ETH fund flows improved from −327.85 to −16.93 million USD per session. Redemptions still exceeded subscriptions. Average daily changes in gold holdings moved from −0.006 to +0.868 tonnes.

Trading in IBIT and ETHA, measured by geometric mean volume, fell 28.21%. All 11 sector ETFs also traded less. The required increase in crypto activity alongside lower sector activity did not occur. The policy affected one platform, while the observations cover the wider market. Experiments 03 and 07 share this event.

[Flow comparison](results/03_event.csv) · [Sector windows](results/07_windows.csv) · [Persistence](results/07_persistence.csv)

## What would change the decision?

An externally imposed fee or eligibility change with anonymized account data would allow a direct comparison of eligible and similar ineligible investors. Check pre-event trends, measure net purchases of both alternatives, and track deposits, withdrawals, balances and total exposure. A rise in purchases of the cheaper alternative accompanied by a decline in its rival within the same budget would provide stronger evidence of substitution. Replication under a second independent change would justify reconsidering the proposed branch.
