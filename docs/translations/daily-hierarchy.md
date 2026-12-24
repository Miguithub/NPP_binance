# What survives an empirical test of nested proportionality?

*English edition of the eight-page NPP empirical research report · 21 December 2026*

[Six experiments and notebooks](../../experiments/multilayer_npp/) · [Technical methods](../../experiments/multilayer_npp/Methods.md) · [Research plan](../../experiments/multilayer_npp/protocol.md) · [Result tables](../../experiments/multilayer_npp/results/)

## 1. Findings

The hierarchy recovers observed shares. Giving it economic content requires evidence that the groups compete and that the index imposes a testable restriction.

- **Competition.** Each of two main panels contains three pairs of groups. We tested displacement in both directions. None of the 12 directions passed. An exploratory search found no qualifying tree among 315 alternatives. Intraday switching, asymmetric responses and individual substitution remain possible.
- **Prediction.** Over 546 out-of-sample days the model with signed negentropy reduced Kullback–Leibler (KL) loss by 20.82% relative to repeating yesterday's shares. Against an otherwise matched model containing order imbalance, surprisal and their interactions, adding the index raised loss by 0.092%.
- **Practical threshold.** The marginal 95% interval for incremental savings ran from −0.369% to +0.153%. Its upper end fell well below the required 1% improvement. The interval contains zero, so a small adverse effect also remains uncertain.

The two partitions fail as evidence for reciprocal daily competition. The signed-imbalance forecasting rule also failed its test. The identity remains exact, while causality and alternative resistance measures are unresolved. This study used previously observed data. Its internal plan had no public preregistration.

## 2. Identity, mechanism and forecast

The manuscript defines competition through access to a scarce resource. Two instruments assigned to one accounting denominator may serve different users and needs.

On a three-layer path, $V_0$ represents activity at a leaf and $V_3$ activity at the root. Each parent sums disjoint children in consistent units and windows. For positive volumes and interior shares, define

$$
q_k=V_{k-1}/V_k,\qquad I_k=-\ln q_k,\qquad \eta_k=g_k/I_k.
$$

Then $V_0=V_3q_1q_2q_3$ and $\sum_k I_k=\ln(V_3/V_0)$. Computing $g$ and $\eta$ from the same share with $g\ne0$ gives $\exp(-g/\eta)=q$. For a closed partition, the leaf weights $\exp(-\sum_k I_k)$ already sum to one. A common multiplier can normalize a set of potentials. Allowing a separate unrestricted residual per leaf can recover any allocation.

For the economic test, let $D$ be unexpected log growth of group B at $t$ and $Y$ log growth of group A at $t+1$. Estimate the slope of residualized $Y$ on residualized $D$ in each direction after controls $X$. Leave the current parent total unrestricted.

$$
H_{0,B\to A}:\beta_{B\to A}\geq0,\qquad H_{1,B\to A}:\beta_{B\to A}<0.
$$

The tree-level null allows at least one nonnegative slope. The alternative requires every slope to be negative. We also require stable signs and apply Holm correction at 5% within each family. This demanding test has limited power and a specific horizon.

For the forecast, sum taker-initiated buy and sell turnover within a group, then use $g=(B-S)/(B+S)$. This proxy can be negative and does not measure a firm's structural capital. As $q$ approaches one, division by surprisal amplifies noise. At $g=0$ the score is zero and $g/\eta$ is undefined. The forecast avoids inversion.

The theoretical reference is M. A. Arnold Barroso's NPP manuscript, note 4 and equations 2, 11, 16 and 19–23.

## 3. Markets and diagnostics

| Layer | Across markets | Within Binance | Proposed scarce resource |
| --- | --- | --- | --- |
| 1 | BTC vs. ALT6 | SOL vs. ADA | Crypto trading activity |
| 2 | C vs. E | SOL + ADA vs. ETH | Demand for risk |
| 3 | C + E vs. GLD | SOL + ADA + ETH vs. BTC | Trading budget |

ALT6 combines LTC, ETH, XRP, DOGE, BNB and ADA. C adds BTC. E combines SPY, EFA and EEM. GLD represents listed gold exposure. Investors can hold multiple portfolios. Treating gold as a substitute for the whole basket requires the strongest assumption.

