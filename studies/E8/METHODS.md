# E8 research design

## Forecast question

The performance question is whether a functional form of the nested proportionality principle improves the next week's turnover-share forecast. The descriptive question asks whether the score reproduces the ordering of the following week's mean shares. A good description of large assets need not identify future gainers.

For conditional share $r=y_p$ at an edge, let $s=-\ln r$. The resistance $G$ is a positive sibling-normalized capacity. The main Binance experiment uses three edges per path and four factors per capacity. Sector funds have two edges and three factors. Both trees and their full-data origins are specified in SOURCES.md. Nothing in E8 projects the current market to new securities that were outside the formation cohort.

| ID | Local map | Design |
| --- | --- | --- |
| F01 | $s^G$ | Requested positive power |
| F02 | $s^{-G}$ | Requested inverse power |
| F03 | $G/s$ | E5 and E7 negentropy |
| F04 | $G/(1+s)$ | Bounded above by G |
| F05 | $G/(G+s)$ | Saturating map of F03 |
| F06 | $\exp(-Gs)=r^G$ | Power applied directly to share |
| F07 | $r/(1+Gs)$ | Share discounted by the product |
| F08 | $rG$ | Joint share and capacity |
| F09 | $Gs$ | Product with surprisal |
| F10 | $\exp[-\tfrac12\ln^2(G/r)]$ | Proximity of normalized capacity to share, with fixed unit bandwidth |

F01 and F02 coincide at $r=e^{-1}$. At fixed G the first decreases in r, the second increases. The derivative of the first with respect to G has the sign of $\ln s$, which changes when share crosses $e^{-1}$. Changing the normalization of G within a sibling group changes these exponents. The experiment keeps the E7 convention throughout. No sign restriction or cross-sibling reclosure is imposed after computing the ten raw values. When harvesting rank scores the largest value is always ranked first. In forecasting the linear projection can learn a negative coefficient.

## Outcome, calendar and eligibility

Write $R_{it}$ for a leaf's observed share of the root. Its value equals the product of conditional shares on the path, an identity checked in the code. The supervised outcome is

$$
y_{it}=\ln \max\left(10^{-8},\frac17\sum_{h=1}^{7} R_{i,t+h}\right)
       -\ln \max\left(10^{-8},\frac17\sum_{h=0}^{6} R_{i,t-h}\right).
$$

Use seven UTC days for Binance and seven observed US sessions for funds. Each future root denominator includes every measured constituent. It is never restricted to the assets that receive a forecast. The target measures change in participation, not return on investment.

At the origin t, require 28 consecutive available input records ending at t. Every local path share and combined G must lie in (0,1) and primitive values and rolling root-share means must be valid and positive. There is no requirement of future participation. This support rule differs from the matched endpoint accounting in E7, which could use later membership. Missing prices can remove a name from the predictor panel. Fresh listings cannot contribute a full history immediately. The sample table shows the retained fraction of the root denominator by split.

A complete record includes backward rolling summaries. Twenty-eight input records are therefore longer in raw data coverage than 28 candles. At the earliest record, momentum needs a further 28 prior returns and the previous close. No record uses a later close. For ETFs, remove observations whose input history or target straddles the July 2025 change of source. No interpolations between exchange sessions enter this calculation.

Use training through 2024, validation from January 2025 through June 2026, and a retrospective July–November 2026 replay. Finish training and validation outcomes seven full observations before the next split. The last replay outcome must mature by 30 November. Parameters are fit on training only. Neither family selection nor checkpoint selection refits on validation. Earlier studies had already explored these periods, ruling out a fresh confirmatory interpretation. No December data enter the predictive comparisons.

## Matched representations

At each input step compute log root share, log root surprisal, log trailing seven-step mean share and log trailing 28-step mean share. Each rolling mean includes that input step. Preserve observation order.

