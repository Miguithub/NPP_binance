# E7 | Methods and output dictionary

## Attributing the change in a local index

The unit in **factor_daily.parquet** is a parent VEE observed at two endpoints. Its key is (market, level, parent, time, lag). The level names its children. For example, an asset row compares assets within one category and a category row compares categories within one block. The root is named Binance or ETF. The time field is the later endpoint and start is the earlier one. Period labels refer to the later endpoint only. A 168-step comparison ending in July–November 2026 necessarily starts before July.

Use the E5 positive common sibling set. At each endpoint require at least two retained children and at least 90% of the parent turnover in those children. Renormalize on the intersection. The fields n and retained record the number of matched siblings and the smaller of the two coverage fractions. Drop ETF pairs across the July 2025 vendor change. The distances are endpoint comparisons. They do not sum the changes between those dates.

### Inputs and exponents

At each eligible leaf, the capacity is $a=\prod_f F_f^{w_f}$. The four baseline inputs use the 28 observations strictly before the endpoint. The lag between endpoints changes independently of that 28-step memory. The two input windows overlap for gaps below 28 steps.

| Term | Economic proxy | Binance exponent | US sector ETF exponent |
| --- | --- | ---: | ---: |
| Q | Mean count of active dollar quote routes | 0.30 | omitted |
| P | Inverse population volatility of log returns, with 0.0001 added to the denominator | 0.06 | 0.06 / 0.70 |
| M | Gross momentum, the exponential of summed log returns | 0.47 | 0.47 / 0.70 |
| D | Coupling $1/\sqrt{1.05-\rho^2}$ to BTC or SPY returns | 0.17 | 0.17 / 0.70 |

Q fields for funds are structural zeros. D responds to the magnitude of correlation in either direction. Every factor contribution below uses the input's assigned exponent. Larger contributions can reflect larger exponents, greater dispersion or stronger alignment. They cannot by themselves rank the economic importance of the underlying primitives.

For child $i$, let $A_i$ be the arithmetic mean of eligible descendant leaf capacities. At a leaf $A_i=a_i$. Normalize $A_i$ across siblings to obtain $G_i$. Define local turnover share $r_i$, surprisal $s_i=-\ln r_i$, raw index $\eta_i=G_i/s_i$, and weight $\pi_i=\eta_i/\sum_j\eta_j$. Write $\Delta$ for later minus earlier. Jeffreys divergence in nats obeys

$$
J=\sum_i\Delta\pi_i\,\Delta\ln\pi_i
 =\underbrace{\sum_i\Delta\pi_i\,\Delta\ln A_i}_{C_G}
 +\underbrace{\sum_i\Delta\pi_i\,\Delta\ln(1/s_i)}_{C_S}.
$$

The fields move, move_g and move_surprise contain $J,C_G,C_S$. Every common log normalizer vanishes since $\sum_i\Delta\pi_i=0$. $J$ is nonnegative. The contributions are signed. A negative term offsets movement in the observed index.

### Separating the inputs above the leaf level

Use the logarithmic mean $L(u,v)=(v-u)/(\ln v-\ln u)$ for unequal positive values, with $L(u,u)=u$. For each child $i$, let $K_i$ be its descendant leaves eligible at both endpoints and $T_{it}=\sum_{j\in K_i}a_{jt}$. The factor movement at the child is

$$
d_{if}=\sum_{j\in K_i}
\frac{L(a_{j0},a_{j1})}{L(T_{i0},T_{i1})}\, w_f\Delta\ln F_{jf}.
$$

Summing over factors gives $\Delta\ln T_i$ exactly. This follows because $L(a_{j0},a_{j1})\Delta\ln a_j=\Delta a_j$. The same log change holds for the mean over the fixed set $K_i$. At a matched leaf this formula reduces to $w_f\Delta\ln F_{if}$.

Restore each endpoint's actual eligible set with $d_{i,\mathrm{membership}}=\Delta\ln A_i-\Delta\ln T_i$. This signed residual includes entry, exit and changes in data eligibility inside a child. It is zero when support is unchanged. The field n_changed counts retained children with changed descendant support. n_disjoint counts those with no common leaves. Such cases would allocate the entire change to membership. None occurred in the frozen sample. Changes in the immediate sibling set itself lie outside the common-support comparison.

