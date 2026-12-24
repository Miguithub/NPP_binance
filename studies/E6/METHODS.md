# Methods and falsification criteria

See SOURCES.md for the private inputs, calendar and proxy definitions. Every test uses turnover within the stated tree. The interpretation as competition is conditional on that classification. No individual choices, cross-price elasticities or causal transfers are identified.

Within a parent, form shares r and resistance G. Surprisal is s = −ln r. Negentropy η = G/s is the raw index. Its normalized weight π = η/Ση keeps its rank. Using π to define a probability distribution is a modeling choice. H(π) is the entropy of this derived distribution. Inverse surprisal on its own gives normalized weights proportional to 1/s.

For changes, restrict both endpoints to the same eligible siblings, at least two with valid positive resistance and positive turnover. Require at least 90% of the original parent turnover on both dates. Close each vector on that set, compute s and then π. Eliminate pairs crossing the ETF supplier break. A missing parent invalidates the equal-parent layer average. daily_signals.csv reports consecutive Jensen–Shannon changes in nats by market, level and time. Its s column refers to normalized inverse surprisal and eta to π. Its placebo column cyclically reassigns resistance before the division by s. Missing results remain missing and have no interpretation as zero.

## 6.1 · Does a change in the index inform an adjacent layer?

An information measure can describe how a distribution changed and still fail to predict subsequent change. Test whether the **rotation of the source index** helps forecast the next rotation of **target participation** after controlling for the summaries already available. These are measurements of a distribution of trading activity. They do not follow transactions from one actor to another.

## Design and units

For an ordered pair of adjacent layers, define $Y_t$ and $X_t$ as daily Jensen–Shannon changes of target and source local shares. Define $E_t$, $G_t$ and $S_t$ analogously using normalized source negentropy, resistance and inverse surprisal. Each quantity is a scalar mean over the source or target parent groups with matched support. In this chapter $S_t$ denotes the change in normalized inverse surprisal, not the surprisal itself. The inputs are divergences in nats. The outcome is the transformed rotation $Y_{t+1}$, and improvements in predictive density are measured in **bits per forecast origin**.

The primary conditioning set is

$$
Z_t=(Y_t,Y_{t-1},Y_{t-7},X_t,X_{t-1},X_{t-7},G_t).
$$

The alternative adds $E_t$. The time placebo adds $E_{t-56}$ instead. For each ordered direction, the composite null states that the added index fails to give a positive expected log-score gain against at least one of the two rivals in at least one of the two evaluation periods. A result requires improvement over both rivals in both periods. All six directions enter the common multiplicity adjustment. There are four directed paths on Binance and two among US sector funds.

## Conditional information and forecast scores

Transform each scalar separately via normal scores. For training sample size $n$, $L$ observations strictly below a value and $U$ observations at or below it, apply $\Phi^{-1}[(L+U+1)/(2(n+1))]$. This ties equal values and bounds extremes in later windows. Freeze each empirical transform on the training rows. Every rival uses the same outcome transformation and the same origin set.

For orientation, estimate Gaussian-copula conditional mutual information on the training window. Let $a$ and $b$ be residuals from separate least-squares regressions of transformed $Y_{t+1}$ and $E_t$ on transformed $Z_t$ plus an intercept. Compute

$$
\widehat I_{train}=-\tfrac12\log_2\!\left(1-\mathrm{corr}(a,b)^2\right).
$$

Even uninformative series yield some positive plug-in information on a short sample. Use circular shifts of the second residual series by at least 56 calendar observations in either direction, retaining missing positions and at least 70% overlap. Report mean null information, observed minus mean null, and the fraction of shifts at least as large as the observed value with a finite-sample correction. This reference is descriptive. Stationarity of shifted residuals cannot be guaranteed. A negative centered estimate indicates a low estimate relative to the reference.