| Model | Predictors |
| --- | --- |
| M0 | E2 benchmark specification, using only the current log share, log surprisal and unlogged 28-step mean of the root share |
| Flat | All 28 records of the four root variables |
| Local | Flat plus log local shares at each layer |
| F01–F10 | Local plus one original-scale score per layer and step, with separate linear coefficients |
| RG | Local plus log sibling-normalized G at each layer and step |
| Raw | Local plus individual log sibling-normalized factor inputs at each layer and step |
| MLP, LSTM | Same predictor stack as RG |
| MLP_share, LSTM_share | Same predictor stack as Local |
| MLP_raw, LSTM_raw | Same predictor stack as Raw |

Raw gives the network freedom to learn how to combine the primitives without receiving the composite or any fixed NPP map. At a higher node each primitive is averaged over active scored leaves and normalized across siblings independently. This operation generally differs from first taking the weighted geometric mean and then aggregating capacities. The raw and G-based arms therefore supply two representations of related data. They can differ in informational content at upper layers. Parameter counts and optimization differ across architectures. Identical calendar dates and features for the paired controls do not imply equal model complexity.

M0 uses one unit of loss weight per date, divided equally over its eligible names. Other ridge models use that same rule. Standardize each predictor column using weighted training moments and allow an unpenalized intercept. Minimize the sum of these daily mean squared errors over training plus the penalty times the sum of squared slopes. Fix M0's penalty at 1. For every other linear model choose the smallest validation loss among penalties 0.1, 1, 10, 100 and 1000. The linear models see the original magnitudes of the ten functions before training standardization. The network arms instead standardize each channel over the full training sequences. All trained models are common across assets within a market. No asset identifier, calendar shortcut or future membership flag enters a feature.

## Second notebook and interpretation

The separate E8_Formula_Only.ipynb calculation was added after inspecting early ETF evidence. It isolates the role of share controls. The now models get only the current score at each layer. The path models get the 28 most recent such scores. A ridge fitted on training data maps each input set to the same log-share target. Even the isolated scores require calibration because a positive score cannot directly represent a signed change. For the two log-power cases the complete design matrices are negatives of each other, the objective is invariant to flipping every slope, and the fitted predictions match numerically. This does not constrain the raw-score fits.

The formula-only table includes Flat, Local and current or historical log inputs r and G for comparison. Select each arm's formula by validation MSE. Exploratory percentage intervals use paired 28-step circular blocks. These extra comparisons never replace choices in the main notebook. A difference in performance cannot establish an independent information source beyond the input variables or a structural law of investor substitution.

## Unrestricted neural benchmarks

The dense network and the LSTM use the same 28 observed records per origin and the same training, validation and replay masks. A step corresponds to a UTC day on Binance or a recorded US trading session for funds. The caller standardizes each input channel on training data. A stack with an additional input set receives its own model fits. The feature definitions and masks upstream of these functions determine which economic information is observable. Neither neural architecture hard-codes a negentropy formula, a monotonicity restriction, a sign constraint or the potential winner.

### Architecture

- **MLP.** Flatten the ordered $28\times d$ input, use one fully connected layer with 32 tanh units and a scalar linear readout. There are $32(28d+1)+33$ trainable parameters.
- **LSTM.** Use one recurrent layer of width 12. Initialize its cell state and hidden state to zero for every input sequence. Apply a linear scalar readout to the last hidden state. There are $48(d+12+1)+13$ trainable parameters. All four gates have independent input and recurrent weights in two stacked matrices with a single vector of 48 biases.

For each step, the gate equations are

$$
[u_f,u_i,u_o,u_g]=x_t W+h_{t-1}U+b,\qquad
c_t=\sigma(u_f)\odot c_{t-1}+\sigma(u_i)\odot\tanh(u_g),\qquad
h_t=\sigma(u_o)\odot\tanh(c_t).
$$

The sigmoid is evaluated as $(1+\tanh(u/2))/2$. Backpropagation runs through all 28 steps. The notebook checks every parameter of a small double-precision instance of each architecture against a two-sided finite difference on a weighted synthetic sequence. The step is $10^{-5}$ and the maximum allowed absolute gradient error is $10^{-7}$.

