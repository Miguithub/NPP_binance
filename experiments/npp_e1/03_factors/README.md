# 03 · Which resistance factors survive changes in the ranking?

[PDF brief](03_factors.pdf) · [Python notebook](03_factors.ipynb) · [Study guide](../README.md)

[Notebook](03_factors.ipynb) · [Factor calculations](run.py) · [Node-level aggregation](paths.py) · [All scores](results/factor_scores.csv) · [Decision table](results/selection.csv)

**For NPP(1,1), retain relative trade counts as the original comparison factor.** A concave transform of trailing turnover is a promising exploratory alternative. For **NPP(2,1)** the most stable eligible development choice used trailing turnover, but it missed the second-period criteria at the outer node. Keep that specification provisional. All path identities passed, including the cases in which a ranking failed.

## Three different questions

1. **Does the path reconstruct BTC?** For the child at edge $k$ let $r_k=Y_p(k)=V_{k-1}/V_k$. Given a positive endowment $c$, compute $G_{r,k}=c_k/\sum_{j\in siblings}c_j$, including the child in the sum. Its score is $\eta_k=G_{r,k}/[-\ln(r_k)]$.
2. **How much does G move?** Measure total variation between successive normalized resistance vectors, $\frac12\sum_i|G_{it}-G_{i,t-1}|$, with zero mass outside the eligible set. For two levels use the larger of the two mean distances. The distance from the equal vector guards against a constant winning solely through smoothness.
3. **Does the ranking move coherently?** Compare the order of scores with same-day quote turnover and compare changes in percentile ranks over seven days. Record the winner on days when the reference leader changes. Forecasting later turnover is a separate diagnostic.

For $p$ nested parents and $q=1$ resistance input, the interior identity is

$$
\frac{V_0}{V_p}=\prod_{k=1}^{p} r_k
=\exp\left(-\sum_{k=1}^{p}\frac{G_{r,k}}{\eta_k}\right).
$$

The numerator cancels in the last expression. Across 20 specifications and 977 dates the largest BTC error in the [one- and two-level checks](results/identity.csv) was below $3\times10^{-16}$. Each edge has its own score. A scalar path ranking would require an additional definition. At zero share a bounded numerator gives a zero limit. At monopoly a positive numerator yields a divergent score. Zero endowment with zero score does not admit the ratio inversion.

## Data and support

Use Binance UTC days in chronological order, June 2023 through June 2026. Require active, observed, positive base volume times close ($y$) and positive quote turnover ($T$). Exclude USDT itself, the entire simulated October 2024 and every rolling history that crosses it. On a common panel require the inputs needed for every formula, positive counts and both flow sides, all eight anchors and at least 90% of that day's eligible venue activity. The eight anchors are BTC, ETH, SOL, BNB, XRP, DOGE, ADA and LTC.

| Period | Eligible days | Eligible labels per day | Median retained venue activity |
| --- | ---: | ---: | ---: |
| Development, June 2023–December 2024 | 480 of 580 | 362–384 | 97.40% |
| Evaluation, January 2025–June 2026 | 497 of 546 | 379–444 | 97.97% |

Within the covered simplex, recompute both types of shares on the same eligible names. The [coverage table](results/coverage.csv) refers only to measured Binance activity. A listing may need four weeks to enter. Rushes into new listings can cause a date to fail coverage.

## Translating the five-minute logic

The project source is the function `local_features` in `Vars_2Orden_1generacion_11-2024_01_2026.ipynb` and the resistance-share normalization in the engineering notebook. The analysis uses daily histories. Four weeks is an implementation choice. Temporal smoothing does not add an economic layer. We follow the definitions in M. A. Arnold Barroso's NPP working manuscript, equations 2–8 and 10–16.

Let $C$ be the trade count proxy, $R$ relative price range, $L$ the illiquidity proxy, $B,S$ buyer and seller initiated turnover, $A$ the trading flag and $V$ physical volume. For each row below the endowment is normalized across eligible siblings. Each specification uses a single defined resistance measure. A raw measure can have several ingredients. No weighted combination of independently selected Gs enters a score.

| Label | Raw endowment or comparison |
| --- | --- |
| A_rel | $C$ |
| ABS, ABS_S | $\log(1+C)/R$ or $\log(1+S)/R$ |
| RLIQ, RLIQ_S | The corresponding log numerator divided by $1+\log(1+L)$ |
| BIL | $2\min(B,S)/(B+S)$, the bilaterality feature. The ETF with the same ticker belongs to study 02. |
| AST_S | $S/C$, seller-initiated quote turnover per recorded trade |
| VSTAB | $\exp[-MAD_{28}(\Delta\log V)]$ |
| CA | Exponentially weighted activity flag with span 28 and a restart after October |
| logC, C28, USD28 | Log count, prior 28-day mean count or prior 28-day mean $y$ in USDT |
| uniform, current_y | Equal resistance among siblings and a current-volume benchmark |
| Cpow, Y28pow | Exploratory powers $1/8,1/4,1/2$ of current count or prior mean $y$ |