The **primary statistic** instead compares Gaussian forecast distributions fitted on the training period. Linear conditional means include an intercept. Each conditional variance is the training sum of squared residuals divided by residual degrees of freedom. Freeze coefficients, variance and transforms for all later predictions. Report the average of the paired log-density differences

$$
d_t=\log_2 f_{full}(Y_{t+1}\mid Z_t,E_t)-\log_2 f_{rival}(Y_{t+1}\mid \cdot).
$$

The same transformed outcome enters both densities. The difference is a signed predictive score for this model class. Negative values mean that the extra input reduced out-of-sample density accuracy. Only correctly specified conditional densities would make the population score gain over the restricted model equal to conditional mutual information. The Gaussian fits do not rule out other nonlinear dependencies.

## Timing and falsification

Train on available observations through December 2024. The first evaluation window runs from January 2025 to June 2026. The second replays July–November 2026. A label must mature at least seven complete sessions before the next split in training and validation. The last replay outcome is November 30 or the prior exchange session. Drop observations with a missing input or output and exclude ETF windows crossing the July 3, 2025 source change, including the lagged placebo and its upstream history. One step is one UTC day on Binance or one observed US session for funds.

Paired circular block resampling uses 3,999 draws and 28 observations per block, preserving missing calendar positions within the sampled span. The percentile bounds are pointwise. One-sided centered p-values test an improvement over zero. For each route, the largest of its four primary p-values enters Holm correction. Bootstrap inference is conditional on the training fit. The replay windows are short and previously explored.

The columns in direction_daily.csv identify Gaussian log densities. The target model uses three target share rotations. The share model adds three source share rotations. The g, eta and full models add source resistance, source index or both on top of share. The lag model pairs resistance with the delayed index. The shuffle model uses an index built by reallocating sibling capacities. The gs and gse comparison also controls for the source inverse-surprisal change. The strict and strict_eta comparison adds contemporary target resistance and index changes to these controls. Finally, the two-step horizon checks a target rotation between $t+1$ and $t+2$, which shares no endpoint with the source rotation at $t$. All but the primary comparisons are exploratory.

The full vectors of local shares and capacities determine the index exactly. Conditioning on scalar summaries throws away their joint configuration. An improvement from the index, if observed, would indicate that it recovers something useful omitted by those summaries. It would not prove that the index creates information beyond the original vectors.

## Results

Gains use the full model versus g, which already controls for target and source share history and current source resistance. The joint p-value also requires superiority to the lagged placebo in both windows and precedes Holm adjustment.

| Source → target | Validation bits | Replay bits | Replay 95% interval | Joint p |
| --- | ---: | ---: | ---: | ---: |
| Binance asset → category | −0.01346 | −0.02431 | −0.04440 to −0.00596 | 0.99125 |
| Binance category → asset | +0.00149 | +0.00198 | −0.00307 to +0.00712 | 0.27625 |
| Binance category → block | −0.00821 | −0.01420 | −0.03139 to +0.00243 | 0.99875 |
| Binance block → category | −0.00625 | +0.00261 | −0.01706 to +0.02093 | 0.84225 |
| US sector fund → group | −0.00679 | +0.00352 | −0.00365 to +0.01004 | 0.98975 |
| US group → sector fund | −0.00121 | −0.00423 | −0.00713 to −0.00101 | 0.99825 |

The first and second windows supplied 538 and 152 one-step dates per direction on Binance. The corresponding counts for sector funds were 278 and 105. None of the six paths passed. The only positive gain against g in both windows, Binance category → asset, fell to +0.00013 bits per origin in validation after controlling for inverse surprisal. The two-step gain against g on this path shifted from −0.00009 to +0.00156 bits. The latter was only +0.00021 against reassigned capacities. The available data do not support a reproducible directional forecast advantage.

## Output files

| File | Content |
| --- | --- |
| direction_info.csv | Partial correlations, training information and shifted-residual references |
| direction_daily.csv | Origin, maturity date and log density for every model |
| direction_scores.csv | Model comparisons, paired gain, interval and raw p by horizon and window |
| direction_decisions.csv | Four required one-step p-values and the conservative joint p per direction |


