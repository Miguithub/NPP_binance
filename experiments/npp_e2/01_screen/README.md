# 01 · Does separating the layers improve a seven-day share forecast?

[PDF brief](01_screen.pdf)

[Notebook](01_screen.ipynb) · [All 20 fits](results/validation.csv) · [Decision record](LOCK.md) · [Study guide](../README.md)

**NPP(3,3) with trade count, bilateral balance and observed age had the lowest validation error.** Its gain was 0.317% against M0 and 0.261% against a randomized tree. No specification reached 1% against M0. The design selects the lowest M2 error for the next test even if the gain is small.

## Economic hierarchy

Form the top 100 by aggregate observed activity in June and July 2023. They represented 90.91% of activity then. Assign each to one of seven categories inside money, infrastructure or applications. Preserve all other activity in a residual block split into ranks 101–200 and the remainder. These are accounting groups. Some assets disappear, change ticker or change use. The classification is retrospective, frozen for this comparison and open to challenge. See the [membership rationale](../TAXONOMY.md) and [formation ranking](../taxonomy.csv).

- At two levels the path is asset → category → covered venue.
- At three levels the path is asset → category → block → covered venue.

Require at least five scoreable assets per terminal category, including residual categories, on the real and randomized trees. Each block has at least two categories. Requiring five categories under each of three blocks would impose a different taxonomy. The smallest eligible asset group in validation had six members on the real tree and seven on the randomized tree. Compare only the fixed 100 as forecast targets. Later arrivals remain in the denominator. The [coverage series](results/eligibility.csv) shows who can enter each day.

## From market activity to local scores

Let $v_i$ denote base quantity times the selected pair's closing price in USDT equivalents. For child $i$ at split $k$, compute $r_{ik}=v_i/\sum_{j\in P_k}v_j$ using all measured activity. Write $s_{ik}=-\ln r_{ik}$. The venue share is $r_i=\prod_{k=1}^{p}r_{ik}$. Hence $\sum_k s_{ik}=-\ln r_i$. Summing surprises discards the intermediate parents. Features below keep the layers separate. Higher nodes carry the same information for children on a shared path.

Use the 28 days ending at $t-1$ to build four positive inputs per child.

| Factor | Construction | Main limitation |
| --- | --- | --- |
| C | Total trades on the daily selected routes. | Trades do not identify distinct traders. |
| B | $2\min(U,D)/(U+D)$ where $U,D$ sum buyer- and seller-initiated quote activity. | Orders may be split. |
| Q | Average number of distinct quote currencies with a prior published monthly spot archive. | A listed archive does not prove daily trading. |
| A | Average days since the end of the first archived month as base asset. | History starts June 2019. Age is left-censored for 27 of the 100. |

Q and A use 28 daily information sets. The latest completed monthly catalog becomes eligible the day after the following first Monday. This conservative convention uses the [Binance archive schedule](https://github.com/binance/binance-public-data). Actual historical publication times are unavailable. Missing histories remain unusable. At higher nodes sum C, pool buyer and seller amounts before computing B and take the arithmetic mean of Q and A across qualifying members. Use the same support across all candidates. Retain observed positive activity in the share denominator when G is unavailable.

For a factor set $J$ with size $q$, compute

$$
a_{ik}=\left(\prod_{j\in J}X_{ijk}\right)^{1/q},\qquad
G_{ik}=\frac{a_{ik}}{\sum_{h\in E_k}a_{hk}},\qquad
\eta_{ik}=\frac{G_{ik}}{s_{ik}}.
$$

$E_k$ is the eligible sibling set. There are six pairs and four triples, each on both trees. The compact score is $\bar\eta_i=\exp(p^{-1}\sum_k\ln\eta_{ik})$. The largest selected path reconstruction error was $1.67\times10^{-16}$. The identity holds independently of forecasting performance. The [BTC path table](results/btc_edges.csv) records the three local splits. The private release includes the 89,994 daily asset paths through June 2026 for this specification.

## Prediction design

The daily target uses the next seven calendar days and the seven days through the origin.

$$
d_{it}=\ln\left(\frac{\sum_{h=1}^7 r_{i,t+h}}{\sum_{h=0}^6 r_{i,t-h}}\right).
$$

Omit October 2024 and all contaminated windows. A constituent absent on a reporting day contributes zero measured activity. A missing venue day remains unknown. The growth rate is undefined for a full next-week exit. Ten training and twelve validation rows were excluded for this reason. The ranking comparison is conditional on these survivors.

Fit pooled ridge regressions with a free intercept. Standardize predictors using the training sample, weight each asset by the inverse of its day's eligible count and minimize summed daily mean squared errors plus $\lVert\beta\rVert_2^2$. M0 uses $\ln r_i$, $\ln(-\ln r_i)$ and the arithmetic 28-day mean share through $t$. All other models extend M0. The placebo uses seed 20261222 and permutes the top 100 category assignments once while preserving group sizes and the nested structure.

| Model | Added features | Validation MSE for the selected specification |
| --- | --- | ---: |
| M0 | None | 0.338502 |
| M1 | Local $\ln s_k$ | 0.339165 |
| M2 | Local $\ln\eta_k$ | 0.337429 |
| M3 | Separate $\ln s_k$ and $\ln G_k$ | 0.338416 |
| Placebo | M2 with shuffled membership | 0.338310 |

Train on 446 origins from 1 August 2023 through 24 December 2024, covering 42,725 rows. Validate on 539 dates from 1 January 2025 through 23 June 2026, covering 45,434 rows. The seven-day label ends inside each split. No coefficients are refit on validation. See [daily errors](results/selected_daily.csv) and [weekday sensitivity](results/weekday.csv).

**Unfitted score.** The daily cross-sectional Spearman correlation of the percentile-rank gap $\operatorname{rank}(\bar\eta)-\operatorname{rank}(r)$ with the realized change averaged 0.027. Simple reversion $\ln(\bar r_{28}/\bar r_7)$ reached 0.290. Using current shares to define the index makes contemporaneous agreement partly mechanical. Prediction is a separate question.