Crypto turnover is gross reported USD activity from Yahoo Finance. A trade between two crypto assets can enter twice. Fund turnover uses unadjusted close times shares traded. Federal Reserve liquidity is a stock and stays outside the activity totals. IEF, HYG, UUP and VIX serve as controls.

The seven crypto series cover 3,328 UTC days through 19 December 2026. Matching the four principal funds gives 2,289 common sessions from 9 November 2017 through 18 December 2026 without imputation. Closing times differ. The fixed roster excludes assets with short histories.

| Log ratio | Lag-one correlation | ADF p | KPSS p | Excess kurtosis of differences | Candidate break |
| --- | ---: | ---: | ---: | ---: | --- |
| BTC / ALT6 | 0.841 | <0.001 | 0.061 | 12.23 | 9 Oct 2020 |
| C / E | 0.905 | 0.002 | <0.01 | 0.67 | 27 Mar 2019 |
| (C + E) / GLD | 0.768 | 0.002 | <0.01 | 0.26 | 31 Aug 2020 |

ADF tests a unit root and KPSS tests stationarity. With an intercept, only the first ratio is compatible with stationarity in levels on both diagnostics. Adding a trend leads KPSS to reject there as well. All three first differences are compatible with stationarity. The break date is the first observation after the Zivot–Andrews candidate intercept break. Dates depend on model specification.

Only BTC and ALT6 met the integration-order screen for Engle–Granger. The slope was 0.825 and the adjusted p-value for no cointegration was 0.00031. A long-run relationship permits joint growth and establishes neither a unit slope nor reciprocal displacement.

[Diagnostics](../../experiments/multilayer_npp/01_quality/) · [Break dates](../../experiments/multilayer_npp/results/01_breaks.csv)

## 4. Cross-market effects change sign

The table shows estimated percentage changes in the next session's growth factor per reference standard deviation of unexpected activity in the source. Each entry uses $100[\exp(\beta)-1]$. Intervals are marginal. All one-sided Holm-adjusted p-values equal one.

| Source → response | Pooled | 95% interval | 2021–22 | 2023–24 | 2025–26 |
| --- | ---: | ---: | ---: | ---: | ---: |
| BTC → ALT6 | −0.40 | −1.43 to +0.63 | −0.61 | −1.02 | +0.38 |
| ALT6 → BTC | +0.12 | −0.84 to +1.09 | +0.61 | −0.46 | +0.24 |
| C → E | −0.49 | −1.48 to +0.51 | −1.23 | −0.95 | +0.56 |
| E → C | −0.36 | −1.92 to +1.22 | +1.15 | −0.47 | −1.72 |
| C + E → GLD | +0.18 | −1.42 to +1.81 | −2.65 | +1.57 | +1.32 |
| GLD → C + E | +0.08 | −1.01 to +1.18 | −0.60 | +1.13 | −0.23 |

Two ridge regressions with piecewise linear terms and interactions generated out-of-sample residuals for the source and response. The source residual was scaled by its 2019–20 standard deviation. Twelve half-year fits used a five-session gap and delivered 1,498 evaluation dates in 2021–26. Controls included histories of both groups, calendar, prices, volatility and market conditions. HAC standard errors used ten lags, with checks at five and twenty.

The largest innovation accounted for 10.2% of squared weight in BTC → ALT6. Checks removed extremes, restricted weekdays, delayed the response and used linear controls. Price controls may absorb some of the mechanism. Common shocks, unobserved demand and reverse causality remain possible.

[Primary estimates](../../experiments/multilayer_npp/results/02_primary.csv) · [Sensitivity](../../experiments/multilayer_npp/results/02_sensitivity.csv)

## 5. Displacement within Binance

The USDT panel covers 1,126 calendar dates from June 2023 through June 2026. We removed all 31 days of October 2024 due to a known anomaly. Restarting differences and lags after the gap left 479 + 598 = 1,077 observations. Controls include seven lags, own growth, prior levels, segment and calendar terms. HAC with 14 lags respects the gap. Additional checks split the sample and clipped at the first and 99th percentiles.

