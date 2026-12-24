# E3 · Independent reconstruction and nine tests

## Point 0 · What can explain local market shares?

Read SOURCES.md for the two panels, dates and exact proxy definitions. Point 0 is an independent baseline reconstruction. The attached December 23 proposal gave results for a larger tape but omitted the exact source data and several estimation choices. We repeated the equal-weight search, froze the specified four exponents for the main program and ran diagnostic comparisons. We did not recreate the colleague's backward-elimination path or claim that the nine-factor equal-weight comparison replicates their freely estimated model.

For node j inside parent v write r for its measured share, s = −ln r and G for the sibling-normalized positive resistance score. The forecast target at t is log mean local share over t+1 through t+7. The regression includes an intercept, log r, log s and the logs of seven- and 28-observation share means. The incremental regressor is log G. Including log η instead yields the same column span. Fit by partial regression on the training data. Use positive outcomes and complete predictors on common rows across all candidates, including all 11 primitives. An unavailable future log share after a full exit is excluded. Gains use pooled asset-day MSE relative to the matched baseline.

On each level, take the geometric mean for each of 2,047 nonempty subsets and divide by the sum over eligible siblings. Select the highest validation gain, with no parameter refit in the historical replay. The special QPMD case reverses D from autonomy to coupling. To control search, jointly resample the same calendar blocks across all candidate columns of daily loss improvements, center each column and use the bootstrap maximum among 2,047 candidates within that level. Report the one-sided exceedance probability with the finite simulation correction. The percentage scale holds the validation denominator fixed. Selection, the level-specific null and exploration of controls limit interpretation of the pointwise intervals.

Weekly lags are 7, 14, 21 and 28 sessions, plus rolling peaks at 7 and 28 days. The price baseline adds momentum and inverse volatility. The final sensitivity requires uninterrupted activity from t−28 through t+7. Use this last filter only to diagnose listings and exits. The USDT-only counterpart reconstructs shares and inputs from just those pairs. The simple QRM tree check reassigns the asset parents 30 times, preserving sizes. The memory table averages daily within-parent rank correlations across matched names 28 days apart. That test concerns persistence, not forecast quality.

The 37 primary p-values consist of 15 phase tests, 15 geometry tests, five horizon restrictions and two tree comparisons. Apply Holm step-down once to those 37. Numerical identities, point 0, construction checks and event diagnostics stay outside this family. A zero phase test, a tree ranking and a forecast improvement address different nulls.

## 3.2 · Fee changes as a diagnostic

Each row in events_register.csv links an official Binance announcement. First effective dates are September 7 2023, April 25 2024, July 16 2024 and May 10 2025. The final promotion ended at 23:59 UTC on May 9. The April change applied from 06:00 UTC to some fee tiers, hence the daily observation mixes regimes. These dates were specified for this comparison. Some had appeared in earlier studies. We claim no preregistration.

Estimate a pre-event sibling-centered log-share regression with the route-free PMD score, an eight-step lag to the latest outcome and bounds 0 ≤ ρ ≤ 0.995, β ≥ 0. An equilibrium vector is proportional to G raised to β/(1−ρ). On the event date, forecast the seven-step share by closing the product of today's distribution raised to ρ⁷ and that target raised to 1−ρ⁷. Use the score from the preceding day and hold it constant. Substitute the trailing mean vector and a circularly reassigned peer target as controls. Compare squared errors of the log change within origin support. Average assets within each date, then give each event date equal weight. Apply identical procedures 35 and 70 days later as timing placebos.

Only listed, continuously observed tickers with an active quoted route on the eve enter. This detects gaps and avoids splicing ticker changes. It cannot certify the absence of every economic migration. The four dates affected different users and changing turnover can also move the score. This is an event description, with no exogenous individual assignment. The protocol requires ten independent event dates for inferential treatment. The 26 asset exposures are correlated, so the event analysis does not enter Holm.

## Point 0 and event outputs