Each column Q, P, M, D or membership holds $C_f=\sum_i\Delta\pi_i d_{if}$ in nats. These five terms sum to $C_G$. Divide the sum of a signed term over eligible comparisons by the corresponding sum of $J$ to express it as a share of movement. Ratios can fall below zero or exceed one when channels offset each other. A zero denominator leaves the fraction undefined.

### Separating resistance movement from alignment with surprisal

Set $\ell_i=L(\pi_{i0},\pi_{i1})$, $d_{iG}=\Delta\ln A_i$, and $d_{iS}=\Delta\ln(1/s_i)$. Center each log change using $x_{if}=d_{if}-\sum_j\ell_jd_{jf}/\sum_j\ell_j$. Then $\Delta\pi_i=\ell_i(x_{iG}+x_{iS})$ exactly. For $B_{fg}=\sum_i\ell_i x_{if}x_{ig}$, the exported Gram terms satisfy

$$
J=B_{GG}+2B_{GS}+B_{SS},\qquad
C_G=B_{GG}+B_{GS},\qquad C_S=B_{SS}+B_{GS}.
$$

The two diagonal terms are nonnegative. B_GG measures squared resistance change in the geometry of the observed index, including membership. B_GS is positive when the two centered channels reinforce one another, negative when they oppose. Each signed contribution receives half the total interaction $2B_{GS}$. This distinction matters when a small net contribution hides substantial opposing movements. The diagonal is an observed weighted distance. A counterfactual change holding the other input fixed would generally change the weights.

### Comparing each factor with turnover gains

For each factor including membership, the align_ field holds $\sum_i \Delta r_i d_{if}$. A positive value indicates that share gains and factor changes tend to coincide relative to sibling competitors. The abs_ field holds $\sum_i |\Delta r_i d_{if}|$. The signed sum is invariant to a common additive shift in child log changes. The absolute sum uses the specific convention above, before sibling normalization. The ratio of their sums, when defined, is bounded by −1 and +1. It is a directional alignment measure, separate from the index movement attribution.

All identities are checked on each retained comparison. The frozen sample yields 132,932 parent comparisons. Maximum absolute errors are below $2\times10^{-15}$ nats for both the factor sum and the Gram decomposition. Restricting to dates with complete parents and lags 1, 7 and 28 recovers all 20,467 E5 market, layer and date comparisons within $5.1\times10^{-13}$ nats of the rounded E5 CSV. The accounting measures which channels coincide with changes in a given competitive set. The observations contain neither individual switching decisions nor exogenous variation that identifies substitution.

## Competitive dynamics inside each parent VEE

The immediate parent is the economic volume under study. Binance supplies seven categories containing assets, three blocks containing categories and one root containing blocks. US sector ETFs supply three groups containing funds and one root containing groups. Each of these 15 parents has its own denominator. The comparison measures redistribution of turnover on the observed common support. Industry power, individual substitutions and money moving between accounts remain unidentified.

### What changes over an interval?

For gaps of 1, 7, 14, 28, 56, 84 and 168 observations, compare the initial date 0 and final date 1. A step is a Binance UTC day or a US trading session. Keep at least two positive, scored siblings present on both dates and covering at least 90% of the parent's turnover at each endpoint. Renormalize both local share vectors and both resistance vectors on that common set. Exclude ETF comparisons that span the source change. Eligibility is local to each parent. A date can be usable for one parent and unavailable for another. The analysis conditions on endpoints, so entries, exits and intermediate reversals can be missed.

Let $r$ denote turnover share, $s=-\ln r$, and $C(x)=x/\sum_j x_j$. The normalized index is $\pi=C(G/s)$. The main specification uses the previous 28 observations for G, with Q omitted for the sector funds. Three measures answer different questions.