| Source → response | Log slope | 95% interval | Holm p | Rotation p |
| --- | ---: | ---: | ---: | ---: |
| ADA → SOL | +0.061 | −0.023 to +0.144 | 1.000 | 0.963 |
| SOL → ADA | +0.060 | −0.029 to +0.148 | 1.000 | 0.898 |
| ETH → SOL + ADA | −0.050 | −0.133 to +0.033 | 0.722 | 0.129 |
| SOL + ADA → ETH | +0.110 | +0.025 to +0.195 | 1.000 | 0.990 |
| BTC → SOL + ADA + ETH | −0.035 | −0.143 to +0.073 | 1.000 | 0.261 |
| SOL + ADA + ETH → BTC | +0.051 | −0.064 to +0.167 | 1.000 | 0.838 |

These slopes use unstandardized log changes. The rotation diagnostic circularly shifts the source residuals within each segment across all 286,442 alignments. Its interpretation assumes approximate stability.

A 10% unexpected rise in ETH activity was associated with a −0.47% change in SOL + ADA, with a marginal interval of −1.26% to +0.32%. The reverse estimate was +1.06%, with an interval of +0.24% to +1.88%. The opposite signs fail the reciprocal test.

For ADA, AVAX, BNB, ETH, NEAR, SOL, SUI and TRX there are 35 distinct four-versus-four splits and three pairings per side. The resulting 315 balanced trees share 273 splits. We adjusted the 546 distinct directions as one family.

| Assets per side | Splits | Directions | Unadjusted p below 0.05 | Reciprocal pairs |
| --- | ---: | ---: | ---: | ---: |
| 1 | 28 | 56 | 0 | 0 |
| 2 | 210 | 420 | 2 | 0 |
| 4 | 35 | 70 | 0 | 0 |

Both nominally significant directions had a positive reverse slope. All adjusted p-values were one. A simulation recovered −0.347 for an imposed −0.35. This implementation check leaves power against small real effects uncertain.

[Within-venue estimates](../../experiments/multilayer_npp/results/04_veto.csv) · [Tree search](../../experiments/multilayer_npp/06_search/)

## 6. Forecasting tomorrow's shares

We forecast the distribution of SOL, ADA, ETH and BTC. At each node, ridge regression predicts changes in the log ratio of its children. Transform the fitted values to conditional shares and multiply along each leaf's path. The flat model estimates centered log shares directly.

Validation from April to September 2024 compared penalties of 1, 10, 100 and 1,000. Expanding training used 18 monthly refits. Every training outcome preceded that month's first forecast origin. The model required 36 continuous days through the origin and continuity to the target.

| Model | Mean KL in nats | Mean absolute share error, pp | Full model's KL saving |
| --- | ---: | ---: | ---: |
| Flat shares | 0.010888 | 2.586 | −2.916% |
| Local index | 0.010924 | 2.614 | −2.568% |
| Hierarchical history | 0.010932 | 2.601 | −2.499% |
| Index components | 0.011195 | 2.648 | −0.092% |
| Components plus index | 0.011205 | 2.650 | Reference |
| Delayed imbalance | 0.011399 | 2.674 | +1.699% |
| Persistence | 0.014152 | 2.943 | +20.823% |

The 546 target dates run from 1 January 2025 to 30 June 2026. Error is the average per asset in percentage points. Positive savings favor the full model. Activity uses base volume times the USDT close, with quote-currency turnover as a sensitivity check.

The component model contains $I$, $g$, $|g|$, $gq$, $gI$ and $g^2$ for both children at each split, plus calendar, ratio history and root size. The full model adds $g/I$. The local model restricts predictors to its own split and common context. Delayed imbalance shifts all imbalance inputs by 35 days. Any incremental gain from this deterministic transformation could reflect functional form or regularization.

[Performance](../../experiments/multilayer_npp/results/03_performance.csv) · [Tuning](../../experiments/multilayer_npp/results/03_tuning.csv)

## 7. Inference and robustness

The one-sided null for each comparator is nonpositive mean KL savings. The joint rule requires beating four comparators and sustaining the gain across half-years. We used 4,999 paired circular bootstrap draws of 14-day blocks. The tests address superiority of the full model. They do not provide adjusted tests of inferiority.