The ablation tables record the complete search, selected controls, random QRM assignments and rank memory. The event tables record sources, exclusions, row-level forecasts and grouped losses. coverage.csv and route_coverage.csv audit observation counts, positive support and route activity. All other tests appear below.


# Phase and synchronization

These tests implement experiments 1.1 to 1.3 on each local parent distribution. The sample unit is a UTC day for Binance and an observed trading session for sector ETFs. Historical periods were already used in earlier work. They cannot serve as an untouched confirmation.

## What the angle retains

For local share $r$, normalized resistance $G$ and surprisal $s=-\log r$, let $\kappa=s+2\pi iG$. Then

$$
\prod_{v \in path} e^{-\kappa_v}
=\frac{y}{Y}\exp\left(-2\pi i\sum_{v \in path}G_v\right).
$$

The modulus recovers the measured root share. The phase retains the path sum modulo one rotation. A one-child split with $r=G=1$ multiplies the product by one. At that boundary the angle is $\pi/2$ and the ratio $G/s$ is undefined. On interior paths, $\sum s_v\eta_v/\sum s_v=\sum G_v/\sum s_v$. The identity table checks these equalities, the 45-degree log rotation, and the residual $s\sin\theta-2\pi G\cos\theta$ on available observations. Arithmetic precision does not establish a useful forecast.

## Shared rules

Train through December 2024. Use January 2025 through June 2026 for primary inference and July through November 2026 for retrospective comparison. End all training and validation outcomes at least seven sessions before the next period. Every model in a comparison uses identical rows. Each day has equal weight and its eligible nodes split that weight equally. Missing histories stay excluded. For ETF regressions, discard every origin whose history, placebo, or outcome crosses the provider transition on 3 July 2025.

For 1.1 and 1.3, the model that generates forecasts is trained only on the early sample. Separate regressions within each evaluation period estimate the local coefficient restriction. Each bootstrap refits those local regressions from resampled daily cross-products and compares forecast losses from the frozen training fits. Gain is $100(1-\mathrm{MSE}_{free}/\mathrm{MSE}_{rival})$. A positive value favors the free model. A singular evaluation design leaves the restriction untestable.

All three tests use 4,999 circular bootstrap draws in blocks of 28 sessions with a common calendar draw across nodes. Intervals use the 2.5th and 97.5th percentiles. Centered two-sided bootstrap p-values include one finite-sample correction. Only the validation p-value for each market, layer and hypothesis goes to the joint Holm adjustment. Component intervals and placebos are diagnostics. A short retrospective window has few independent blocks.

## 1.1 Does the 45-degree restriction hold?

Predict the log of mean local share in sessions 8 through 14 after the origin. Controls are log current share, log seven- and 28-session mean shares, log share seven sessions ago and log 28-session peak share. The free model adds $a\log G + b\log s$ using the fixed resistance in the data specification. The rival imposes $a+b=0$ by using $\log\eta=\log G-\log s$. The placebo delays $\log G$ by 56 sessions and leaves $\log s$ current. The raw unstandardized coefficient sum is the estimate under test. The displayed angle is $\mathrm{atan2}(-b,a)$ modulo 180 degrees. It becomes unstable near the origin. Failure to reject the restriction is compatible with both coefficients being zero.

## 1.2 Does resistance lead local share?

Use the equal-weight geometric mean of the seven-session stability, momentum and coupling inputs. Take first differences of log resistance and log share on the longest continuous panel segment in each period. Require complete histories within that segment and use the same cohort in both halves. The ETF price-history reset shortens the validation segment. This retrospective filter can select surviving nodes.

Let $X,Y$ be the Fourier transforms of resistance and share changes, separately scaled to unit energy in the 14–56 session band per node. Average $X\overline{Y}$ across nodes and sum across band frequencies to obtain $z$. The phase-equivalent delay is $\arg(z)/\bar\omega$, where $\bar\omega$ is the angular-frequency mean weighted by the average product of Fourier magnitudes. A positive angle is consistent with resistance leading. A single angle cannot uniquely recover a frequency-dependent delay. Negative real coherency can reflect an inverted relationship even at short lags.