The original composite pressure variable combines standardized indicators, and several other features can be signed. They require separate modeling choices for a nonnegative one-factor simplex.

## What the evaluation found

The initial development screen requires mean cross-sectional Spearman agreement at least 0.80, mean distance from uniform at least 0.05, and correlation of changes in percentile rank at least 0.50 at the first edge. We minimize G variation among eligible alternatives. Both nodes must meet the first two criteria for $p=2$. These are retrospective screening choices. The [sensitivity table](results/sensitivity.csv) varies the dispersion floor. A binary split gets a leader-change test instead of a rank-change correlation, which can be undefined or mechanical with two alternatives.

| Venue factor | Mean daily G variation | Same-day agreement | Weekly rank-change correlation | Correct on 135 leadership changes |
| --- | ---: | ---: | ---: | ---: |
| AST_S, development choice | 0.14085 | 0.697 | 0.544 | 20.0% |
| A_rel | 0.14061 | 0.915 | 0.900 | 47.4% |
| USD28 | 0.00903 | 0.886 | 0.412 | 55.6% |
| Y28pow0.125, exploratory | 0.00284 | 0.965 | 0.930 | 75.6% |
| Equal G, order identical to share | 0.00097 | 1.000 after rounding | 0.999 | 97.0% |

**NPP(1,1).** AST_S won the development screen but fell below 0.80 later. A_rel met the screens in both windows and is the original fallback. Its leader-change accuracy leaves substantial errors. The stable exploratory alternative takes $c_{it}=(\sum_{d=1}^{28}y_{i,t-d}/28)^{1/8}$. This power compresses scale differences. It was examined after seeing evaluation results and needs a fresh sample. [Half-year checks](results/half_years.csv) and [daily BTC series](results/btc_exploratory.csv) show the underlying variation.

**NPP(2,1).** The inner comparison ranks BTC within the eight. The upper comparison ranks the eight together against the remaining covered labels. The development choice USD28 had evaluation variation of 0.00441 inside and 0.00272 above. Outer agreement was 0.7988 and distance from equal resistance 0.0338. Both missed the chosen thresholds. It identified the new leader in 79.3% of 121 upper-level switches. No two-level specification in this initial design cleared all screens in both periods. See [BTC edge scores](results/btc_history.csv).

The initial design sums leaf endowments at the upper level. For a nonlinear measure that can reward a branch simply for containing many labels. In a [separate calculation](results/node_first.csv), aggregate turnover at each child before applying the power. For example, with exponent 1/8 after October the eight-versus-rest ranking identified 93.8% of 130 changes. Current share identified 97.7%. Mean distance of the upper G from equal weights was only 0.0049. Strong agreement here largely follows the share itself.

## Cross-market transfer and falsification

For [external BTC paths](results/btc_node_first.csv), first convert daily USDT to USD. Apply the same prior-mean power to each covered asset and to the aggregate venue and alternative ETF separately. Use common US sessions. On 221 scored observations after 28 prior sessions, the 1/8 version identified 20 of 20 leader changes against GLD and 13 of 14 against SLV. Raw share matched all 34. XLK, QQQ and BIL had **zero switches**. There is no switching evidence in a perfect hit rate on those panels.

The same-day comparison is partly mechanical because $y$ and $T$ measure the same trades. Over 418 eligible evaluation origins, Spearman agreement with the **following seven days** averaged 0.85146 for current share, 0.87642 for the exploratory index and 0.87673 for a geometric blend of current and prior-mean shares. The index trailed the blend by 0.00032. The [matched benchmark](results/matched_control.csv) shows that smoothing suffices to explain the apparent forecast improvement. The 999 circular bootstrap draws use blocks of 14 eligible observations, compressing calendar gaps. These intervals are descriptive and do not correct for model selection.

The [separate October test](results/october_ranking.csv) compared 41 names against their recovered quote volume. Under the Yahoo scenario the 1/8 transform raised top-ten recall from 82.9% to 86.5%. Four NEIRO asset-days had zero simulated weight. With actual candles, share alone reached 99.7% and the index 96.1%. No inferred October row contributes to the factor screen.

## Reproduce

Use [the study setup](../README.md), then run `python run.py` and `python paths.py`. The first module reads the original wide daily panel. The second uses both October scenarios, normalized candles, the USDT quote, `market_B.parquet` and `silver.csv`. The portable notebook contains both modules. The published tables came from the Python scripts.
