# E4 · Where does turnover redistribute?

The new question is whether the *location* of a distributional change is useful after controlling for its overall size. The same historical calendar and price/turnover measurement rules apply as in E3. This is an exploratory design. The study did not preregister a new holdout. The last window was already available to prior work.

## Information accounting

Let p and q be adjacent, nonoverlapping seven-observation means of daily shares. Write m = (p+q)/2. Use natural logarithms and 0 log 0 = 0. The Jensen–Shannon divergence equals

$$
J(p,q)=H(m)-\tfrac12 H(p)-\tfrac12 H(q).
$$

For parent c let its two masses be P_c and Q_c. Its conditional divergence uses the mixing weight α_c = P_c / (P_c + Q_c). That quantity generally differs from one half. Decomposing the entropy of the mixture gives

$$
J(p,q)=J(P,Q)+\sum_c \tfrac{P_c+Q_c}{2}
J_{\alpha_c}(p_{\mid c},q_{\mid c}).
$$

If a parent is present in only one window, its conditional term is zero. If absent in both, its contribution is zero. Consecutive differences of divergences at increasing levels of aggregation produce exactly these weighted conditional terms. Apply the rule again from categories to blocks. The components are nonnegative up to numerical precision. They sum to the original divergence in nats. Each reported fraction divides summed component divergence by summed total divergence over the same dates. This is not an estimate of net financial flows.

The first distribution pair measures past rotation. A second pair compares the current seven-session mean share with the product of current sibling-normalized resistance scores down each path. Ineligible scores receive zero mass. We exclude dates if resistance does not close to a distribution. The primary score depends on the hierarchy. The flat_G sensitivity instead normalizes the same raw leaf scores once across the market, before any labels are used. Its baseline is different. Compare model losses as well as relative gains.

## 4.1 · Is the split informative?

At t forecast divergence between the current seven-session mean and the next seven-session mean. Regress on present rotation, its trailing 28-session mean, concentration (sum of squared shares), the seven-step log change in total turnover and the total resistance mismatch. The expanded model adds the conditional components of both rotation and mismatch, dropping the outer term in each because their sum is already present. Fit a ridge model on training-standardized columns with intercept and a unit penalty on the sum-of-squares scale. Clip forecasts to [0, ln 2]. Keep the training fit fixed. Mean squared error is reported in squared nats.

Two hundred label permutations preserve economic branch sizes and nesting. Keep both leaf distributions fixed for the test of decomposition, retrain each rival and rank by ascending error. In the main design this rank is conditional on the original resistance vector. The flat_G version removes the economic label dependence of that vector. A successful decomposition must beat the benchmark and land among the best 5% in both comparison periods.

## 4.2 · Does a second market help?

In each direction, the rival uses the complete domestic model plus five foreign aggregate features. The extension adds only foreign branch components. Select the last observation strictly earlier by calendar date and no more than five days old. No same-date return enters from the other market. There is no filling of domestic closures. UTC dates and US sessions remain distinct. The target remains the domestic seven-step distributional change. Common news and asynchronous measurement preclude structural or causal interpretation.

## 4.3 · Does the grouping concentrate change?

This additional diagnostic was motivated by the first descriptive results. For the same 200 random label assignments, calculate the proportion of total rotation between terminal groups, including any higher blocks. Count the assignments with a fraction at least as high as the observed assignment. Add one to numerator and denominator. The one-sided question is whether groups account for *more* between-group change than size-matched alternatives. The strongest contrast was selected after viewing prior results. The effect is descriptive. The identical decomposition appears in both runs because the turnover distributions are unchanged.

## 4.4 · What changes with a wider denominator?

Aggregate all available cataloged dollar-quoted base assets, regardless of date of entry or exit. Define a first child as the original formation cohort, with a second child covering the rest of the observed turnover. The two-group divergence isolates changes in their combined shares. It cannot expose an internal reshuffle if that leaves their relative mass unchanged. Also report the median of the one-session Fisher–Rao distances for the wider panel and for the original 100. These descriptive quantities use every applicable date, with no seven-step forecast restriction. A change in universe can change the distance even when the same 100 instruments keep their internal ranking.

## Inference and checks

Start domestic fits in August 2023. Use only training outcomes matured by seven sessions before January 2025. Compare January 2025–June 2026 with an additional seven-session purge, then July–November 2026 with outcomes completing by November 30. ETF histories restart at the July 3 2025 source change. Exclude forecast windows crossing that boundary. Use 3,999 circular 28-session date blocks, leaving gaps in their original calendar positions. The one-sided centered bootstrap compares paired losses. Use the maximum required p-value across periods and, where applicable, permutation ranks for each composite rule. Apply Holm across the six main market-by-test comparisons. Four flat-score diagnostic comparisons form a separate family. The last window is short and overlapping labels reduce independent information further.

The notebook verifies nonnegative components, exact closure, input hashes and matching wider-market volumes for the original assets. Source dates, names, units, factor formulas and initial windows are in SOURCES.md. The wider panel is a separate descriptive branch and cannot change any regression fit.

## Results inventory

- coverage and route_coverage audit node activity and raw route observations.
- daily_components and decomposition report weighted contributions by date and period. ETF block columns are structurally absent.
- forecast and predictions give paired comparisons and daily errors recoverable from target and prediction columns.
- permutations and location give null ranks, distribution summaries and between-group shares.
- holm records family-level decisions.
- flat_G contains the complete sensitivity experiment.
- breadth_daily and breadth_periods describe cohort mass, daily distance and the wider two-group comparison.