- **Distribution.** Total variation is $\tfrac12\sum_i |x_{1i}-x_{0i}|$ for either r or π. The effective number of siblings at the end is $1/\sum_i r_{1i}^2$.
- **Ranking.** Count the fraction of eligible unordered sibling pairs whose strict order flips. Do this for shares, for the index, and for the difference between share and index rankings on the final date. A tie contributes zero. Every share-to-index inversion must also involve a disagreement between G and share. The code checks this condition and verifies unique leaders.
- **Leadership.** Compare leaders between dates separately for r and π. Also compare the two measures at the end. These are endpoint differences. For example, a 28-day figure gives the frequency of different leaders 28 days apart, regardless of how many intervening changes occurred.

For each parent-date the signed resistance term is $J_G=\sum_i \Delta\pi_i\Delta\ln G_i$. Its share of movement is the **ratio of summed terms** $\sum_t J_{G,t}/\sum_t J_t$, where J is the Jeffreys divergence between normalized index weights. A term above $10^{-14}$ reinforces the measured change and a term below $-10^{-14}$ offsets it. Values inside this numerical tolerance count toward neither frequency. A positive contribution can accompany an unchanged leader.

### Hold final shares fixed and update only G

Construct the frozen distribution $F=C(G_0/s_1)$. Comparing F with $\pi_1$ isolates the arithmetic effect of replacing earlier resistance by final resistance at **the same final shares**. This comparison is conditional on the observed data and may include changes in the constituents of an upper-level node. It is not an intervention on market behavior. Let a be the leader of F. For each rival j define

$$
d_j=\ln(F_a/F_j), \qquad u_j=\Delta\ln G_j-\Delta\ln G_a.
$$

The leader changes exactly when at least one rival has $u_j>d_j$. A necessary condition is $\max_j u_j>\min_j d_j$. The condition can fail to deliver a new leader because the largest gain and smallest gap can belong to different rivals. The notebook checks both implications for every observation. The fraction meeting the necessary condition is a descriptive upper bound on the observed fraction of changes.

At 28 steps, pooling endpoint dates through November 2026, average maximum challenger advantages are nearly identical in Base networks and Games. The gaps to second place differ sharply.

| Parent | Dates | G fraction | Mean minimum gap | Mean maximum advantage | Exposed leaders | Revisions from updating G |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Base networks | 1,190 | 21.10% | 1.0042 | 0.1897 | 53 | 12 (1.01%) |
| Games, media and consumer tools | 1,176 | 13.45% | 0.3128 | 0.1896 | 496 | 195 (16.58%) |
| Transferable coins | 1,190 | 11.19% | 3.4146 | 0.1399 | 2 | 1 (0.08%) |
| Cyclical ETFs | 1,549 | 9.04% | 0.2350 | 0.0684 | 305 | 155 (10.01%) |

These figures describe conditional reweighting. A revision can restore the turnover leader, displace that leader or replace one alternative with another. For example, of the 195 revisions in Games, 98 restored the current turnover leader, 83 displaced it and 14 selected a different alternative.

### Concentration split

Compute the start-date HHI from the original full local turnover shares before restricting to names observed at both endpoints. For each parent, freeze the median daily HHI through December 2024. A start HHI strictly above that cutoff defines the higher-concentration group. The remaining observations form the lower group. The regime table requires **both** endpoints between January 2025 and November 2026. The classification is relative to the history of that parent. It has no antitrust interpretation. A fixed median can yield very small later cells after structural changes, so inspect both counts before drawing comparisons.

At the Binance root, 28-day turnover leaders differed on 5.76% of the higher-concentration comparisons (451 dates) and 32.27% of the lower-concentration comparisons (220 dates). Games showed 75.21% versus 71.34% (355 and 307 dates). High starting concentration did not uniformly imply slower changes. Endpoint pairs overlap and market conditions differ between groups. All comparisons in this section are descriptive.

### Output guide