Before evaluating the observed phase, simulate the delay needed for 80% power against a two-sided 5% random-phase cutoff. Keep empirical band magnitudes, use independent uniform phase offsets by frequency and align each frequency to the injected delay with probability one half. Search 0 to 7 sessions in 0.1-session steps. Blank minima mean the design did not reach 80% power on that grid. These conditional scenarios concern the phase-surrogate test and assume a particular degree of alignment.

Bootstrap daily analytic cross-products, unwrapping the interval around the observed phase. The primary p-value tests zero imaginary cross-power, a necessary implication of zero lag that also holds under exact opposition. A separate placebo rotates the cross-spectrum independently at each frequency, sharing the rotation across nodes to preserve within-field dependence. Reversing time must negate the measured delay by construction.

The proposal_screen column requires a positive lower interval and positive estimates in both halves. The additional positive_lead_screen also requires positive real coherency and a phase-randomization p-value below 0.05. Check Holm and later replication separately. A positive phase at the centroid can also describe a negative association shifted by half a period. For example, Binance assets yield +7.20 days or an inverted −2.78 days in validation.

### Additional falsification after observing the phase

The ambiguity at one frequency can be tested across the band. Within each period, use the first half to select a delay maximizing

$$
S(d,\sigma)=\mathrm{Re}\sum_\omega \sigma C(\omega)e^{-i\omega d},
$$

where $C$ is the node-average cross-spectrum after band normalization. For the direct relationship, search 201 equally spaced delays between zero and half the first-half centroid period. For an inverted relationship, change the sign and mirror the delay grid around zero. Apply each fixed delay and sign to the second half. The score gap is direct minus inverted alignment. Its 28-session block interval is conditional on the first-half choices. This exploratory check was added after seeing the phase estimates and falls outside the primary Holm family.

For Binance assets the validation fit selected +5.80 days for the direct signal and −3.27 days for the inverted signal. Second-half alignment was 0.300 and 0.479 respectively. The gap was −0.179 [−0.208, −0.148]. Repeating the split and fitting again inside July–November yielded −0.168 [−0.213, −0.114]. For ETF assets validation gave −0.105 [−0.203, −0.028], and the later interval included zero. A negative lag suggests that the measured proxy follows the share with opposite sign. Rolling input construction may contribute to this pattern. Spectral alignment cannot establish causality.

## 1.3 Does synchronization add predictive information?

Use the phase $\theta$ of the trailing 28-session first Fourier harmonic of log local share. Forecast the next change in log share with a linear model including log share, its one-session change, their squares, log seven- and 28-session means, squared mean-reversion gap, seven-session change and log 28-session peak. The rival adds the unweighted mean lagged log change of other observed siblings. The free model adds

$$
K\sum_j r_j\sin(\theta_j-\theta_i).
$$

Require two active siblings and a measurable phase for all active members of the focal parent. The placebo uses phases from the next parent in fixed order, cycling through available donor slots, with recipient share weights. At the root there is no second parent. The control column marks the 56-session shifted phase used there. The primary null is $K=0$. A positive validation gain over the peer rival is additionally necessary. A negative coefficient would indicate divergence rather than attraction.


# Fisher–Rao geometry and the dynamics of local market shares

## Scope and inference

The unit of analysis is a group of siblings under one parent. Shares use the panel's measured turnover. Every result therefore refers to the covered market. The capital score is the fixed positive resistance proxy supplied by the common panel. Its relation to economic capital is unobserved.

