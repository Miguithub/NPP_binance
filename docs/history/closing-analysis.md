# Closing analysis of the ten-minute GAT and NPP experiments

[Research notes](./README.md) · [Ten-seed ablation](./ten-seeds.md) · [Comparison notebook](../../GAT_crypto_contraste_experimental.ipynb)

**Consolidated on 9 September 2026.** This analysis follows the model comparison and ten-seed ablation incorporated into the main branch. It documents earlier runs. The update produced no new experimental results.

This note closes the exploratory cycle on the available data and predictions. Further development of the dataset, architecture and principle remains possible. The earlier notes record the sequence of decisions and should be read with the qualifications below.

## Scope and provenance

The original update preserved the preceding 67 notebook cells, including code, outputs, metadata and notes. It expanded only the existing section 25. Evidence came from notebook outputs and notes, ten-seed ablation summaries and saved development tables. A reference run, a mean across seeds and a node-level summary have different denominators. Each result below retains its own aggregation.

The experiment studied 471 nodes on ten-minute bars, forecasting one bar ahead. The reference test comprised 2,016 time points. The outcome was each asset's share of transaction volume. The separate five-minute extraction pipeline serves a different study.

The original GitHub release included the notebook, the closing note, three development summary tables and a verification record. Earlier three-seed and ten-seed tables were already in the repository. External artifacts, model weights and raw inputs remained outside that release.

## Continuous forecasts

In the original ten-seed chronological test, GAT + NPP reduced cross-entropy (CE) by approximately 2.68%, Kullback–Leibler divergence (KL) by 31.05%, Jensen–Shannon divergence (JS) by 23.80%, mean absolute error (MAE) by 12.98% and root mean squared error (RMSE) by 16.02% relative to persistence.

The gains over the neutral GAT were much smaller. KL fell 0.71%, MAE 0.18% and RMSE 0.04%. The edges-only model had lower mean JS and MAE than the full regularized model. Which model leads depends on the metric.

For a fixed target, CE and KL differ by the target's entropy. They supply the same evidence about paired differences. These continuous forecast gains cannot establish profitability, predict price direction or identify $gp$ and $\eta$ causally. Features built from open, high, low, close and volume data (OHLCV) and the share simplex are preliminary proxies for the proposed mechanism.

## Architecture, index and identification

The graph attention network processes the full vector of shares. Each node represents an asset with its own history and factors. Attention combines messages from neighbors. A final softmax normalizes across assets. In the ten-seed ablation the neutral GAT uses pure centered log-ratio (CLR) similarity. Earlier models labeled free could still use hybrid edges.

Three settings affect different parts of the model.

- `gamma_npp` changes the mixture of historical CLR similarity and energy proximity used to select and weight edges. Edge weights enter attention as a logarithmic bias. Training determines how the model uses incoming messages. The setting gives no direct command to raise or lower a node's share.
- `lambda_scale` changes the weight of auxiliary NPP loss terms during training.
- `lambda_geometry` penalizes CLR discrepancies in the predicted distribution.

The intraday notebook also supplies a feature equal to a price exponential moving average (the original variable `EMA_precio_1m`) divided by Shannon surprisal. The primary ablation changes edges and loss. It does not isolate the marginal contribution of this negentropy feature.

The $gp$ and $\eta$ heads are latent. The energy parameterization uses $q_{\mathrm{NPP}}=\operatorname{softmax}(-gp/\eta)$. For positive shares, $E=-\operatorname{CLR}(p)$ represents relative energies. Zeros require the documented numerical treatment. The ability to express a distribution through energies is a mathematical property. The empirical question is whether the representation or constraints improve forecasts beyond the training sample. Shares alone cannot separately identify the two latent variables as economic causes.

## Reference run and ten-seed ablation · Sections 10–13

In the reference run, GAT + NPP beat persistence on RMSE at 427 of 440 active nodes. Against the comparison GAT in that run, it won on RMSE at 246 nodes and on MAE at 163. These counts describe one fit and illustrate how unevenly the advantage varies across nodes and metrics.