- **competition_daily.parquet** has one row per market, level, parent, lag and ending time. The start column gives the first endpoint. HHI cutoff and origin concentration are hhi_cut and start_hhi. The retained fraction is the smaller of the two matched turnover coverages. Original and final leader names identify changes.
- **competition_by_vee.csv** groups observations by the period of their second endpoint. Pooled includes all available dates through 30 November 2026. December 2026 is separate. Each valid endpoint gets equal weight within a parent and horizon. Lag comparisons can differ in available dates. The number of dates is n.
- **competition_regimes.csv** contains the post-2024 comparison by start-date concentration. Fields have the same meaning as in the preceding summary. Boolean means are rates in the range zero to one.
- **tv_r**, **tv_eta** and **tv_g_update** summarize total variation of shares across dates, index weights across dates and index weights versus F. **switch_r** and **switch_eta** report changes of leader across endpoints. **eta_vs_share** compares final leaders.
- **change_by_g** reports different leaders for F and the observed final index. The unconditional frequencies **g_aligns**, **g_diverges** and **g_other** sum to change_by_g. **frozen_margin**, **max_challenge** and **leader_exposed** report the minimum gap, maximum advantage and necessary condition. The counts are **change_by_g_n** and **exposed_n**.
- **reversal_pairs** compares final share and index order. **flip_pairs_r** and **flip_pairs_eta** compare endpoint orders. **flip_pairs_g** compares F and the final index. **amplify** and **offset** report frequencies of signed contributions. **fraction_g** divides J_g_total by J_total.

## Comparing the contribution across horizons

### Main statistic

For any parent, sum each component over eligible dates and divide by the sum of Jeffreys divergences J over the same dates. For a layer, first restrict to dates with a valid pair for **every parent**. Average their signed components and their J separately with equal weights. Divide their sums over time. A large movement has greater weight in the final ratio. A percentage at layer level can therefore differ from a simple average of parent percentages. A parent uses its own valid dates. The comparisons measure differences between the two endpoints and can miss intervening movements.

The files attribution_vee.csv and attribution_layers.csv have the following fields.

- market, level, parent, period, lag and dates identify the sample. ALL is the equal-parent layer aggregation. Level names describe the children. The Binance block and ETF category layers each have one parent. Those two parent results are therefore also reported at the corresponding layer.
- net is the resistance fraction. surprise is the signed fraction for inverse surprisal. They sum to one. The fractions Q, P, M, D and membership add to net. Positive contributions align with the measured index change. A negative component offsets it. The scale is dimensionless. Multiply by 100 for the numbers reported in percentage points.
- B_GG, B_GS and B_SS are the corresponding Gram terms divided by summed J. The first two sum to net. The correlation-like statistic cosine divides the interaction by the geometric mean of the two diagonal terms. An unchanged input can leave this statistic undefined.
- mean_J and mean_G are in nats per comparison. In the layer table, net_abs averages absolute net contributions across parents and dates before dividing by total J. gross_terms applies absolute values to each factor and membership before adding. The cancellation index is 1 minus net_abs divided by gross_terms. It measures offset within an observation across factors. It excludes offset across dates.
- alignment is mean turnover-weighted alignment summed over factors. pressure_Q, pressure_P, pressure_M, pressure_D and pressure_membership divide the corresponding signed alignments by the sums of their absolute constituent alignments. A blank entry means no measurable denominator under the 1e−12 threshold. It cannot be read as zero pressure. The retained column averages the smaller of each pair's two support fractions. membership_event indicates a change in the eligible leaves behind at least one retained child.
- The competition columns keep the definitions in the leadership section. In vee_profiles.csv the seven net columns use their own horizons. All remaining metrics refer to the 28-step pooled comparison. main_driver_28 selects the largest component in absolute value within the weighted score. This is a descriptive label.

### Historical partitions

The train label ends in December 2024. Validation runs from January 2025 through June 2026. Replay covers July–November 2026 by later endpoint. December 2026 stays separate. No estimator is optimized against these labels. The sample was previously inspected.

- pooled combines the available pairs ending by 30 November 2026.
- balanced requires a valid comparison at every gap for that same later date. Names at the earlier endpoint can differ across gaps. A stricter criterion applies in the memory experiment.
- post restricts both endpoints to January 2025–November 2026. inside_replay requires both endpoints to fall in July–November 2026. A 168-step comparison cannot fit there. A blank horizon for this window means no eligible pair.

### Paired horizon contrasts