Forecasts use training data through December 2024, validation from January 2025 through June 2026 and a retrospective replay from July through November 2026. Each seven-session outcome matures inside its window. Seven additional sessions separate the last fitted or validation outcome from the next window. Sessions are UTC days for Binance and observed trading days for ETFs. ETF calculations exclude changes and forecast windows crossing the 3 July 2025 vendor transition, including the lagged placebo's lookback. No forecast in this design qualifies as an untouched future test.

For every adjacent pair of dates we also check the recursive affinity identity. The sum of square roots of matched unconditional share products must equal the sum over parents of within-parent affinities times the geometric mean of their two market shares. This check uses all dates in the supplied panels. It detects accounting errors independently of the stochastic hypotheses.

Uncertainty uses 1,999 circular resamples of 28 consecutive dates. Each draw carries every observed sibling group for a date together. We retain missing dates inside the calendar. Each date gets equal weight in forecast losses, with equal weights across available groups that day. A gain equals 100 times one minus candidate loss divided by rival loss. Intervals are percentile bounds. One-sided forecast p-values use the centered bootstrap of the paired loss difference. Each directional success criterion requires both rivals and both periods, so the largest of their four p-values enters the overall Holm family. The two-sided scaling test enters once per market and level. Individual intervals are pointwise. Only about five Binance blocks and four ETF blocks fit in the replay, so its tail probabilities deserve caution.

## 2.1 · Does a larger capital gap precede more movement?

$$
d(p,q)=2\arccos\sum_i\sqrt{p_iq_i},\qquad
\Delta_t=d(r_t,G_t),\qquad Y_t=\sum_{h=1}^{7}d(r_{t+h-1},r_{t+h}).
$$

We compute the Fisher–Rao distance as twice the inverse cosine of the sum of square roots of matched share products. The response is the sum of the seven consecutive daily distances after a forecast date. A linear model uses parent fixed effects and trailing means of daily distance over one, seven and 28 sessions. Separate additions are today's distance from resistance, distance from uniform weights, distance from resistance lagged 56 sessions and KL divergence from resistance. All models use the same rows. A gain over both history and uniform weights plus a positive training slope is required. KL and lagged resistance are diagnostic alternatives.

Mismatch signals use the intersection of current positive shares and positive resistance scores at both dates. There must be at least two eligible members representing at least 90% of the parent's current turnover. Each signal is normalized on that subset. Past and future distances retain all measured activity, including entries and exits. We require 28 usable training observations per parent. Missing group totals invalidate the corresponding window.

## 2.2 · Does the conditional scale follow a square root?

$$
\log (\Delta r_{it})^2=\log\!\left[e^{\alpha_i} x_{it}^{2\gamma}
+\kappa x_{it}\left(N_{g,t-1}^{-1}+N_{g,t}^{-1}\right)\right]+\epsilon_{it}.
$$

Write x for yesterday's r(1−r). The proposed fixed-effect regression estimates 2γ as the within-node slope of log squared one-session changes on log x. We retain finite movements from interior lagged shares, including transitions to zero. Exact zero changes cannot be logged and are counted. At least 28 transitions per node are required. The pooled estimate uses data through November 2026. It is descriptive.

For Binance, nonlinear least squares jointly fits a node effect α, the common exponent γ and a nonnegative count loading κ on the log scale. The fitted value is log[exp(α) x^(2γ) + κ x (1/N_previous + 1/N_current)]. N denotes observed parent trades and the same x enters both terms. Centering log x by node only changes the intercept parameterization. At a zero loading the controlled model reduces to the within-node regression. The reported intervals use one-step block refits from date-aggregated scores and the full observed Hessian, including fitted count loading and node effects. We test γ = 0.5 against a two-sided alternative and report γ = 1 as a secondary reference.

Trade sizes and dependence make the binomial noise term approximate. The log-squared-change slope is a scale diagnostic. Interpreting it as a conditional variance exponent also requires stable standardized innovations and negligible predictable drift. ETF volume lacks observed transaction counts, so its estimates omit the count term. Rejecting the square-root exponent challenges the proposed stochastic law. It leaves Fisher–Rao distance valid as a metric.