## 6.2 · Does the location of negentropy changes improve forecasts?

### Question and decision

Can the observed rotation of the negentropy ranking across layers improve forecasts of future turnover-share rotation? The index itself is deterministic once every constituent share and resistance is known. A forecast gain could establish the usefulness of a low-dimensional summary. It cannot establish information independent of the complete constituent panel.

Before inspecting forecast results we specified one decision for each market and target layer. Compare the all-layer index model with four rivals in both validation and historical replay. The joint null states that at least one comparison has a nonpositive expected reduction in squared error. The alternative requires a positive reduction in every comparison. The maximum one-sided p-value across the eight comparisons enters the joint E6 Holm adjustment. Tests of additional transformations and omitted windows are exploratory.

### Quantity forecast

For a market layer $v$, write $J^r_{v,t}$ for the equal-parent average Jensen–Shannon divergence between consecutive distributions of sibling turnover shares. The other series measure rotation of normalized resistance $G$, normalized negentropy $\eta$, normalized inverse surprisal $1/s$, and the index obtained by reassigning resistance within siblings. Use adjacent matched-support distributions from the common data pipeline. No future classification or score enters a predictor.

At the close of observation $t$, forecast

$$
Y_{v,t}=\frac{1}{7}\sum_{h=1}^7 J^r_{v,t+h}.
$$

This target is the mean magnitude of the next seven daily changes. It can be high even if the week closes near its initial allocation. It has no sign, so the result does not identify a particular gainer, loser or trade direction. For each scalar divergence series $J$, the three features are

$$
X_t(J)=\left(\sqrt{J_t},\ \sqrt{\frac{1}{7}\sum_{h=0}^{6}J_{t-h}},\
\sqrt{\frac{1}{28}\sum_{h=0}^{27}J_{t-h}}\right).
$$

These windows smooth high-frequency changes while preserving the distinction between current activity and recent history. We standardize columns with training observations only. Each model minimizes the sum of squared errors plus the sum of squared slopes, with an unpenalized intercept. Predictions are clipped to the feasible range from zero through $\ln 2$ nats. No model is tuned on evaluation data.

### Forecast comparisons

| Code | Variables available by the origin |
| --- | --- |
| own_share | Turnover-share rotation in the target layer |
| components | Share and resistance rotation from every layer, with separate coefficients |
| own_eta | Components plus index rotation in the target layer |
| placebo | Components plus index rotation from each layer after a fixed sibling reassignment of resistance |
| all_eta | Components plus actual index rotation in every layer, the primary candidate |
| all_share | All layers of share rotation |
| ingredients | Components plus normalized inverse-surprisal rotation at every layer |
| quadratic | Ingredients plus their squares and pairwise products within the same layer and window |
| ingredients_eta, quadratic_eta | The respective controls with all layers of index rotation added |
| score_only | Index rotation in the target layer alone |
| local_components, local_eta | Only target-layer share and resistance rotation, then their augmentation by target-layer index rotation |
| local_placebo, local_ingredients | Only local components plus shuffled-index or inverse-surprisal rotation |
| local_ingredients_eta | Local ingredients plus local index rotation |

The local placebo is a single, fixed falsification example. Its relative performance is a sensitivity check. It is insufficient to claim statistical significance over a population of reassignments.

### Time control and uncertainty

All models predicting a given layer use exactly the same observations, including controls that could otherwise use longer histories. We require all predictor windows and the full seven-step response. Binance starts August 2023. Sector ETFs start June 2020. Every ETF window touching the July 3, 2025 source discontinuity or unavailable factor histories is excluded. A Binance step is a UTC day and an ETF step is a US trading session.

