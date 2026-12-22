# Technical supplement | Nested proportionality

## Interpretation and units

The central distinction is between a restriction on observed volumes and a test of economic behavior. A child and its parent refer to the same type of activity in the same unit over the same interval. Nominally similar turnover can still count the same trade twice. Treat any cross-asset sum of vendor-reported activity as a basket statistic. Unique transaction counts, common investors, accessible substitutes and a binding common budget cannot be verified from the panels alone.

For a leaf $i$ and an ancestor at distance $K$, write the path as $V_{i,0},\ldots,V_{i,K}$. With positive volumes and disjoint exhaustive children,

$$
q_{ik}=\frac{V_{i,k-1}}{V_{i,k}},\qquad I_{ik}=-\ln q_{ik},\qquad
\frac{V_{i,0}}{V_{i,K}}=\prod_{k=1}^{K}q_{ik}=\exp\!\left(-\sum_{k=1}^{K}I_{ik}\right).
$$

The manuscript's state index is $\eta_{ik}=g_{ik}/I_{ik}$. If recomputed at the same date from the observed shares and $g_{ik}\ne 0$, the potential $\Phi_i=\sum_k g_{ik}/\eta_{ik}$ reproduces $-\ln p_i$ mechanically. Here $p_i=V_{i,0}/V_{i,K}$. With a closed system $\sum_i e^{-\Phi_i}=1$. More generally, a common residual in $\log p_i=-\Phi_i+u$ must satisfy $u=-\log\sum_i e^{-\Phi_i}$. An unrestricted leaf-specific residual cannot identify the proposed mechanism. When $q=1$ the index is singular. When $g=0$ and $0<q<1$ the index equals zero and the inverse ratio is undefined. No inverse is needed for the forecast.

## 01 · Time-series diagnostics

For the log levels of each leg and each log ratio $x_t=\ln V_{A,t}-\ln V_{B,t}$, estimate the ADF auxiliary equation

$$
\Delta x_t=d_t'\gamma+\rho x_{t-1}+\sum_{j=1}^{p} a_j\Delta x_{t-j}+\epsilon_t.
$$

ADF tests $\rho=0$ against $\rho<0$. KPSS tests a stationary disturbance around the chosen deterministic terms. Evaluate intercept and intercept plus trend in levels, and an intercept in changes. The Zivot–Andrews test endogenously selects one candidate break. A separate least-squares split is descriptive. The Engle–Granger regression $\log V_{A,t}=\alpha+b\log V_{B,t}+e_t$ tests no cointegration using the residual process. Interpret only pairs passing the integration-order screen. A fitted slope and a test of $b=1$ are distinct. We do not claim the latter.

## 02, 04 and 06 · Reciprocal displacement

Let $r_{A,t}=\Delta\ln V_{A,t}$, $Y_t=r_{A,t+1}$ and $D_t=r_{B,t}$. The effect is a conditional projection on an innovation. Define residuals $\tilde Y_t=Y_t-\hat\ell(X_t)$ and $\tilde D_t=(D_t-\hat m(X_t))/s$. Then

$$
\hat\beta_{B\to A}=\frac{\sum_t\tilde D_t\tilde Y_t}{\sum_t\tilde D_t^2},\qquad
H_{0,B\to A}:\beta_{B\to A}\ge0,\quad H_{1,B\to A}:\beta_{B\to A}<0.
$$

In 02, separate forward ridge fits estimate the two nuisance functions. The basis contains lags, calendar variables, price and volatility controls, nonlinear transforms and interactions. The scale $s$ is the out-of-fold innovation SD in 2019–20. Interpret $100(\exp\hat\beta-1)$ as the relative change in the growth factor for one reference SD. The validation blocks select penalties. A five-session gap precedes each block. The one-session response is primary, while $r_{A,t+2}$ is a timing check.

In 04 and 06, $s=1$ and nuisance fits are in-sample linear projections on the same controls. Include $r_{A,t}$, seven lags of each growth rate, both prior log levels, calendar terms and segment intercepts. A proportional source increase $\delta$ corresponds to $100[(1+\delta)^{\hat\beta}-1]$ percent in the fitted growth factor. A 10% increase uses $\delta=0.10$. The sample resets at every gap.

Let $\psi_t=\tilde D_t(\tilde Y_t-\hat\beta\tilde D_t)$ and $Q=\sum_t\tilde D_t^2$. Compute Bartlett HAC uncertainty with the degrees-of-freedom factor $c$ specified in each notebook,

$$
\widehat{\mathrm{Var}}(\hat\beta)=\frac{c}{Q^2}\left[\sum_t\psi_t^2+2\sum_{h=1}^{H}\left(1-\frac{h}{H+1}\right)\sum_{t\sim t-h}\psi_t\psi_{t-h}\right].
$$

Use $H=10$ sessions externally and $H=14$ days on the venue. Products cannot cross gaps in the venue design. Apply Holm within each primary six-arrow family. For tree $T$ and all directed sibling comparisons $E(T)$, the strict tree null is $\bigcup_{e\in E(T)}\{\beta_e\ge0\}$ against $\bigcap_{e\in E(T)}\{\beta_e<0\}$. Require temporal sign stability as well. Multiplicity control per arrow makes this a conservative eligibility criterion. Neither a failure nor a pass identifies a structural causal effect.