In the ten paired seeds, all three GAT variants beat persistence on CE, KL, JS, MAE and RMSE. Relative to the CLR-only control, NPP edges improved CE, KL, JS and MAE in all ten seeds. The full model had the best mean CE, KL and RMSE. Edges alone had the best mean JS and MAE. The incremental gain over the neutral GAT was much smaller than the overall gain over persistence.

Persistence retained the lowest Aitchison distance in the original ablation, including the active-node analysis. Small masses and zero treatment strongly affect log ratios, so both mass and geometry measures matter. RMSE is a point summary of errors. It gives neither a confidence band nor a symmetric error interval. The seed bootstrap describes sensitivity to training randomness on the same chronological sample. It cannot quantify uncertainty across future regimes.

## NPP strength · Section 15

A grid of 16 settings and three seeds favored `gamma_npp=0.50` and `lambda_scale=1.00` in the tested region. Validation CE was 2.961361 against 2.963339 for the control without either treatment, a reduction of approximately 0.0668%. Increasing the edge contribution improved mean CE over this range. The response to regularization was nonlinear, with a favorable region between 0.5 and 1 in the recorded runs.

The winning graph weight of 0.50 sat on the grid boundary. These data cannot establish monotonicity beyond that boundary or a universal optimum. The best CE setting worsened Aitchison distance by about 3.26% and CLR-MSE by 6.57% against the control. In 34 of 48 runs the selected epoch was the maximum of 20. The cap leaves convergence and saturation unresolved.

## Internal identification · Section 16

With the hybrid graph fixed, the `energy_ce` term on its own yielded validation CE of 2.961651 against 2.962534 for predictive loss alone. The residual also helped slightly. Adding terms did not guarantee additive improvements. These are interventions on model components, with no identification of economic causes.

The standalone energy head reached CE of 2.969290, approximately 0.23% worse than the predictive control head with the same graph. It lowered Aitchison distance by about 14% and CLR-MSE by 26%. This alternative changes the balance between mass allocation and geometry. The results cannot verify that the latent variables measure actual capital.

## Compositional coherence · Section 17

| Geometry penalty | Validation CE | Aitchison | CLR-MSE |
| ---: | ---: | ---: | ---: |
| 0 | 2.961797 | 4.633726 | 21.531628 |
| 0.001 | 2.964038 | 2.133120 | 4.981605 |

In this sweep, `lambda_geometry=0.001` lowered Aitchison distance by about 54% and CLR-MSE by 77% while increasing CE by roughly 0.076%. Its attractiveness depends on how the objectives are weighted. Increasing the penalty to 0.01 improved geometry a little more at a greater CE cost.

The final metrics cannot reveal whether gradients from the predictive and geometric objectives are compatible. That requires measuring their inner product on shared parameters during training. These geometry gains belong to the models trained with the penalty. They do not apply to frozen predictions from models trained without it.

## Dominant nodes and the tail · Sections 18–19

`U` and BTC accounted for approximately 74% of squared error in GAT + NPP. The ten largest contributors accounted for about 92.5%. The identity of `U` still requires verification against the source columns. The CE and KL advantage over the neutral GAT survived removal of dominant nodes followed by renormalization. That advantage therefore extended beyond the dominant nodes.

Removing components and restoring the unit sum changes what is evaluated. This is a sensitivity check on existing predictions without retraining. Tail nodes can show tiny MAE alongside large CLR errors. A measured zero can reflect inactivity, missing coverage or data construction. Each needs a separate assessment before drawing conclusions about structural absence.

## Stability within the test · Section 20

The recorded daily summary showed all three GATs beating persistence on CE/KL, JS, MAE and RMSE in all 14 daily blocks.

| Comparison against the neutral GAT | CE/KL wins | JS wins | MAE wins | RMSE wins |
| --- | ---: | ---: | ---: | ---: |
| NPP edges only | 14/14 | 14/14 | 14/14 | 7/14 |
| GAT + NPP | 14/14 | 12/14 | 12/14 | 8/14 |