| Comparator | Saving | Marginal 95% interval | Holm p |
| --- | ---: | ---: | ---: |
| Persistence | +20.823% | +14.584% to +26.158% | 0.0016 |
| Flat shares | −2.916% | −5.711% to −0.401% | 1.0000 |
| Local index | −2.568% | −4.361% to −0.510% | 1.0000 |
| Components | −0.092% | −0.369% to +0.153% | 1.0000 |

| Sensitivity against matched components | Saving |
| --- | ---: |
| First half of 2025 | +0.053% |
| Second half of 2025 | −0.308% |
| First half of 2026 | −0.118% |
| 28 extreme days | +0.090% |
| Quote-currency turnover | −0.083% |
| Single day seven days ahead | +0.009% |

The rows overlap. Extreme days are the largest 5% of absolute log changes in root volume, identified retrospectively. The model improved in five of 18 months. Upper confidence limits against components were +0.184% and +0.112% for seven- and 28-day blocks. The full model lost to its matched components on all 15 binary trees. The chosen tree ranked 12th by KL.

The KL chain rule weights each split's error by its actual parent share. The three full-model contributions were 0.001416, 0.003782 and 0.006007 nats. All three exceeded their component-model counterparts. The split against ETH accounted for 55.2% of the excess loss.

For SOL, the nominal 90% interval used the latest 90 known errors. Empirical coverage across 455 days was 92.09% with mean width 9.65 percentage points. The flat model achieved 91.21% with width 9.32 points. The 14-lag Ljung–Box test of signed SOL errors gave p = 0.163 for the full model. Interval performance depends on the stability of temporal dependence.

[Paired tests](../../experiments/multilayer_npp/results/03_paired.csv) · [Layer decomposition](../../experiments/multilayer_npp/results/03_levels.csv) · [Interval estimates](../../experiments/multilayer_npp/results/03_intervals.csv)

## 8. Gaining share while activity falls

We examined the [SEC decision on 10 January 2024](https://www.sec.gov/files/rules/sro/nysearca/2024/34-99306.pdf). We excluded the announcement day and compared geometric means across ten sessions on each side, 26 December 2023 through 9 January 2024 and 11 through 25 January 2024.

| Ratio | Numerator | Other branch | Ratio change | Historical percentile |
| --- | ---: | ---: | ---: | ---: |
| BTC / ALT6 | −15.90% | −8.32% | −8.27% | 24.75 |
| C / E | −13.70% | −7.11% | −7.10% | 37.79 |
| (C + E) / GLD | −9.79% | +0.89% | −10.59% | 33.44 |

The 299 historical Wednesday windows overlap. Their percentiles are descriptive. BTC / ALT6 fell 19.75% over five-session windows and rose 6.28% over twenty. In the latter comparison BTC volume fell 15.24% and ALT6 fell 20.25%. BTC gained relative ground by declining less.

All three ratios had risen before the event. The [false announcement on 9 January](https://www.sec.gov/newsroom/speeches-statements/gensler-x-account) and [inflation release on 11 January](https://www.bls.gov/news.release/archives/cpi_01112024.htm) complicate interpretation. Omitting 9 January changes the GLD comparison from +0.89% to −3.96%. Direct effects on access, hedging and platform selection undermine an instrumental-variable exclusion restriction.

A stronger test would randomize fee discounts among traders with access to both markets, alternate the treated side and measure absolute activity inside and outside the platform against untreated groups. Specify horizons, minimum effects, power and spillovers in advance. Observational work would require an external fee reform and comparable groups. This study lacks matched treatment data for Rosenbaum bounds and geographic identifiers for regional replication.

[Event results](../../experiments/multilayer_npp/results/05_summary.csv) · [Market data](../../experiments/market_data/) · [VIX](https://fred.stlouisfed.org/series/VIXCLS) · [Temporal double machine learning](https://doi.org/10.1093/ectj/utag019) · [Predictive evaluation](https://doi.org/10.1111/j.1468-0262.2006.00718.x)

Inputs came from the project's June 2023–June 2026 daily Binance panel and the Yahoo Finance and FRED snapshots. The cited methodological papers informed the design. The experiment uses its own estimators.