In horizon_tests.csv the contrasts are the difference in net fractions at 28 minus 1 and at 84 minus 28 steps. Within each parent or layer take the intersection of the valid **later dates** for the two gaps. The net values in this table can differ from the all-date column for that horizon. Reindex to all trading positions between the first and last retained pair. Missing positions contribute neither numerator nor denominator. Resample consecutive circular blocks of the four sums together, using 3,999 draws, then compute the two ratios on each resample. The canonical block lengths are 56 steps for the first test and 112 for the second. Repeat with double each block length. The block grid for funds uses observed sessions.

For estimated change d and bootstrap draws d*, the basic pointwise interval subtracts the 97.5 and 2.5 percentiles of d* − d from d. The two-sided centered p-value counts |d* − d| at least as large as |d|, with one added to numerator and denominator. Apply Holm correction separately to the ten layer tests and the 30 parent tests, and separately for each block choice. A family includes both contrasts. The reject field uses 5%. Use the primary flag to read the canonical results. The sensitivity tests reuse observations. The reported intervals are pointwise. Overlap, structural breaks and a small number of long independent stretches constrain inference. All tests are retrospective. No ranking of multiple candidate scores is treated as confirmatory.

## Alternative definitions of resistance

The g_screen.csv rows compare 16 Binance and seven fund specifications. First freeze eligible leaves to the main 28-step score support on each date. Build the capacity of each child by averaging the alternative leaf scores. Apply the main sibling and coverage filters. Equal resistance uses one for every eligible leaf. Its index is proportional to inverse surprisal and gives zero resistance contribution. Each individual factor uses its raw level with exponent one and a 28-observation history. PMD7 and PMD28 are equal-weight geometric means of P, M and D. LR28 is the equal-weight geometric mean of L and R. The main specification preserves E5 weights. SOURCES.md defines all eleven proxies.

Replacing the numerator changes the index weights and the divergence denominator. Fractions across alternatives cannot be added. The main split and the replacement experiment answer different questions. Inspect mean_J, mean_G, tv_update, leader_update and leader_disagreement alongside net. A large fraction may reflect scaling, correlation with activity or a particularly small denominator. The C, T, L and R inputs have direct links to turnover. The observed age proxy is left-censored. Q is sensitive to quote listings. D discards correlation sign.

## Memory and endpoint gap

The memory_grid.csv file varies the lookback w over 7, 14, 28, 56 and 84 prior observations. Every rolling input uses that window. Exponents remain fixed. Compare index changes over h = 1, 7, 14, 28, 56, 84 and 168 steps. At each date require valid capacity for all these memories and both momentum alternatives below, before building the node means. Thus all memories compare identical underlying eligible leaves for each horizon. The balanced rows also require the same end dates across all horizons. Sibling support can still change with the earlier endpoint. The overlap field gives the proportion max(0, 1 − h/w) of observations shared by two rectangular windows. At short horizons the overlap alone limits variation.

For independent equal-variance returns, a rectangular sum of the previous w returns has a difference variance of 2σ² min(h,w), because shared terms cancel. This illustrates why an elbow can appear even without an economic cycle. It puts no restriction on the ratio C(G)/J in market data. The diagonal pattern in the report refers only to maxima over the seven observed gaps. A continuous optimum or a universal competitive rhythm has not been estimated.

The momentum_kernels.csv control fixes Q, P and D at the main 28 steps and replaces the return sum in M by a weighted sum. Each set of weights has total 28 and mean age 14.5 steps. Flat assigns one at ages 1 to 28. Tent convolves vectors of ones of lengths 14 and 15 and rescales the resulting symmetric weights. Decay assigns weights proportional to b raised to age minus one over ages 1 to 84. Bisection selects b in (0,1) to match mean age. Weighted sums can have different variances despite the same mean age. The alternative kernels are an exploratory sensitivity test.

## Verification

The E5 reference CSV files are supplied with the data only for reproducibility checks. e5_daily_check.csv compares 20,467 complete layer-date distances and their components, grouped by market, layer and gap. e5_reconciliation.csv verifies 45 period ratios and their date counts at the three original gaps. The notebook checks agreement between the main replacement run and the component accounting, and between all 80 observed placebo rows and the parent or layer summaries. For portable comparisons use the packaged check.py on the 17 output tables.

