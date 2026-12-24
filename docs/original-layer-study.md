# NPP by Layer — Ablations, $e^{i\theta}$, $\pi$ and a Free-Form Model

**Miguel Arnold · 23 December 2026**

> **Editorial note.** This English translation preserves the original study's results, proposals and assessment as of 23 December. The [subsequent E3 audit](../studies/E3/) independently reconstructed the analysis on its documented sample and tested the proposed experiments. The original figures below belong to the earlier study.

## Short answer

Only the asset layer produced a candidate, and it still needs confirmation. Its resistance factor $g_r$ combines quote routes, stability, price momentum and coupling with BTC. At the category and block layers, no combination outperformed chance after accounting for the search.

| Section | Result | Status |
| --- | --- | --- |
| 0. Asset layer | QPMD reduces the error in forecasting seven-day local share by 0.6% to 0.9%. Adding price information to the baseline leaves 0.2% to 0.4%. | Exploratory candidate |
| 0. Categories and blocks | LQM and LQPRM scored highest. Neither passed the adjustment for searching over combinations. | Inconclusive |
| 1. $e^{i\theta}$ | Share becomes the modulus and phase retains the $g_r$ term that currently cancels. The index $\eta$ determines the slope of an angle. | Three experiments designed |
| 2. $\pi$ | $2\pi$ sets the angular scale. The distance between two markets ranges from $0$ to $\pi$. | Three experiments designed |
| 3. Free-form model | A dynamic NPP with inertia, capital and dissipation. Higher $g_r$ produces higher share. | Three experiments designed |

I completed Section 0. Of the nine proposed experiments, I ran only a pilot of Experiment 1.1.

## 0. Selecting an NPP for each layer

**Problem.** For any positive $g_r$, the identity $g_r/\eta\equiv-\ln y_p$ holds. Reconstructing share therefore cannot distinguish among candidates. I used a predictive criterion. How much does each candidate reduce the error in forecasting mean local share over the next seven days, relative to a baseline that already includes share and mean reversion?

**Data.** The official Binance archive supplied 909,746 daily observations by trading pair from May 2023 through 22 December 2026. The sample includes actual observations for October 2024. I fixed the 100 assets using June and July 2023 turnover to avoid selecting them on subsequent survival.

### Eleven candidate resistance factors

I measured each factor over the preceding 28 days and normalized it among siblings, following Equation 8. The third column gives my mapping to the forms of capital described in the paper.

| Key | Measure | Form of capital |
| --- | --- | --- |
| C, T | Trade count and trades per dollar | Social |
| L | Liquidity measured as the inverse of Amihud illiquidity | Economic |
| B, P, R | Buyer–seller balance, stability measured as inverse volatility and regularity of turnover | Capabilities |
| K, M | Aggressive buyer fraction and price momentum | Symbolic |
| Q, D, A | Quote routes, autonomy from BTC and age | Strategic |

### Winners among 2,047 equally weighted combinations

| Layer | Winner | Validation improvement (95% CI) | Search-adjusted $p$ | July–November 2026 test improvement (95% CI) |
| --- | --- | ---: | ---: | ---: |
| Asset within category | QRM | 1.63% (0.86% to 2.49%) | < 0.001 | 2.20% (1.39% to 3.25%) |
| Category within block | LQM | 0.99% (−0.94% to 2.67%) | 0.43 | 2.55% (−0.65% to 6.33%) |
| Block within Binance | LQPRM | 1.54% (−0.36% to 3.59%) | 0.32 | −6.73% (−15.96% to 1.17%) |

QRM's advantage largely disappears against a stronger baseline. Adding weekly lags and turnover peaks reduces its gain to 0.02% in validation and 0.10% in the test. R was capturing past peaks.

### Asset-layer candidate QPMD

With freely estimated weights and the stronger baseline, stepwise elimination retains four factors.

$$
g_{r,j}\propto Q_j^{0.30}P_j^{0.06}M_j^{0.47}(1/D_j)^{0.17},
\qquad
\eta_j=\frac{g_{r,j}}{-\ln y_{p,j}}.
$$