### Estimation

Each network minimizes weighted mean squared error. Rescale training weights to mean one. Compute the target's weighted mean and population standard deviation from the training split only. Fit the standardized target and transform predictions back to the original units for validation and replay. Shuffling permutes whole training windows, preserving the temporal order within each window.

Initialize each weight matrix independently from a uniform distribution bounded by $\pm\sqrt{6/(n_\text{in}+n_\text{out})}$, using dimensions of the stacked matrices where applicable. All biases start at zero except LSTM forget-gate biases, which start at one. Each architecture uses independent NumPy generator runs for seeds 81, 82 and 83. The precision for training is float32. There is no dropout, weight decay, warm start, state carry between observations or clipping of final predictions.

Train 12 epochs with batches of up to 512 windows, Adam learning rate 0.003, moment coefficients 0.9 and 0.999, bias correction and denominator offset $10^{-8}$. Clip each minibatch's global gradient norm at one before updating Adam. The loss divides by batch size, giving an unbiased gradient for the unit-mean weighted training objective under uniform sampling.

### Checkpoints and outputs

At epochs 3, 6, 9 and 12 average predictions equally across the three seeds. Select the epoch with the smallest weighted validation MSE of this ensemble, breaking exact ties in favor of the earlier epoch. Freeze that epoch for all three seeds. Only then predict the replay observations. The neural selection code never uses replay labels. Comparisons on a previously studied replay remain historical.

- Each training CSV has 32 rows per market and input stack, one row for each model, checkpoint and seed plus one ensemble row at each checkpoint. Seed zero denotes the ensemble. Its validation MSE scores the averaged prediction. Its online training MSE is the mean of the three seed-wise training losses, computed from pre-update predictions during that epoch and restored to original squared units. It differs from the loss of evaluating a fixed checkpoint on all training windows. The selected flag marks all three seeds and the ensemble at the selected epoch.
- Each seeds Parquet file contains the original zero-based input row index and split, alongside predictions for the selected epochs of the six individual runs. The arithmetic mean of each architecture's three columns gives its final prediction. Row indices refer to the aligned market input before subsetting to validation and replay.

The same input history and temporal split make the two architectures directly comparable within a stack. An explicit index can still differ from an unrestricted regressor in parameter count, representation and optimization. A difference in loss measures the behavior of the specified pipeline on this sample. It cannot establish an inherent limit for a class of functions or identify causal transmission across layers.

## How the contest is scored

Each forecast concerns the change in the log of an asset's mean root share over the next seven observations relative to its mean over the seven observations ending today. A step is a UTC day for Binance and an observed session for the US funds. Each share average has a floor of $10^{-8}$ before taking logs. Eligibility uses information through the forecast origin. An eligible name that subsequently records no observed turnover for a week remains in the main score.

### Selection and comparisons

Each market has its own validation contest. Within each family choose the lowest validation mean squared error, breaking exact ties by the following fixed order.

| Family | Alternatives in selection order |
| --- | --- |
| F | F01 through F10 |
| MLP | Combined G, shares only, individual primitives |
| LSTM | Combined G, shares only, individual primitives |
| Share | M0, Flat, Local, MLP_share, LSTM_share |

Architecture labels in a contrast identify the selected member of that family. A neural architecture can therefore win with shares alone. Read the candidate and rival columns for the actual model names. The Share family intentionally overlaps the neural families. If both selections point to the same model, the comparison has zero gain and p-value one. The ten primary comparisons use the chosen formula against MLP, LSTM, Share, RG and M0, the chosen MLP against LSTM, M0 and Share, and the chosen LSTM against M0 and Share. Additional comparisons of individual specifications with M0 help explain the results. They are exploratory.

### Unit of observation and loss

All models use identical eligible observations. For model $m$ and date $t$, with eligible cross section $A_t$, the primary daily loss is

$$
L_{mt} = \frac{1}{|A_t|}\sum_{i\in A_t}(y_{it}-\widehat y_{mit})^2.
$$