## Does assigning resistance to the right sibling matter?

Redistributing a resistance vector can generate a positive measured contribution even if labels carry no useful meaning. The diagnostic keeps every local share and resistance distribution intact and changes which sibling receives which resistance. It measures how unusual the observed pairing looks under that particular reassignment scheme.

### Design

Use the main score at gaps of 1, 7, 28 and 84 steps. Pool eligible pairs ending by 30 November 2026. A step is one UTC day on Binance or one US trading session for funds. The same two endpoints, children and coverage rules apply to every reassignment.

For each seed from 72701 to 72799, draw a vector of continuous random priorities for each market, layer and parent. Sort the available siblings by priority and assign their resistance vectors in that order to the original sibling positions. Use the same assignment for both endpoints and reuse the priorities across dates and horizons. A change in eligible children can change the assignment. Fixed points and the complete identity are possible. The procedure permutes each split locally and does not require a jointly reconstructed tree above or below it.

At each endpoint rebuild the normalized index π from reassigned G and observed inverse surprisal. Let ℓ be the logarithmic mean of each sibling’s two π weights. Center the change in log resistance by its ℓ-weighted sibling mean to obtain x, and center the change in log inverse surprisal in the same way to obtain y. Compute

- B_GG = Σ ℓ x², the nonnegative magnitude due to resistance alone in this local geometry.
- B_GS = Σ ℓ x y, the signed interaction with inverse surprisal.
- J = Σ Δπ Δln π, the Jeffreys divergence of the index weights.

The implementation checks that B_GG + B_GS equals Σ Δπ Δln G. Positive B_GS means the resistance and inverse-surprisal changes reinforce each other in this geometry. Negative B_GS means they tend to offset each other. An independent alignment statistic Σ Δr Δln G uses turnover weights directly. Positive values indicate an association between share gains and relative increases in resistance.

For each parent, sum over its valid dates before dividing. At layer scope first average parents equally on dates when every parent is valid. Each assignment has its own J denominator. Report the mean of the direct turnover alignment statistic per date. Marginal medians across permutations need not add to the median of their sum.

### Reading the output

The file placebo_summary.csv has 80 rows, covering 15 parent splits and five complete layers at four horizons. In placebo_draws.parquet the 8,000 rows include observed weights under seed zero and 99 alternatives for each comparison.

| Field | Definition |
| --- | --- |
| cross | Sum of B_GS divided by total J |
| own | Sum of B_GG divided by total J |
| net | Sum of B_GG + B_GS divided by total J |
| align | Mean turnover alignment per date, in nats |
| J | Mean index divergence per date in the draws file |
| distinct | Number of different cross values among the 99 alternatives, rounded to 12 decimals |
| Suffixes p05, median, p95 | Percentiles of the 99 alternative assignments |
| Suffix rank | Descending observed rank among all 100 assignments with midranks for ties at 12 decimals |

### Findings and limits

At 28 days, Binance asset resistance accounted for 13.60% of measured index movement, versus a median of 6.42% after reassignment. Its own term was 5.72% against 6.41%. Its interaction with inverse surprisal was 7.88% against 0.07%. Each of the seven underlying categories ranked first among the 100 assignments for observed interaction, net contribution and direct turnover alignment. Thus the larger observed contribution mainly reflects how resistance changes align with share changes.

In US sector funds, the 28-session net contribution was 4.34% against 3.78% after reassignment. The interaction ranked 15th out of 100. The two-child Money split on Binance illustrates cancellation. At 28 days, the own term was 0.98% and the interaction was −0.85%, leaving about 0.14% net. That split permits only two different assignments.

Ranks are descriptive. The draws form alternative labelings of the same observations. Small groups can repeat assignments and there is no assumption that economically different siblings are exchangeable. Price and route information can enter both turnover and the resistance proxies. An extreme rank may reflect those mechanical links or other common exposure. It cannot establish investor substitution, a causal effect, an information flow over time or a future forecast gain.
