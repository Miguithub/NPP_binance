# Methods and falsification criteria

See SOURCES.md for the private inputs, calendar and proxy definitions. Every test uses turnover within the stated tree. The interpretation as competition is conditional on that classification. No individual choices, cross-price elasticities or causal transfers are identified.

Within a parent, form shares r and resistance G. Surprisal is s = −ln r. Negentropy η = G/s is the raw index. Its normalized weight π = η/Ση keeps its rank. Using π to define a probability distribution is a modeling choice. H(π) is the entropy of this derived distribution. Inverse surprisal on its own gives normalized weights proportional to 1/s.

For changes, restrict both endpoints to the same eligible siblings, at least two with valid positive resistance and positive turnover. Require at least 90% of the original parent turnover on both dates. Close each vector on that set, compute s and then π. Eliminate pairs crossing the ETF supplier break. A missing parent invalidates the equal-parent layer average. daily_signals.csv reports consecutive Jensen–Shannon changes in nats by market, level and time. Its s column refers to normalized inverse surprisal and eta to π. Its placebo column cyclically reassigns resistance before the division by s. Missing results remain missing and have no interpretation as zero.

## 5.1  Locating information

Construct a same-day tree using the coverage rule above at each split. Let A(v) be the product of conditional weights from the root to v. For any two such path measures A and B with common support, group the log of each path product by its edges to obtain

- H(A leaves) = Σᵥ A(v) H(A children given v).
- KL(A leaves ‖ B leaves) = Σᵥ A(v) KL(A children given v ‖ B children given v).

The sum ranges over parents and includes root weight one. Conditional weights in the ledger use retained support. The raw_share and retained columns document the original denominator and the fraction available. Multiplying reclosed shares yields shares on the measured tree. With complete support these reproduce the raw root shares. Logarithms are natural. Divide nats by ln 2 for bits. A negative reduction in KL means resistance increased the discrepancy relative to equal resistance. This is an instantaneous reconstruction comparison. H between siblings, KL between two distributions on a date and Jensen–Shannon change between dates answer different questions.

Use node_ledger.parquet with the key (time, market, level, parent, node) to inspect 141,762 measured node records. chain_daily.csv and chain_periods.csv contain the contributions by level, aggregated over dates before dividing by the total in the latter. chain_checks.csv verifies the path identities against direct calculations. The weights in KL come from the first argument. This differs from the equal-parent averaging in the temporal exercises.

## 5.2  Accounting for movement

For two closed weights π and π′ on the same siblings, Jeffreys divergence J is the sum of forward and reverse KL. It equals Σ Δπ Δln π. Substitute ln π = ln G − ln s − ln Ση. Since Σ Δπ = 0,

**J = Σ Δπ Δln G − Σ Δπ Δln s.**

Each term can have either sign. The fractions can exceed one or be negative when terms offset each other. The identity separates contributions to a measured distance. It does not allocate causal effects or measure value flowing between nodes. For static distance replace the first endpoint by uniform r and G. Their normalized index and inverse-surprisal weights are also uniform.

In attribution_daily.csv, move_g is a signed contribution in nats. In attribution.csv it is a ratio of sums after averaging parents with equal weights within a date. Pointwise percentile intervals use 1,999 circular resamples of blocks of 28 calendar positions where at least 56 positions exist. Missing dates keep their place. The reported date is the second endpoint. matched_dates.csv makes the 1-, 7- and 28-step comparisons on common dates and then requires both endpoints inside the period. Main, PMD7, PMD28 and LR28 are defined in SOURCES.md. This descriptive sensitivity analysis carries no threshold for declaring a predictive improvement.

## 5.3 · Which competitors change places?

The descriptive object is an ordering within a single parent. An ordinal change preserves neither the quantity of turnover nor the identity of those who trade. The second question is predictive. Does the observed ordering anticipate the next seven-session ordering better than either input and two additional controls?

### Exact threshold for a reversal

Let $0<r_i,r_j<1$, $s_i=-\ln r_i$, $G_i>0$ and $\eta_i=G_i/s_i$. When $r_i>r_j$,

$$
\eta_j>\eta_i \quad\Longleftrightarrow\quad
\frac{G_j}{G_i}>\frac{-\ln r_j}{-\ln r_i}>1.
$$

Agreement of the share and resistance rankings forces the same ordering under the index. A reversal therefore indicates that a resistance advantage exceeded a precise threshold set by local shares. Renormalizing all resistance values by the same positive number leaves this decision unchanged. The code checks for violations of this property across all observed sibling pairs. At a singleton the ratio is undefined.

### Matching, calendar and concentration

At each forecast origin retain siblings with positive finite resistance and interior shares. Require at least two names covering at least 90% of current parent turnover. Keep the original local shares in the index. The future target is each eligible name's mean daily local share over the following seven observations. The target keeps the full future parent denominator. A later exit retains its observed zero share. Future participation is never a predictor or an eligibility condition. No tied leaders occurred. Lower-place ties receive average ranks.

Compare January 2025–June 2026 with July–November 2026. These windows have already been examined. The former ends with a seven-step outcome followed by seven purged observations. The latter requires the entire seven-step outcome to mature by November 30. ETF steps use observed sessions. Remove ETF windows crossing the July 3 2025 source change, including 36 earlier steps for returns and the seven-session retention check. The 28-step retention diagnostic further requires a complete prior source history at the lag. Both retention comparisons require the same eligible names at the two endpoints. Positive support matches all measured parent turnover at the displayed precision for these comparisons.