All four weights are positive, as Equation 5 requires, once D is inverted to represent coupling with BTC. I chose that orientation after seeing the data. A nine-factor version excluding L and R scored slightly higher, 1.03% versus 0.91%. The two results were statistically indistinguishable.

#### Sensitivity of the asset-layer result

![With successive controls, error reduction falls from 1.66% to 0.42% in validation and from 1.89% to 0.15% in testing. The final test interval crosses zero.](layer-controls.svg)

| Cumulative specification | Validation gain | Test gain |
| --- | ---: | ---: |
| Simple baseline | 1.66% | 1.89% |
| Flexible baseline | 0.91% | 0.86% |
| Excluding listings and delistings | 0.59% | 0.62% |
| Adding price controls | 0.42% | 0.15% |

*The chart reproduces the plotted intervals from page 3 of the original report. Only the point estimates were printed numerically.*

*Asset layer, seven-day horizon. Validation ran from January 2025 through June 2026. Testing covered July through November 2026. The observations are daily Binance candles.*

Removing just 0.24% of rows, those affected by listings, delistings or ticker changes, reduces the advantage by one third. Once returns and volatility enter the baseline, the test can no longer distinguish the gain from zero. Price accounts for much of the signal.

### Why I consider QPMD unconfirmed

- I repeated the full search with time-shifted resistance factors and excluded listings and delistings. The 95th percentile under chance was 0.77%. The actual search returned 0.71%.
- Earlier studies had already examined the July–November test period. I also examined it here with all eleven factors.
- December was previously untouched. It yielded 0.05% improvement, with an interval from −0.94% to 1.41%. Sixteen days cannot resolve the question.

### Three implications for the theory

- **The selection identifies $g_r$.** When the baseline contains $\ln(-\ln y_p)$, adding $\ln\eta$ gives exactly the same improvement as adding $\ln g_r$. The index inherits the gain.
- **The economic tree offers no advantage at the asset layer in this comparison.** With QRM, 30 trees with randomly assigned categories delivered a median gain of 1.93%, above the actual tree's 1.63%.
- **For indexing purposes, L is useful.** Its $\eta$ retains more memory over 28 days than share does, 0.80 versus 0.67. The difference disappears at the category and block layers. L shares 81% of its variance with share. This result concerns index construction. Forecasting requires separate evidence.

## 1. $e^{i\theta}$ and the angular interpretation of $\eta$

At each layer, surprisal and resistance form a complex number whose angle encodes $\eta$. The formula in the paper remains intact.

$$
\kappa_v=-\ln r_v+i\lambda g_{r,v}=\rho_v e^{i\theta_v},
\qquad \tan\theta_v=\lambda\eta_v.
$$

$$
\Upsilon_j=Y_S\prod_v e^{-\kappa_v}
=y_j\,e^{-i\lambda\sum_v g_{r,v}}.
$$

Here $r_v$ denotes the local share at layer $v$. Section 2 fixes the angular scale $\lambda$.

### What the representation contributes

- The modulus recovers Equation 11 exactly. The maximum error on actual data is $1.7\times10^{-16}$.
- The phase retains $\sum_v g_{r,v}$. In Equation 11, the ratio $g_r/\eta$ simplifies and $g_r$ disappears.
- The angle remains finite at the monopoly limit. It approaches $\pi/2$ as $\eta$ diverges.
- Layers compose exactly. The index for the entire branch equals the surprisal-weighted average of its layer indices.

### What the representation cannot do on its own

This reformulation has no predictive content by itself. The interference measure $\lvert\sum_j y_{p,j}e^{i\phi_j}\rvert^2$ also adds little information. Its correlation with the simple variance of $g_r$ is at least 0.9996. I therefore excluded it from the proposed experiments.

### Experiment 1.1. The sufficiency angle

A rotation combines resistance and surprisal. The index corresponds to a 45° angle.

$$
\ln\eta=\sqrt{2}\,\mathrm{Re}\!\left[
e^{i\pi/4}\left(\ln g_r+i\ln(-\ln y_p)\right)
\right].
$$