## 2.3 · Which path better predicts the next distribution?

For the arc, put $p=\bar r_{7}$, $q=\bar r_{28}$, and $\omega=d(p,q)/2$. The fraction $f$ determines

$$
\widehat r_i(f)=
\left(\frac{\sin((1-f)\omega)\sqrt{p_i}+\sin(f\omega)\sqrt{q_i}}
{\sin\omega}\right)^2.
$$

Each parent starts at its trailing seven-session mean share and moves toward its 28-session mean. We compare spherical interpolation of square-root shares, normalized geometric interpolation and the linear mixture. The target is the next seven-session mean share. Training selects a separate fraction in [0, 1] for each market, level and path by minimizing KL from the actual distribution to the forecast. The search includes both endpoints. Fractions stay frozen for both evaluations. A total uniform floor of 10⁻¹² protects against zeros in log calculations. Groups with missing totals are unavailable. The arc must improve on both alternatives in both windows. Even a consistent retrospective gain would still require independent future data.

## Binance results

Across 1,239 daily transitions, the largest absolute affinity residual was 6.66 × 10⁻¹⁶. Median daily distance fell from 0.242 radians at the asset level to 0.124 across categories and 0.071 across blocks. The frozen cohort estimate differs from the source document's 0.38 radians. Determining the reason would require its exact input panel and aggregation code.

In 2.1 all three fitted Binance mismatch slopes had the opposite sign to the proposed mechanism. At the asset level, the model cut replay mean squared error by 4.80% relative to lagged movement (95% interval 0.79% to 8.78%) but lost 0.52% against uniform resistance. Simple concentration can account for the apparent gain. No level passed the joint criterion.

In 2.2 SRM contributed only 22 active dates and missed the 28-transition minimum. The remaining 99 assets supplied 107,114 changes. Each Binance level rejected the square-root exponent under either specification. The raw two-sided p-value was 0.0005 in each case, the smallest value resolvable by the bootstrap.

| Sibling level | Within-node γ | Count-adjusted γ | Adjusted 95% interval | Median fitted count fraction |
| --- | ---: | ---: | ---: | ---: |
| Asset | 1.003 | 1.085 | 1.049 to 1.118 | 3.1% |
| Category | 1.008 | 1.173 | 1.035 to 1.299 | 15.1% |
| Block | 0.970 | 1.436 | 1.159 to 1.705 | 27.1% |

The unadjusted intervals all include 1. The adjusted intervals exclude it. The data provide stronger evidence against 0.5 than for any particular alternative. The count fraction is a fitted decomposition under the proxy model. Unequal trade sizes and changing participation limit its physical interpretation.

In 2.3 the asset-level fitted fractions were 0.346 for the arc, 0.332 for the linear path and 0.364 for the exponential path. The arc reduced replay KL by 0.815% against linear interpolation but increased it by 0.724% against exponential interpolation. Validation showed the same ordering. Neither upper level produced a common winner across both comparisons and windows.

## ETF transfer

The 11 sector funds produced a within-node exponent of 0.811 (95% interval 0.715 to 0.912). The three broader groups produced 0.824 (0.519 to 1.141). The individual fund estimate differs from both reference values before adjustment. The absence of transaction counts limits interpretation. At the fund level, the capital gap increased replay mean squared error by 1.22% versus past distances. The arc reduced replay KL by 0.30% against a linear path and increased it by 0.30% against the exponential path. Neither forecasting claim passed the two-rival, two-window criterion.


# Dynamic shares and the economic tree

## Scope

These tests use the fixed formation cohort from Binance and the separate US sector ETF panel. A step means one UTC day on Binance and one observed trading session for ETFs. The Binance resistance proxy combines quote breadth, inverse volatility, momentum and benchmark coupling. The ETF transfer omits quote breadth and renormalizes the remaining weights. Higher nodes average eligible leaf scores before normalization. Scores are proxies for the proposed capital mechanism.