Average over dates with equal weight. This prevents a day with more active names from dominating the comparison. Smaller MSE wins on that measure. Each model's reported rank uses the smallest rank occupied by a tied value. The replay rank across all individual specifications is a descriptive result. Family selection remains fixed by validation.

Secondary measures average daily mean absolute error, exact sign agreement with the realized change, and daily cross-sectional Spearman rank correlation between forecasts and realized changes. Sign zero matches zero only. Spearman uses midranks for ties and is undefined on a day if either vector is constant. The ic_dates column records the number of defined days. The daily IC here covers the full eligible cross section of one market, whereas the direct score diagnostic examines siblings within a parent.

### Inference and limitations

For candidate $c$ and rival $b$, the primary loss difference is $d=\overline{L_b}-\overline{L_c}$. A positive sign favors the candidate. Percentage gain is $100d/\overline{L_b}$. When the rival has zero loss the percentage is undefined. The bootstrap samples complete vectors of daily losses jointly, with 3,999 circular moving-block draws, 28 consecutive origins per block and the original number of dates per draw. Whole-date resampling keeps contemporaneous cross-asset dependence within each daily loss. Overlapping seven-step labels and market conditions can induce dependence beyond the chosen block length.

The pointwise basic interval for the absolute difference subtracts the 97.5th and 2.5th percentiles of $d^*-d$ from $d$. The percentage interval uses percentiles of the resampled ratios. The two intervals need not agree on inclusion of zero because the resampled denominator changes and the interval constructions differ. The centered two-sided test counts draws with $|d^*-d|\geq |d|$, adding one to numerator and denominator. Holm adjustment controls the ten primary comparisons in each market separately at 5%. A rejection supports the direction indicated by the difference. A failure to reject leaves both real differences and sampling noise possible. These tests address a zero difference. The size of the point estimate should be checked separately against any practical threshold.

Validation selects models. It receives no inferential intervals. The replay is a previously inspected historical period and the figures condition on the fitted models. The bootstrap does not retrain them or add uncertainty from architecture choices. Only a few 28-step blocks fit in the replay. All results are retrospective, particularly the fine distinctions between models with similar errors.

### Sensitivities and output files

Repeat the paired calculations for the selected models on each of seven origin offsets, starting from the first replay date. Seven steps separate successive forecasts in the same offset, so their future weeks do not overlap. The offsets share observations with one another. The nonexit sensitivity removes only rows with a zero future average. The floor sensitivity recomputes both logged averages using $10^{-6}$. Both keep the original model fits and selections fixed. A change of winner in these checks signals dependence on evaluation conventions.

The output files use a market prefix.

| File ending | Contents |
| --- | --- |
| _selection.csv | Validation choice and the two MSE values for each family |
| _scores.csv | Individual model scores, ranks and gain versus M0 by period |
| _daily.csv | Date, model, eligible count and the four daily measures |
| _comparisons.csv | Candidate, rival, difference in squared log units, percentage gain and intervals. Blank inferential fields on validation and blank Holm decisions on exploratory rows reflect the design. |
| _stability.csv | Fixed-model replay sensitivities for each primary contrast, including the full replay under all |

## Direct ordering without calibration

The descriptive check takes the last observed values in each 28-step input sequence. It evaluates each formula within the immediate parent of the asset, using its local share $r$, resistance $G$ and surprisal $s=-\ln r$. Higher scores always rank first. No sign, coefficient, layer or memory length is chosen using this check. Fitted models can learn to reverse a sign and use other dates or layers. This diagnostic therefore answers a different question from the forecast error comparison.

### What is being ranked?

Within the siblings eligible at the origin, compare the raw score with two outcomes. The first is the next seven-step mean of root share. The second is the log change of that mean relative to the trailing seven steps, using the same floor as the forecast. The root denominator for each future date retains all measured members, including those outside the forecast sample. An absent asset can have zero future turnover. The reported leader is the highest future mean among the eligible names in that parent.