| Market | Training through 2024 | Validation, Jan 2025–Jun 2026 | Replay, Jul–Nov 2026 |
| --- | ---: | ---: | ---: |
| Binance | 456 | 532 | 146 |
| Sector ETFs | 1,113 | 295 | 99 |

Training and validation outcomes end at least seven complete observations before the next period. Replay outcomes end by November 30. Historical windows have already been examined. This is a retrospective stress test. Overlapping targets leave fewer independent weeks than forecast origins.

For each comparison let $\Delta$ equal the mean rival squared error minus the mean candidate squared error. A positive gain means a smaller error, with percent gain $100\Delta/\mathrm{MSE}_{rival}$. We resample 3,999 sets of circular 28-observation blocks. All competitors use the same sampled dates. Missing positions remain on the sampling grid. The centered one-sided bootstrap compares $\Delta^*-\Delta$ against $\Delta$. Columns mse_low95 and mse_high95 report basic pointwise intervals for the absolute difference. Columns low95 and high95 report percentile intervals for the relative gain. The two procedures can diverge when the loss difference is skewed. They use different statistics and interval constructions. The primary decision uses the joint p-value.

### Results

| Target | Gain vs own share, validation | Gain vs own share, replay | Gain vs components, validation | Gain vs components, replay | Joint p |
| --- | ---: | ---: | ---: | ---: | ---: |
| Binance assets | −7.65% | −22.27% | −1.49% | +25.05% | 0.95175 |
| Binance categories | −44.25% | −6.01% | −3.42% | −2.49% | 0.99325 |
| Binance blocks | −18.68% | +0.90% | +0.95% | +15.97% | 0.93100 |
| Sector ETFs | −0.11% | −11.65% | +0.11% | +7.51% | 0.97900 |
| ETF groups | −26.25% | +16.61% | −2.49% | +2.61% | 0.86300 |

None of the five targets passed. For Binance assets, adding the other layers’ index rotation beyond the target layer changed MSE by a gain of −3.37% in validation and +16.41% in replay. Across the two markets, results depend on period and competitor.

The strongest apparent replay improvement on Binance deserves special attention. Mean squared error in millionths of a squared nat was 20.960 for all-layer shares and resistance, 15.709 after adding all-layer index rotation, 15.791 with inverse-surprisal rotation in place of the index, and 12.848 for own share history alone. Adding the index cut error by 25.05% relative to the first benchmark. The advantage over the inverse-surprisal version was only 0.52%. The own-share forecast had the lowest error of these four.

Removing each possible 28-day replay window in turn and holding fitted forecasts fixed preserved the positive gain over unrestricted share and resistance summaries in all 119 cases. The remaining gains ranged from 16.23% to 38.21%. The gain over own shares alone stayed negative in all 119 cases, ranging from −34.78% to −8.98%. The result depends on the baseline and comparison period. No single omitted month explains it. These overlapping omissions are sensitivity checks, not independent trials.

### Local-only follow-up

Restricting all channels to the target asset layer revealed a suggestive pattern. Adding index rotation to local share and resistance rotation reduced error by 2.12% and 9.78% on Binance and 6.51% and 11.56% for sector ETFs in validation and replay, respectively. All four pointwise relative intervals included zero. Further controls added after inspection weakened that interpretation. In replay the local index model lost 2.52% on Binance and 7.05% on sector ETFs to the shuffled-resistance version. Against local inverse-surprisal rotation it lost 1.52% and 2.81%. Those comparisons give no clear evidence that the precise economic pairing of resistance with share drives the apparent local improvement.

### Table guide

- forecast_predictions.csv contains the original time key, first and last label dates, realized target and every prediction. There are 2,822 market-layer-origin records.
- forecast_comparisons.csv gives error levels, relative gains, uncertainty and primary flags for 170 paired comparisons.
- forecast_influence.csv records the extreme gains after dropping one consecutive 28-step window, the omitted dates and the number of positive omissions.
- forecast_tests.csv records the five raw composite p-values, worst paired gains and counts of positive comparisons out of eight. Consult the shared decision table for adjusted conclusions.