The original ablation's geometric deterioration also persisted. These daily counts show consistency within the observed period, particularly for the edge channel. Weights remained frozen across blocks of the same test. Cumulative summaries overlap, and separate days can remain serially dependent. A walk-forward evaluation with retraining would answer a different question.

## Level bins and transitions · Sections 21 and 21.b

A close continuous forecast can fall in the wrong interval. Persistence led several comparisons of exact level classification. Frequent stays can drive high overall accuracy. The analysis therefore distinguishes remaining in the current bin, changing bins and reaching the correct destination.

The pooled bin-change detection results below cover 447 nodes whose training shares varied.

| Model | Change recall | Precision | F1 | False alarms among stays |
| --- | ---: | ---: | ---: | ---: |
| Neutral GAT | 32.08% | 52.27% | 39.75% | 6.38% |
| NPP edges only | 33.32% | 55.47% | 41.63% | 5.82% |
| GAT + NPP | 32.77% | 52.63% | 40.38% | 6.42% |

The edges-only model offered the best balance here, yet detected only one-third of changes. Correctly identifying a change still leaves its destination uncertain. Persistence predicts every stay and misses every change by construction. The gain from detecting changes may be too small to offset the false alarms in overall accuracy.

Nodes with constant training shares generated many false alarms at tiny thresholds and warrant a separate cohort. Per-node macro averages and observation-pooled metrics have different denominators.

## Share loss, stability and gain · Section 22

Define $\Delta p_j=p_j(t+1)-p_j(t)$. Each node has a threshold

$$
\tau_j=\max\left(\operatorname{median}_{\mathrm{train}}(|\Delta p_j|),10^{-8}\right).
$$

The rule defines statistical relevance. Its numerical floor does not determine economic materiality.

| Model on nodes varying in training | Accuracy | Balanced accuracy | Macro F1 |
| --- | ---: | ---: | ---: |
| Persistence / modal bin | 57.21% | 36.47% | 27.02% |
| Neutral GAT | 57.19% | 45.11% | 43.60% |
| NPP edges only | 57.99% | 45.99% | 44.95% |
| GAT + NPP | 56.71% | 45.30% | 44.21% |

The edge channel improved macro F1 by about 1.34 percentage points over the neutral GAT using unrounded values. It was particularly useful for share losses, with 39.22% recall, 79.10% precision and 52.42% F1 against 49.24% F1 for the neutral GAT. For gains, all three networks had precision near 28–29%. The full model achieved the highest recall at 39.25% and F1 at 33.08%, with many false alerts.

The full model detected more changes above threshold than the edges-only variant, with recall of 51.67% against 50.34%. It also raised more false alarms, 29.19% against 26.64%. The detection F1 difference was about 0.05 percentage points. For nodes constant during training, near-perfect recall came with a 100% false-alarm rate for relevant changes. This gives poor discrimination. These descriptive averages establish neither significance across time nor persistence in every seed.

## Inactivity and positive-share quartiles · Section 23

Training data determine cutoffs separately for each asset. Inactivity forms its own class. Eligible positive observations define the quartiles. The study discretized existing continuous predictions without training a classifier.

| Model | Accuracy | Balanced accuracy | Macro F1 |
| --- | ---: | ---: | ---: |
| Modal training bin | 28.22% | 25.04% | 12.22% |
| Neutral GAT | 37.56% | 30.10% | 27.06% |
| NPP edges only | 37.66% | 29.91% | 26.89% |
| GAT + NPP | 37.07% | 29.72% | 26.40% |
| Persistence | 47.71% | 38.58% | 38.58% |

Using the original unrounded results, persistence beat the best GAT for each metric by about 10.04 percentage points in accuracy and 11.52 points in macro F1. Its advantage extended beyond majority-class accuracy. The graph networks beat the modal training bin and fell short of the last observed state. Full NPP did not improve this task. Among GATs, the neutral variant had the best balanced metrics.

A closer continuous forecast can land across the wrong bin boundary. This is one plausible explanation. Quartiles guarantee neither a balanced test set nor a balanced inactivity class. These results delimit the task and cannot alone diagnose overfitting.