Training ends in December 2024. Validation spans January 2025 through June 2026. The retrospective comparison spans July through November 2026. For each experiment the last training and validation responses precede the next period by at least seven complete sessions. The ETF data change source on 3 July 2025. We omit transitions across that break, the origin at the break and observations lacking sufficient prior information. No test observations tune the forecasting coefficients.

## 3.1 · Does inertia compound?

For each sibling set, subtract its cross-sectional mean log share from each log share. Do the same with log resistance. This transformation cancels the normalizer of the proposed power law. Use the same positive observations at 1, 3, 7, 14 and 28 steps and require at least two siblings. Denote centered log shares by $x$ and centered log resistance by $z$. Pooled least squares estimates

$$
x_{i,t+h}=\rho_h x_{i,t}+\beta_h z_{i,t}+u_{i,t+h},
 \qquad z_{i,t+1}=\varphi z_{i,t}+v_{i,t+1}.
$$

Each eligible node and origin has equal weight. Estimate slopes separately within each period to check a structural restriction. Matching all horizons conditions on future availability, so this diagnostic cannot be traded in real time. The unrestricted slopes can reveal negative capital effects or negative dissipation. The tables include $1-\rho_h-\beta_h$. Its one-step estimate is the direct test of the proposed dissipative interpretation.

Under stable coefficients, a scalar autoregression for resistance and innovations orthogonal to today's regressors, the proposed law implies

$$
\rho_h=\rho_1^h,\qquad
 \beta_h=\beta_1\sum_{k=0}^{h-1}\rho_1^k\varphi^{h-1-k}.
$$

The finite sum remains valid when $\varphi=\rho_1$. We test $\rho_7-\rho_1^7=0$ and compare the mean squared discrepancy between observed slopes and two profiles at all five horizons. Both use the same one-step estimate. The power law raises it to $h$. The constant-attenuation rival repeats it at every horizon, as a stable latent share observed with independent measurement noise might do. A lower discrepancy for the constant profile cannot identify noise as the cause. Cross-sectional heterogeneity or slow changes in baseline shares could give the same pattern.

We resample whole origin dates together across horizons and siblings in 1,999 circular bootstrap draws with blocks of 28 sessions, re-estimating every slope. The raw joint p-value is the larger of the two-sided restriction p-value and the one-sided p-value for lower discrepancy under constant attenuation. Both conditions must hold to reject the proposed dynamics. Tables give percentile intervals and centered bootstrap tail areas. These need not be exact inverses when the distribution is skewed. Short evaluation windows contain only a few full blocks.

## 3.3 · Does the proposed grouping improve forecasts?

At each origin, keep names with positive turnover and finite positive resistance. Divide next-session activity by its total over this same set, retaining observed exits at zero and reporting the retained fraction of the following session's measured activity. An entrant has no positive starting share under the power law. The claim therefore concerns redistribution among eligible incumbents.

Within each parent, fit the one-step prediction

$$
\widehat r_i =
 \frac{\exp(\rho\ln r_i+\beta\ln g_i)}
 {\sum_j\exp(\rho\ln r_j+\beta\ln g_j)}.
$$

Use a common pair of slopes within each level. A Newton solver minimizes mean training KL divergence from realized shares to predictions. This objective weights a conditional forecast by the next session's realized parent share. That weight enters training and evaluation only. The three-level forecast multiplies the conditional probabilities. For every date and tree, the code verifies unit mass and the nested identity

$$
D_{\rm KL}(q\Vert \widehat q)
 =\sum_{\text{parents }u} q(u)\,
 D_{\rm KL}(q(\cdot\mid u)\Vert \widehat q(\cdot\mid u)).
$$

