# BTC · Can separate factor slopes improve seven-day forecasts?

[PDF brief](03_beta.pdf) · [Notebook](03_beta.ipynb) · [Study guide](../README.md)

**The two-factor models failed to beat the full share benchmark in validation.** Across 539 BTC forecast origins, the neural network with frozen slopes reduced mean squared error by 1.66% relative to the same network with its factor channels disabled. Its error was still 4.29% higher than the share benchmark. The uncertainty interval for that difference includes zero. This study leaves July–November 2026 untouched.

## Two layers and two factors

The path runs from BTC to the transferable-coins category and then to the measured Binance universe. At each edge $k$, let $r_k$ be the child's share of its parent and $s_k=-\log r_k$. The venue share is $r=r_1r_2$. The target is

$$
d_t=\log\frac{\sum_{i=1}^{7}r_{t+i}}{\sum_{i=0}^{6}r_{t-i}}.
$$

Use the preceding 28 complete days to sum trade counts $C$ and calculate bilateral balance $B=2\min(U,V)/(U+V)$ from buyer- and seller-initiated turnover. Pool activity at a category before computing its balance. Among siblings with usable histories let $G^j_k=j_k/\sum_\ell j_{\ell k}$ for $j=C,B$. The reference NPP$(2,2)$ uses

$$
G_k=\frac{\sqrt{C_kB_k}}{\sum_\ell\sqrt{C_{\ell k}B_{\ell k}}},\qquad
\eta_k=G_k/s_k.
$$

M0 uses log venue share, log venue surprisal and the arithmetic trailing 28-day share mean through $t$. M1 adds both log edge surprisals. M2_CB adds both $\log\eta_k$ to M0. All benchmark ridge fits use standardized predictors, a unit penalty on the sum-of-squares scale and a free intercept. This is a single BTC series, separate from the pooled asset screen.

## Freeze each slope before combining them

For each factor separately, standardize $z_{jt}=(\log G^j_{1t}+\log G^j_{2t})/2$ on the first training period. Estimate

$$
d_t=a_j+\gamma_j^\top X_{M1,t}+\beta_j z^*_{jt}+\epsilon_{jt},
\qquad b_{jt}=\widehat\beta_j z^*_{jt}.
$$

| Factor | Slope per training SD | 95% HAC interval |
| --- | ---: | ---: |
| Trade count | 0.02370 | −0.09107 to 0.13846 |
| Bilateral balance | −0.00269 | −0.04697 to 0.04159 |

Both intervals include zero. These predictive slopes depend on the controls and sample. They have no causal interpretation. The two signed scores enter forecasting models outside the positive NPP index.

- The slope estimation uses 237 origins from 1 August 2023 to 24 March 2024. All their labels end by 31 March.
- The joint ridge and neural fits use 202 later origins from 1 April to 24 December 2024. Their labels end by 31 December. October 2024 and windows requiring that simulated month are excluded.
- Full M0, M1 and M2_CB use 446 training origins. The stage-two benchmarks use the shorter 202-origin sample.
- Validation covers 1 January 2025 to 23 June 2026 with realized shares through 30 June. Every model uses the same 539 origins. Validation outcomes never refit coefficients.

The two joint predictors use M1 plus $(b_C,b_B)$ divided by the first training target's standard deviation. This preserves relative slope magnitudes. The raw comparisons use the two unweighted standardized factor series. The network has seven inputs, four tanh units and one linear output. It trains on standardized outcomes for 300 full-batch Adam updates with learning rate 0.01, weight penalty 0.01 and seed 20261222. The controls-only network sets both factor inputs to zero and shares the initialization.

## Why the error-correction model did not qualify

We examined the longest uninterrupted training segment, 420 dates from 1 August 2023 to 23 September 2024. ADF and KPSS use an intercept and seven lags. An I(1) candidate must fail to reject a unit root and reject stationarity in levels, with the reverse decisions after differencing, at 5%. KPSS probabilities at 0.01 and 0.10 are table bounds.

- Log share rejected both a unit root (ADF $p=0.0043$) and stationarity (KPSS $p=0.0206$). Its integration order is ambiguous. The three-series VECM fails the entry criterion.
- Both factor scores met the I(1) screen. Their separate Johansen trace test with a constant and seven lagged differences gave 12.30 against 15.49 at 5%. We could not reject rank zero.

The fallback fits a VAR(7) with a constant in daily differences of log share and both scores. It recursively predicts seven log shares using observed information through each origin, exponentiates and averages the forecasts, then compares against the realized trailing mean. This plug-in estimate omits a forecast-variance adjustment. The univariate AR(7) uses the same dates and transformation. Rescaling each score inside the unrestricted VAR removes the influence of its slope magnitude, so this comparison tests the information in the two factor histories.

## Validation evidence

Positive percentages mean a reduction in error relative to full M0.

| Model | RMSE | MSE gain | RMSE gain |
| --- | ---: | ---: | ---: |
| M0 | 0.16114 | 0.00% | 0.00% |
| M1 | 0.16275 | −2.01% | −1.00% |
| M2_CB | 0.16521 | −5.12% | −2.53% |
| Stage-two M0 | 0.16511 | −4.99% | −2.46% |
| Stage-two M1 | 0.16941 | −10.53% | −5.13% |
| Raw factors, ridge | 0.18690 | −34.53% | −15.99% |
| Frozen slopes, ridge | 0.17141 | −13.15% | −6.37% |
| Network, controls only | 0.16594 | −6.05% | −2.98% |
| Network, raw factors | 0.18248 | −28.25% | −13.25% |
| Network, frozen slopes | 0.16456 | −4.29% | −2.12% |
| Univariate AR differences | 0.16063 | +0.63% | +0.32% |
| Joint VAR differences | 0.16497 | −4.81% | −2.38% |

The 95% interval for the frozen-slope network's MSE minus M0 is −0.00123 to +0.00346. Daily labels overlap. The intervals use paired squared-loss differences with Bartlett weights through 14 calendar lags. They condition on fitted models and omit adjustment for multiple comparisons. One seed and a single BTC path limit generalization. Even the best simple comparator falls short of a 1% reduction.

[Training dates](results/splits.csv) · [Slopes](results/slopes.csv) · [Integration diagnostics](results/integration.csv) · [Validation forecasts](results/predictions.csv) · [Metrics](results/metrics.csv)