In 04 independently rotate the source residuals inside each contiguous segment. The diagnostic is the fraction of alignments whose residual cross-product is at most the observed value, including the original alignment. It relies on approximate circular invariance. Require negative signs under 1% and 99% clipping as well. In 06 correct all 546 distinct directions jointly across 315 balanced trees. The synthetic large-effect case checks implementation. It is not a power estimate for smaller real-world effects.

## 03 · Forecast experiment

Aggregate taker buys and sells within each child, then set $g=(B-S)/(B+S)$. At each split $j$, use $z_{jt}=\ln(V_{L,t}/V_{R,t})$. Forecast $z_{j,t+h}-z_{jt}$ with ridge regression after training-only scaling, clipping and centering. For a target month all training outcomes precede its earliest origin. The predictor includes history, size and weekday controls. The component model adds $(I,g,|g|,gq,gI,g^2)$ for both children of every node. The full model adds $\eta$. Duplicate information can still alter an estimator's approximation or regularization.

$$
\hat q_{Lj,t+h}=\operatorname{logit}^{-1}(z_{jt}+\widehat{\Delta_h z}_{jt}),\quad
\hat q_{Rj,t+h}=1-\hat q_{Lj,t+h},\quad
\hat p_{i,t+h}=\prod_{j\in\mathrm{path}(i)}\hat q_{ij,t+h}.
$$

The flat model forecasts changes in centered log shares and applies softmax. Local fits see their own node's inputs including $\eta$ and shared context. Persistence repeats the last share vector. The primary horizon is one UTC day. The seven-day check scores a single future day. All models use the same target dates. The decomposition is exact,

$$
L_t=D_{\rm KL}(p_t\Vert\hat p_t)=\sum_i p_{it}\ln(p_{it}/\hat p_{it})
=\sum_j p_{\mathrm{parent}(j),t}D_{\rm KL}(q_{jt}\Vert\hat q_{jt}).
$$

For each baseline $b$, let $d_t=L_{b,t}-L_{\eta,t}$. Test $H_0:\mathbb{E}d_t\le0$ against $H_1:\mathbb{E}d_t>0$. Relative gain is $100\bar d/\bar L_b$. Preserve pairs, draw 4,999 circular block bootstrap samples, use the centered null for one-sided p-values and percentile intervals for gains. Four primary comparisons receive Holm correction at 5%. Block length 14 is primary, 7 and 28 are sensitivity choices. No simultaneous confidence coverage is claimed. Require positive half-year gains and at least 1% pooled improvement against components as an additional research convention. The finite-sample threshold has no monetary interpretation.

The SOL interval uses the order statistic of rank $\lceil(90+1)0.9\rceil$ from the last 90 absolute errors with target strictly earlier than the origin. Clip bounds at zero and one. Report empirical coverage and width. Dependence and changing regimes preclude an exchangeability guarantee. The largest 5% of realized absolute log changes in total turnover define a retrospective stress set.

## 05 · Diagnostic event and next identification design

For event date $t_0$ omitted from both windows and $h$ equal to 5, 10 or 20 trading sessions, compute

$$
C_h(X)=h^{-1}\sum_{s=1}^{h}\big[\log X_{t_0+s}-\log X_{t_0-s}\big],\quad
C_h(A/B)=C_h(A)-C_h(B).
$$

Convert with $100[\exp(C_h)-1]$. Overlapping historical Wednesday contrasts are descriptive ranks, not randomized assignments. The announcement can directly change both markets. Anticipation, a false notice and inflation news invalidate an exclusion argument. Sources are linked in 05.

A future identification test could randomize pair-specific fee reductions across eligible trader clusters at each split, with arms $Z\in\{A,B,0\}$. Estimate the intention-to-treat change in rival activity $\tau_{B\to A}=\mathbb E[V_A\mid Z=B]-\mathbb E[V_A\mid Z=0]$ alongside the own response. Predefine a minimum meaningful effect, sample size, cluster inference and interference checks. Test both directions and aggregate cross-venue activity to detect routing. A fee instrument for traded volume would require a separate exclusion argument. No matched-treatment design or geographical panel is available here.

## References

- M. A. Arnold Barroso. Negentropy Index and Nested Proportionality Principle working manuscript, equations 2, 11, 16 and 19–23.
- [Time-series double machine learning](https://doi.org/10.1093/ectj/utag019). Context for dependent data. Experiment 02 uses forward residualization.
- [Giacomini and White, Tests of Conditional Predictive Ability](https://doi.org/10.1111/j.1468-0262.2006.00718.x). Context for forecast evaluation. Experiment 03 uses its own paired block test.
- [SEC approval order](https://www.sec.gov/files/rules/sro/nysearca/2024/34-99306.pdf), [SEC account statement](https://www.sec.gov/newsroom/speeches-statements/gensler-x-account), [US CPI release](https://www.bls.gov/news.release/archives/cpi_01112024.htm).