This forecast comparison differs from the centered log regressions in 3.1. It scores the entire conditional distribution, with larger names carrying more weight. Each competitor refits on the same training dates and support. Rivals include a flat model, a single parameter pair shared by every level, unchanged shares and a tree based on historical correlations. The last orders assets by average-linkage clustering of training-period log turnover changes, with distance $\sqrt{2(1-c)}$. Correlations require 30 common changes or default to zero. Assign that order to the original hierarchy's slots. The 200 random assignments use exactly those slots and seed 231203. This preserves nominal group sizes. Daily active counts can still vary. Random groupings are a reference distribution under label exchangeability, not a causal intervention.

The decision rule requires a top-five-percent rank and lower loss than the flat model. Rank equals one plus the number of permutations with equal or lower loss. The randomization p-value is rank divided by 201. The table provides the random standard deviation and the distance from its median to its fifth percentile. These describe the resolution of the comparison. The inferential p-value takes the larger of the randomization p-value and the one-sided paired block p-value against the flat model. The highest attainable rank gives a p-value of $1/201$, which limits resolution under multiple testing. The paired bootstrap conditions on training fits. Global Holm adjustment is applied in the study-level summary.

## Retrospective results

| Market and layer | Origins | Observed $\rho_7$ | Predicted $\rho_1^7$ | 95% interval for the gap | Joint raw p |
|---|---:|---:|---:|---:|---:|
| Binance assets | 125 | 0.896 | 0.668 | 0.210 to 0.248 | 0.0005 |
| Binance categories | 125 | 0.964 | 0.899 | 0.032 to 0.098 | 0.0140 |
| Binance blocks | 125 | 0.898 | 0.492 | 0.227 to 0.613 | 0.0005 |
| ETF assets | 78 | 0.838 | 0.519 | 0.267 to 0.401 | 0.0005 |
| ETF categories | 78 | 0.936 | 0.713 | 0.121 to 0.399 | 0.0885 |

The seven-step slope exceeded the compounding prediction at all five levels. Constant attenuation fit the horizon profile more closely in every case. For Binance assets, the profile discrepancy fell from 0.1416 to 0.0022. Both findings also held in training and validation. The strongest evidence against compounding came from Binance assets and blocks and ETF assets. Use the family-wide adjusted values to judge formal rejection.

| Market | Test origins | Economic KL | Flat KL | Shared slopes | Correlation tree | Persistence | Rank of 201 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Binance | 152 | 0.038332 | 0.039002 | 0.038345 | 0.038684 | 0.038534 | 54 |
| ETF | 105 | 0.027517 | 0.027007 | 0.027632 | 0.027509 | 0.028583 | 189 |

The Binance economic tree reduced one-step KL by about 1.72% versus the flat model. The paired difference was 0.000670 nats per date, with a 95% interval of 0.000347 to 0.000977. Its validation advantage was only 0.000040, with an interval spanning zero. In the retrospective test 53 rearrangements matched or beat it, giving a joint raw p-value of 0.269. The ETF grouping lost to the flat model and 188 rearrangements matched or beat it. Neither taxonomy passed the two-part rule.

The Binance economic forecast had positive fitted capital slopes of 0.191, 0.148 and 0.795 from assets upward. Corresponding dissipation estimates were −0.154, −0.126 and −0.724. They do not support interpreting that term as a positive force toward uniform shares. Across all forecasts, direct KL and the sum of weighted conditional losses agreed within $10^{-15}$. That accounting identity holds even for poor groupings.

## Output guide

| Table | What it records |
|---|---|
| dynamic_horizons.csv | Direct and implied responses, capital persistence and dissipation |
| dynamic_restrictions.csv | Inertia contrast, profile discrepancies and joint p-values |
| dynamic_parameters.csv | All training coefficients by tree and level |
| dynamic_trees.csv | KL by split and model, decomposition, coverage and numerical errors |
| dynamic_comparisons.csv | Ranking among 201 trees, flat comparison and decision rule |
| dynamic_daily.csv | Forecast dates, eligible counts, coverage and paired losses |

Blank decomposition columns indicate levels that the model does not have.