- **Null hypothesis.** The coefficients $a$ on $\ln g_r$ and $b$ on $\ln(-\ln y_p)$ satisfy $a+b=0$, corresponding to $\theta^*=45^\circ$.
- **Measurement.** Use share on days 8 through 14 to reduce the influence of immediate mean reversion. Fix $g_r$ and its scale in advance.
- **Rival and placebo.** Estimate the two terms separately. Use a time-shifted $g_r$ as the placebo.
- **Rejection rule.** Reject $\eta$ as a sufficient summary if the 95% confidence interval for $a+b$ excludes zero.
- **Minimum detectable effect.** With a seven-day window, the thresholds for $a+b$ are 0.14 for assets, 0.21 for categories and 0.23 for blocks.
- **Pilot already examined.** With QRM at the asset layer and days 1 through 7, $\theta^*=-8^\circ$ with an interval of $-11^\circ$ to $-5^\circ$. This rejects 45°, although mean reversion pushes the estimate in that direction.

### Experiment 1.2. Does resistance lead share?

- **Null hypothesis.** Changes in $g_r$ and share have zero phase difference over cycles of 14 to 56 days.
- **Measurement.** Convert cross-spectral phase to days of lead time. Measure $g_r$ over seven days because the 28-day window introduces a delay of about 13.5 days by construction.
- **Eligibility.** Use only factors that exclude turnover, namely P, M and D. The others share measurement noise with share.
- **Rival and placebo.** Generate series with the same spectrum and random phases. Reverse time as an additional check.
- **Support criterion.** Resistance must lead, the confidence interval must exclude zero and both sample halves must yield the same sign.
- **Minimum detectable effect.** Calculate this with the synthetic series before inspecting the result.

### Experiment 1.3. Synchronization among competitors

$$
\Delta\ln r_i=K_v\sum_j r_j\sin(\theta_j-\theta_i)+\text{baseline}.
$$

- **Idea.** Here $\theta$ represents the phase of each asset's 28-day cycle. The Kuramoto coupling coefficient $K$ measures the pull exerted by its siblings.
- **Null hypothesis.** $K=0$ at each layer.
- **Rival.** Add the average change among siblings to the flexible baseline without using phase. If that average suffices, $e^{i\theta}$ is redundant.
- **Placebo.** Use phases drawn from a different sibling group.
- **Rejection rule.** Discard the synchronization model if adding $K$ fails to outperform the phase-free rival in validation.
- **Minimum detectable effect.** A share change per standard deviation of 0.9% for assets, 1.5% for categories and 1.3% for blocks.

## 2. $\pi$ as an angular scale and a distance between markets

The theory gives $\pi$ two roles.

**Angular scale.** A layer with a single child has both share and resistance equal to one. Inserting that layer should leave everything unchanged. This requires $e^{-i\lambda}=1$. The smallest positive solution is $\lambda=2\pi$.

$$
\kappa_v=-\ln r_v+2\pi i\,g_{r,v},
\qquad \tan\theta_v=2\pi\eta_v.
$$

Each sibling group completes a full turn because its resistance values sum to one. The drawback is that resistance near zero and resistance near one produce almost the same phase. This is a theoretically motivated convention.

**Distance between markets.** The paper describes the market as a statistical manifold. Its natural Fisher–Rao distance ranges from zero to $\pi$.