Calculate Spearman rank correlation separately for each parent and date. Average parents equally within a date and weight scored dates equally within a split. A group must contain at least three eligible siblings. Exclude groups with any ties in either outcome or a constant score for any model to keep the comparison paired. Those exclusions did not remove any validation or replay parent-dates here. Use average ranks for other score ties. A leading tie of size k receives 1/k credit when it includes the eventual leader. Overlapping weeks are dependent observations.

Three identities explain why ten formulas yield fewer distinct orderings.

- F02 is the reciprocal of F01. The two raw rank correlations have opposite signs.
- F05 equals F03 divided by one plus F03. This preserves its full order.
- F06 equals the exponential of negative F09. Their orders are reversed.

The code also verifies that local and root share rankings agree among siblings on one date. Their denominators are then common positive constants. This equivalence need not hold after averaging shares over dates. The two seven-step mean controls and targets here use root shares.

### Results

Binance supplied 3,724 validation parent-dates and 1,022 replay parent-dates. The sector fund sample supplied 888 and 297. None of the 5,931 groups failed the ranking eligibility checks.

| Replay sample | Score | Future share IC | Change IC | Leader hit |
| --- | --- | ---: | ---: | ---: |
| Binance | F01 | −0.7700 | +0.0471 | 0.10% |
| Binance | F02 | +0.7700 | −0.0471 | 78.96% |
| Binance | F03 | +0.8801 | −0.0109 | 79.35% |
| Binance | F08 | +0.8921 | −0.0247 | 79.16% |
| Binance | Current share | +0.8887 | −0.0325 | 79.16% |
| Binance | Trailing mean | +0.8887 | −0.1121 | 80.72% |
| Sector funds | F01 | −0.8741 | +0.0478 | 0.67% |
| Sector funds | F02 | +0.8741 | −0.0478 | 77.44% |
| Sector funds | F03 | +0.8815 | −0.0428 | 78.79% |
| Sector funds | F08 | +0.8815 | −0.0401 | 78.79% |
| Sector funds | Current share | +0.8771 | −0.0448 | 77.78% |
| Sector funds | Trailing mean | +0.8714 | −0.1152 | 79.12% |

F08 slightly improved on current share for ranking future share levels in both replay samples. On sector funds, its validation IC was 0.8971 against current share at 0.9045. The high level correlations coexist with small and often negative correlations with change. Reversing F01 preserves its information about ordering but changes which end is called the leader. These comparisons are descriptive and do not establish a forecast gain.

### Table guide

For each market, the rank_daily CSV gives one row per model and origin. The rank CSV summarizes each model and split. The fields ic_future, ic_change and leader_hit are the two mean rank correlations and the fraction of correct leaders. Candidate counts refer to eligible panel rows and represented parents before the extra ranking requirements. Exclusion fields small_parents, tied_targets and flat_scores count mutually exclusive parent-dates in that order. The eligible counts measure retained parent-dates and asset-dates. Counts repeat across models and should be read once. The dates and scored_dates fields distinguish available dates from dates with a valid comparison.

## Results guide

In the main directory, each market prefix identifies an independent analysis. Read the selection file for the four validation winners. The finalists table supplements the formula and two neural picks with three fixed comparators. The vs_share_pct column measures gains against the chosen share model, Flat on both panels. The comparisons file reports the adjusted tests on the primary rows. Higher percentage gains favor the candidate. Lower raw MSE is better. The scores file covers all specifications and the daily file gives date-level performance. The stability file contains replay sensitivities.

The predictions Parquet files include the time, asset and original panel row. Join a seeds file to the corresponding market's predictions using the row identifier. The training files trace the network fits. The seed_scores files summarize individual runs. The ridge files record penalties. Each rank file summarizes the unfitted score orderings. Each rank_daily file retains date-level results. The sample, coverage and route_coverage files document eligibility and sources.

The solo directory contains the formula-only predictions, tuning results, model scores, daily losses and paired contrasts. Use the path rows for the 28-record analysis. Use the now rows for a single observation. All dates and all market identifiers refer to the same panels as the main notebook.