## 6.3 · Does the pairing between resistance and share matter?

### Motivation and design

The index combines two quantities already observed at each node. To isolate their pairing, keep every share and every sibling set of resistance values unchanged. Reassign the resistance values among siblings before dividing by surprisal, normalizing and computing daily rotation. Evaluate the same two models studied in 6.2, one with all layers and one with only the target layer. Each model retains its original share and resistance features. Each reassigned version gets a new training fit using exactly the same dates, final target, standardization rule, penalty and forecasting windows as the actual assignment.

This exploratory check extends the single control in 6.2 after viewing its results. It changes no primary hypothesis, threshold or Holm family. Reusing the same training and evaluation observations means the extra draws supply alternative assignments, not additional observations.

For each of 99 seeds from 61101 through 61199, generate one random circular order per parent. Add the layer size to the base seed. On each matched pair of dates remove unavailable names from that fixed order and assign each eligible sibling the next sibling's resistance. Apply that assignment at both endpoints. This avoids both fixed points and independent daily scrambling. The permutation can change when eligibility changes. The eligible universe and its coverage threshold remain identical across draws. Seed 5601 separately reconstructs the original single placebo as a numerical check and does not enter the 99 draws.

The candidate ranks first if its mean squared error is smaller than every reassigned error. Each reassignment that matches or improves on its error adds one to its rank. Report both that rank and 100 times one minus the ratio of actual MSE to median reassigned MSE. A positive gain favors the actual pairing. The 5th and 95th percentiles summarize alternative assignments. They are not confidence bounds for future losses. A permutation rank is descriptive here. The cyclic assignments do not cover every possible labeling, and asset characteristics make unrestricted exchangeability implausible.

### Asset-level results

| Market and model | Validation rank | Replay rank | Validation gain | Replay gain |
|---|---:|---:|---:|---:|
| Binance, all layers | 1/100 | 7/100 | +3.43% | +4.07% |
| Binance, target only | 2/100 | 77/100 | +1.58% | −1.35% |
| Sector ETFs, all layers | 100/100 | 61/100 | −3.13% | −0.26% |
| Sector ETFs, target only | 1/100 | 61/100 | +1.95% | −0.46% |

The actual Binance pairing improved on most reassigned versions of the all-layer model in both windows. Yet that same model lost to target-layer share history by 7.65% in validation and 22.27% in replay. Within the local-only model, the validation advantage reversed in both markets. The result supports sensitivity to the pairing in a specific model and market. It does not establish a portable gain over share history.

Small branches admit few distinct rotations. Across the 99 draws the asset-level full models had 99 distinct reassigned losses on Binance and 71 for ETFs. Several local upper-level comparisons had only two. The output records distinct errors after rounding MSE to 14 decimal places. Duplicate losses receive their draw frequency.

### Files

- reassign_draws.csv contains one row per market, layer, window, model and seed, totaling 1,980 observations.
- reassign_summary.csv contains all 20 combinations of market, layer, window and model, with sample sizes, error levels, assignment ranks and quantiles.


## 6.4  Matched-support sensitivity to resistance

Intersect eligible support at every level across the main specification, PMD7, PMD28 and, for Binance, LR28. Recompute all distributions, refit the models and check equality of weekly targets and date counts before comparing variants. window_direction.csv stores one-step score improvements over the resistance model, the inverse-surprisal extension, a lag placebo and a reassigned score. window_forecast.csv stores weekly mean squared errors in squared nats for each alternative. These are sensitivity checks on previously seen periods. They do not expand the list of primary discoveries.

The 11 composite hypotheses in holm.csv are the six one-step direction tests and five seven-step forecasting tests. Within each test the largest one-sided p-value enforces superiority in every required comparison. Holm adjusts across tests at 5%. The family does not include the exploratory variations. A failure to pass leaves weaker or nonlinear dependencies open.