Each parent gets equal weight within a date. Eligible dates then get equal weight. A rank correlation here is Spearman's correlation across siblings. A temporal retention number compares two snapshots of the **same** measure. A future-ordering score instead compares a current measure against the next seven-session share ordering. A leader switch means that this future ordering displaces today's share leader. This definition differs from counting adjacent daily rank changes. Branch counts are descriptive, with overlapping observations. On a two-name split Spearman only takes values −1 and +1. With three names only a handful of values are possible. The reported effective count is the reciprocal sum of squared shares after restriction to the common support and renormalization.

### Predictive criterion and falsification

The null for each level and market is that the mean daily rank advantage of η is nonpositive against at least one rival in at least one of the two windows. Rivals are current share, current G, trailing seven-session mean share through the origin, and η computed after reassigning the observed G values among the same siblings. The placebo preserves the daily resistance distribution and the true share vector. For two to five siblings, average over all assignments including the identity. For larger sets, average 199 random assignments generated from fixed random priorities per parent. The priorities are reused across dates so that unchanged support preserves the reassignment. The placebo is conditional on the measured score distribution. No individual investor behavior is identified.

Average the paired score difference by date before 3,999 circular resamples of 28-session blocks. Preserve empty calendar positions inside the observed span. The two percentile endpoints are pointwise 95% intervals. One-sided p-values use the centered paired bootstrap, including a finite-draw correction. The maximum of the eight constituent p-values tests the joint requirement. Each of five resulting p-values enters the study-wide Holm family. No parameter is trained on either historical evaluation window.

### Results

| Replay level | Share | G | η | Trailing share | Reassigned η | η differs from share leader | η differs from G leader |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Binance assets | 0.8962 | 0.6383 | 0.8883 | 0.9034 | 0.8540 | 5.48% | 57.24% |
| Binance categories | 0.8573 | 0.3059 | 0.8527 | 0.9406 | 0.8556 | 1.37% | 26.48% |
| Binance blocks | 1.0000 | 0.9075 | 1.0000 | 1.0000 | 1.0000 | 0.00% | 18.49% |
| US sector ETFs | 0.8761 | 0.3354 | 0.8798 | 0.8747 | 0.8677 | 3.03% | 46.13% |
| ETF groups | 0.9899 | 0.2980 | 0.9747 | 1.0000 | 0.9865 | 0.00% | 42.42% |

Binance asset rankings illustrate why persistence and prediction should be separated. Mean 28-day retention reached 0.8597 for η, 0.8367 for share and 0.7064 for G. At seven days the corresponding values were 0.8849, 0.8594 and 0.8906. Yet next-week η ordering fell behind the trailing-share benchmark in both windows. The replay deficit was 0.01514 with a 95% interval for η minus the rival of −0.02606 to −0.00277. Against reassigned η, the gain was 0.03424 with an interval of 0.03004 to 0.03815. Correctly matching G to each asset matters for this score, though share history alone remained more informative about the next ordering.

Across 1,022 Binance category-days in the replay, η chose a different asset from the current share leader 56 times. In 21 cases its replacement led the next seven-session average. This covered only 21 of 198 subsequent leader switches. The average fraction of sibling pairs where G and share disagreed was 25.26%. The index reversed 5.10% of all pairs on average. Among pooled conflicting pairs, it followed G in 20.07%. The last measure weights by pair counts, so large groups contribute more.

Concentration matters for interpretation. The transferable coins category averaged only 1.18 effective members and had no leader reversal. Games, media and consumer tools averaged 7.69 effective members and showed 16 reversals across 146 replay days. Neither the Binance block ordering nor the ETF group leader offered a change of leader in that window. Perfect hit rates there give no evidence of early detection. US sector ETFs had a small replay advantage over current share of 0.00370 with a 95% interval from −0.00606 to +0.01178, following a validation deficit of 0.01382. No market and level met the complete predictive criterion.

### Files

- `rank_daily.csv` records each parent-date, leaders, matched support, rank correlations, pair counts and historical retention. Blank retention entries indicate a source break or a different eligible set.
- `rank_branches.csv` separates the parent markets in each period. A blank conditional hit rate means there was no switch.
- `rank_summary.csv` aggregates parents and dates by market and level.
- `rank_contrasts.csv` contains the four paired comparisons, confidence bounds and raw directional p-values per market, level and period.


## 5.4  Reconstruction on the simplex

For any positive π and G on the same known support of two or more members, the continuous function f(z) = Σ exp(−zGᵢ/πᵢ) decreases strictly from the support size to zero. Solve f(z) = 1 by 62 bisections between zero and ln(n) divided by the smallest Gᵢ/πᵢ. Recover rᵢ = exp(−zGᵢ/πᵢ). Given r and π instead, normalize πᵢ(−ln rᵢ) to recover G. The numeric tests check both identities. A rank alone has no such inverse. Many different G and r pairs yield the same π.

decode_daily.csv reports the maximum absolute reconstruction error for the known inputs, and total variation distances for earlier G, equal G and the earlier share vector. Total variation is half the sum of absolute component differences. decode_summary.csv uses the median across observed parent-dates and maximum across exact checks. All these reconstructions condition on today's π. No forecasting performance follows.

leader_cases.csv contains all disagreements with a subsequent outcome. holm.csv contains the five predictive decisions from 5.3. Only those five composite questions enter that family.