## Activity and transitions · Section 24

Activity means that the observed share exceeds a specified threshold. Each threshold defines a different target. The table covers all eligible nodes. The best GAT for accuracy can differ from the best GAT for macro F1.

| Threshold | Persistence accuracy | Best GAT accuracy | Persistence macro F1 | Best GAT macro F1 |
| --- | ---: | ---: | ---: | ---: |
| 1e-8 | 97.36% | 89.43% | 74.79% | 64.04% |
| 1e-6 | 94.91% | 87.99% | 71.45% | 59.59% |
| 1e-4 | 83.30% | 83.17% | 68.70% | 66.77% |

Persistence led overall. At 1e-8 the GATs predicted activity for every observation among the variable nodes. Recall and the false-positive rate both reached 100%. High accuracy there reflected prevalence.

Persistence cannot anticipate state changes. For the cohort constant during training and the 1e-4 threshold, GAT + NPP detected 36.14% of activations, with 39.01% precision and 37.44% F1. Persistence had zero recall. This is a localized gain. Choosing 1e-4 as the optimal threshold after examining the test would bias the comparison.

## What this research cycle established

The GATs improved continuous predictions of the distribution of shares. NPP added modest incremental value that depended on representation, loss and task. Several comparisons favored the graph channel. Persistence remained particularly strong for discrete levels and states.

Ten seeds measure optimization uncertainty conditional on one dataset. They cannot provide ten independent samples of the economic process or replace time-series resampling. Pairing each seed with the same deterministic benchmark does not create ten independent benchmarks. Repeated analyses of the same test are exploratory. Even strictly time-ordered features cannot remove bias from designing subsequent analyses after inspecting that test. Earlier references to preregistration or an untouched test describe the original stage alone.

These results establish neither causality nor universal validity. They give no evidence that the system is approaching a fundamental limit of decomposition.

## Does the NPP representation help?

Within this experiment, the comparison of otherwise similar GATs with and without NPP in the edges found small, consistent gains on several distributional metrics.

> The relational NPP representation contains useful structure for predicting selected aspects of the system under the data, architecture and protocol evaluated here.

The term *informational topology* refers specifically to graph connections and weights. A transformation of the same underlying data can improve the model's inductive bias without supplying new external information. The analysis cannot establish separate identification of $gp$ and $\eta$, and the results in sections 23 and 24 rule out generalizing the advantage across tasks.

The approach has a conceptual parallel in [SpotV2Net by Brini and Toscano (2025)](https://doi.org/10.1016/j.ijforecast.2024.11.004). Their intraday volatility model uses volatility and covolatility measures at nodes and volatility-of-volatility features on edges. The shared idea is structured relational information in a GAT. The targets, variables and markets differ. The present study neither replicates that paper nor uses it to validate NPP.

## Three proposed follow-ups at the close of this cycle

| Study | Required design | Question |
| --- | --- | --- |
| Walk-forward retraining | Use rolling or expanding windows. Retrain at each origin with available history, internal chronological validation and a horizon-specific purge. Fit graph, scalers and model selection only on the past. Evaluate the next untouched block. | Does the advantage persist as the period and training set change? |
| Market regimes | Define volatility, liquidity, concentration or stress from contemporaneously available information. Fit cutoffs on training data. Compare models by regime, reporting sample support and time-series uncertainty. A regime-conditioned model would require its own training. | Under which market conditions does NPP help? |
| GAT trained directly on bins | Choose level, change or activity before the test. Estimate cutoffs on training data and train a classification or ordinal head with an appropriate loss. Compare persistence and the modal bin. Report macro F1, balanced accuracy, confusion matrices, transitions and calibration. | How much of the categorical disadvantage comes from training on a different continuous target? |

A softmax over classes within each node does not force reconstructed shares to sum to one across assets. A future bin model must specify how it preserves or restores that constraint. Class definitions must be fixed independently of the reused test.

These proposals remained unexecuted at the time of this note. Each requires a predefined protocol and evaluation blocks unused for configuration selection. Preserve chronological order, exclude future information and save recoverable outputs for each run.