$$
d(p,q)=2\arccos\!\left(\sum_j\sqrt{p_jq_j}\right)\in[0,\pi],
\qquad
\cos\frac{d}{2}=\sum_c\sqrt{r_c r'_c}\,\cos\frac{d_c}{2}.
$$

The distance reaches $\pi$ only when the markets share no assets. The second equality nests the layers exactly. The observed numerical error was $6\times10^{-16}$. Between successive days, Binance traveled a median of 0.38 radians, or 12% of the maximum.

**Alternatives set aside.** The transformation $(2/\pi)\arctan\eta$ preserves the ordering of $\eta$. The Stirling correction is negligible with millions of trades. Gaussian negentropy, which involves $2\pi e$, describes a distribution as a whole.

### Experiment 2.1. Capital–share mismatch

$$
\Delta_v=2\arccos\!\left(\sum_j\sqrt{r_jg_{r,j}}\right).
$$

- **Idea.** The further share moves away from its underlying support, the more the market should move afterward.
- **Null hypothesis.** Once past distances enter the model, today's $\Delta$ has no predictive value for distance traveled over the next seven days.
- **Rivals and placebo.** Repeat the test with KL divergence and with equal resistance for all participants. Use time-shifted resistance as a placebo.
- **Rejection rule.** Reject the proposal if $\Delta$ fails to improve on past distances or ties the equal-resistance model.
- **Minimum detectable effect.** Five percent of the residual variance, with 153 weeks.

### Experiment 2.2. Does the market follow the geometry of $\pi$?

$$
\mathrm{Var}(\Delta r)\propto[r(1-r)]^{2\gamma}.
$$

- **Null hypothesis.** The proposed Fisher–Rao scaling law requires $\gamma=1/2$. The alternative $\gamma=1$ describes proportional changes.
- **Measurement.** Regress $\ln[(\Delta r)^2]$ on $\ln[r(1-r)]$ using lagged $r$ and asset fixed effects. Divide the slope by two.
- **Control.** Counting noise also produces $1/2$. Estimate both components jointly.
- **Rejection rule.** Reject the proposed geometry for share dynamics if the 95% confidence interval excludes $1/2$.
- **Minimum detectable effect.** The thresholds are 0.025 for assets, 0.14 for categories and 0.15 for blocks. This is the most powerful of the nine experiments.

### Experiment 2.3. Which path does share follow back to its mean?

- **Idea.** Move the seven-day share toward the 28-day share along three paths, the Fisher–Rao arc, exponential interpolation and a linear mixture.
- **Null hypothesis.** All three paths forecast equally well as measured by KL divergence.
- **Control.** Estimate the fraction traveled separately for each path on the training sample.
- **Adoption rule.** Use the arc in the dynamics if it beats both alternatives in validation and on new data.
- **Minimum detectable effect.** With a fraction of 0.4, the thresholds are 0.31 relative KL points for assets, 0.25 for categories and 0.16 for blocks.

## 3. A free-form model for dynamic NPP

The proposed revision assigns each layer an inertia parameter $\rho$ and a capital coefficient $\beta$.

$$
r_{j,v}(t+1)=
\frac{r_{j,v}(t)^{\rho_v}\,g_{r,j,v}(t)^{\beta_v}}
{\sum_k r_{k,v}(t)^{\rho_v}\,g_{r,k,v}(t)^{\beta_v}},
\qquad
y_{p,j}=\prod_v r_{j,v}.
$$

This is the exact solution to a balance among three forces. They favor staying near the previous share, moving toward capital and dispersing through entropy.

$$
r(t+1)=\arg\min_q\left[
\rho\,\mathrm{KL}(q\Vert r_t)
+\beta\,\mathrm{KL}(q\Vert g_r)
-(1-\rho-\beta)H(q)
\right].
$$

### What the revision addresses

- **Inverted sign.** With fixed $\eta$, higher $g_r$ gives lower share in the original expression. In the revision, the own-share elasticity with respect to $g_r$ is $\beta(1-r)$, positive whenever $\beta>0$ for an interior share.
- **Circularity.** Resistance remains in the formula, making it possible for the model to fail.
- **Dissipation.** The coefficient $1-\rho-\beta$ measures the entropic environment discussed in the paper. Its sign is testable.

**A new interpretation of $\eta$.** If resistance remains constant and $0\leq\rho<1$, share converges to $r^*\propto g_r^{\beta/(1-\rho)}$. The gap $g=\ln(r^*/r)$ indicates how well the position is supported. A negative value means that observed share exceeds the level supported by capital, the bubble discussed in Section 4 of the applications.

**Limits.** The revision introduces a separate theory with empirical content. Its form resembles market-attraction models with inertia, which will need to be cited. A zero share cannot recover under positive inertia, so the model does not describe new listings. The total gap across the tree can grow even while every layer approaches its own equilibrium.

### Experiment 3.1. The horizon law

$$
\rho_h=\rho^h,
\qquad
\beta_h=\beta\,\frac{\rho^h-\varphi^h}{\rho-\varphi}.
$$

- **Idea.** The parameter $\varphi$ measures the persistence of $g_r$. If the dynamics hold, seven-day inertia equals one-day inertia raised to the seventh power.
- **Null hypothesis.** $\rho_7=\rho_1^7$.
- **Rival.** A stable share observed with measurement noise produces nearly equal inertia across horizons.
- **Rejection rule.** Reject the law if $\rho_7$ departs from $\rho_1^7$ and the noise model fits better at 1, 3, 7, 14 and 28 days.
- **Minimum detectable effect.** The thresholds are 0.02 for assets and 0.03 for categories and blocks.

### Experiment 3.2. The gap under external shocks

- **Idea.** Suppose the end of a zero-fee promotion reduces share while leaving capital unchanged. The gap should close at the rate governed by $\rho$.
- **Null hypothesis.** After the shock, the gap predicts the correction no better than the 28-day mean.
- **Measurement.** Select dates from Binance announcements before inspecting the data. Exclude ticker changes and remove Q from resistance because quote routes are part of the shock.
- **Placebo.** Calculate $r^*$ with another asset's resistance and repeat the test on false event dates.
- **Rejection rule.** Reject the proposal if the gap fails to beat the 28-day mean.
- **Minimum detectable effect.** This depends on the event count. Fewer than ten events support only a descriptive result.

### Experiment 3.3. Does the tree matter?

- **Idea.** NPP is nested, yet the random trees in Section 0 outperformed the economic tree.
- **Null hypothesis.** The economic tree forecasts as well as 200 random trees of the same size.
- **Rivals.** Use a flat model with no layers, a tree with common values of $\rho$ and $\beta$, and a tree built from past correlations.
- **Measurement.** Use total KL divergence, which decomposes exactly across layers.
- **Retention rule.** Keep the economic hierarchy if it ranks in the top 5% against the random trees and beats the flat model.
- **Minimum detectable effect.** Use the dispersion of the 200 random trees to determine it.

## Priorities, research council and limits

I recommend running Experiments 2.2, 3.1 and 3.3 first, in that order. The first two have adequate power with the current data. The third asks whether the term “nested” holds up on Binance.

All nine experiments share a seven-day purge, a bootstrap with 28-day blocks and Holm adjustment. Fix resistance factors and their signs before examining the results.

Confirming QPMD would require approximately two years of new data if the true improvement is 0.6% and noise remains unchanged. I recommend freezing the specification now and evaluating it prospectively from January 2027.

### How the council changed the study

| Member | Contribution adopted |
| --- | --- |
| Prover | Proved the identities, justified $\lambda=2\pi$ and showed that the total tree gap can grow. |
| Skeptic | Downgraded QPMD from winner to candidate after controlling for listings and delistings and adding price to the baseline. |
| Alchemist | Proposed most resistance factors, the baseline with mean reversion and the adjustment for searching over combinations. |

I left geometric phase out of the tests. Its sign reverses when the 28-day mean is used, so it cannot identify which series leads.

### Limits

- The categories come from E2 and reflect judgments about each asset's principal use.
- Resistance factors are market measures. None measures economic or social capital directly.
- Turnover combines five dollar-denominated quote currencies. With USDT alone, the eleven factors improved the asset-layer result by 0.84% in validation and 1.13% in testing. At the block layer, LPRM passed the search adjustment with a 3.82% improvement and $p=0.004$. I exclude that result from the findings because it depends on dropping the other currencies and I did not test it beyond validation.
- The listing and delisting controls use information observed after the forecast date. They serve as diagnostics and cannot be used in live trading.
- The minimum detectable effects assume 80% power before multiple-testing adjustment. They will be larger under Holm correction.

## Sources

- *Neguentropy Index and Principle of Proportionality*, Equations 2, 5, 8 and 11 and the applications section.
- Binance public archive, daily spot candles.
- Earlier experiments, *NPP Experiment Map*.
