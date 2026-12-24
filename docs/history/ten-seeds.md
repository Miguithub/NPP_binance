# Ten-seed ablation of the NPP graph and loss

[Research notes](./README.md) · [Initial three-seed comparison](./three-seeds.md) · [Closing analysis](./closing-analysis.md)

## Identification question

The original cross-entropy control shared the hybrid graph and its energy proximity measure. This ablation separates two channels through which the Nested Proportionality Principle (NPP) enters the model. One changes graph edges. The other regularizes the training objective. The paired design measures the marginal contribution of each channel while holding the architecture, data and time period fixed.

## Design

The ten paired seeds were `11`, `23`, `42`, `67`, `101`, `137`, `211`, `307`, `401` and `503`. All runs used the same dataset, 20 features per node, ten-minute horizon, chronological split, purge, training-only scaler, top-k setting, architecture, optimizer, early stopping and 2,016 test observations. Training preserved time order.

1. **Persistence** predicts $p(t+1)=p(t)$.
2. **CLR-only GAT** uses the predictive loss and pure centered log-ratio similarity. With `edge_alpha_clr=1` and `edge_gamma_npp=0`, this branch skips energy proximity entirely.
3. **NPP edges only** uses the predictive loss and a hybrid graph weighting CLR similarity at 0.75 and energy proximity at 0.25.
4. **GAT + NPP** uses the same hybrid graph with an NPP-regularized objective.

Within each seed, all three graph attention networks reset their random generators to the same value, pairing the initializations for the comparison.

## Mean results

| Model | CE | KL | JS | MAE | RMSE | Aitchison | Active-node Aitchison |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Persistence | 3.056244 | 0.263938 | 0.051146 | 0.00096852 | 0.00865776 | **2.777890** | **2.872151** |
| CLR-only GAT | 2.975592 | 0.183286 | 0.039102 | 0.00084425 | 0.00727389 | 4.588169 | 3.307703 |
| NPP edges only | 2.974837 | 0.182531 | **0.038912** | **0.00084184** | 0.00727628 | 4.603160 | 3.304937 |
| GAT + NPP | **2.974289** | **0.181983** | 0.038972 | 0.00084276 | **0.00727083** | 4.657618 | 3.316537 |

GAT + NPP reduced KL by about 31.1%, JS by 23.8%, MAE by 13.0% and RMSE by 16.0% relative to persistence. All three networks beat persistence on CE, KL, JS, MAE and RMSE in all ten seeds.

## First channel · NPP in the edges

Differences subtract the CLR-only GAT from the edges-only model. A negative difference favors the new channel.

| Metric | Mean difference | 95% seed-bootstrap interval | Wins |
| --- | ---: | ---: | ---: |
| CE / KL | −0.00075448 | [−0.00097249, −0.00051255] | 10/10 |
| JS | −0.00019057 | [−0.00025049, −0.00013150] | 10/10 |
| MAE | −0.00000241 | [−0.00000291, −0.00000198] | 10/10 |
| RMSE | +0.00000239 | [−0.00000216, +0.00000746] | 5/10 |

Averaging by active node, NPP edges reduced MAE for 327 of 440 nodes and RMSE for 275. Edge construction gave the most consistent result across initializations, improving distributional fit and absolute error. A few high-share nodes dominated aggregate RMSE. Its interval crosses zero.

## Second channel · Additional NPP regularization

Differences subtract the edges-only model from the full NPP model.

| Metric | Mean difference | 95% seed-bootstrap interval | Wins |
| --- | ---: | ---: | ---: |
| CE / KL | −0.00054767 | [−0.00088862, −0.00024692] | 9/10 |
| JS | +0.00006084 | [+0.00000663, +0.00011139] | 2/10 |
| MAE | +0.00000092 | [+0.00000012, +0.00000173] | 4/10 |
| RMSE | −0.00000544 | [−0.00001476, +0.00000461] | 7/10 |

Regularization improved CE and KL consistently. The edges-only model retained lower mean JS and MAE. The small reduction in RMSE had an interval spanning zero. Regularization may correct a few large errors or errors on economically important nodes while leaving typical errors on most nodes largely unchanged.

The full model improved MAE for 48 of 440 active nodes and RMSE for 175 relative to edges alone. The aggregate gains clearly vary by node.

## Both channels together

GAT + NPP beat the CLR-only GAT on CE, KL and JS in ten seeds, MAE in nine and RMSE in seven. The bootstrap intervals lay entirely below zero for CE, KL, JS and MAE. The RMSE interval crossed zero.

The full model improved KL by about 0.71%, JS by 0.33%, MAE by 0.18% and RMSE by 0.04% relative to the neutral graph. Of the total reduction in KL from persistence to the full model, the CLR-only GAT accounted for about 98.4% and the two NPP channels for the remaining 1.6%. On this split, NPP supplied a small, measurable inductive bias. The GAT accounted for most of the predictive improvement.

## Aitchison geometry

Persistence clearly had the lowest Aitchison distance. Among the graph models, the CLR-only GAT had the best full Aitchison score and the edges-only variant had the best active-node score.

The gap with persistence remained on the 440 active nodes. Zeros and tiny shares explain only part of the discrepancy. The networks allocated mass better by CE, KL, JS, MAE and RMSE, yet reproduced some log ratios less accurately, especially in the tail. The metrics emphasize different aspects of a composition.

## Where the errors concentrate

For GAT + NPP, `U` accounted for approximately 50.9% of total squared error and BTC for 23.3%. The four largest contributors accounted for about 86%. The economic identity of `U` needs verification against the source. Such concentration allows improvements on a few nodes to move aggregate RMSE even when most nodes register no improvement.

## Scope of the 20 input features

The first operational specification used simple lags and statistical or technical transformations of shares, prices and volumes. Examples include Shannon surprisal, liquidity and stability proxies, moving averages, MACD, RSI, skewness and kurtosis. They can be constructed from available open, high, low, close and volume data and the asset's share of total turnover.

These inputs are straightforward to reproduce and adapt across digital assets. The measured NPP result required neither proprietary data, a complete order book nor specialized on-chain variables. The proxies provide only indirect measures of resistance and friction. The following candidates were outside the experiment.

- Bid–ask spread, order-book depth, imbalance and slope.
- Slippage, price impact, fees, congestion and latency.
- Intrabar realized volatility and estimators making fuller use of OHLC data.
- Conditional and asymmetric volatility models such as ARCH, GARCH and EGARCH.
- Semivariance, downside risk and other measures of asymmetry.
- On-chain metrics, flows between exchanges and holder concentration.

Even these accessible features produced a small effect that persisted across seeds. More direct measures of resistance, dissipation, constraints or friction could increase, reduce or redistribute the effect. Optimal representation remains open.

## Why MAE and RMSE differ in scale

Both retain the units of the underlying share. MAE weights absolute deviations linearly. RMSE squares the errors, takes their mean and then takes the square root, giving much more weight to large errors and extreme observations. The concentration of mass and error in a few dominant nodes can lift RMSE by roughly an order of magnitude above MAE even when most observations have small errors. The gap is informative about the error tail.

## Inference

Ten seeds measure sensitivity to initialization and optimization on one chronological split. The paired bootstrap intervals quantify that source of variation alone. The economic sample and market regime are shared by every run.

The original model selection used no test observations for hyperparameter tuning. The next stage should leave this test frozen and evaluate new walk-forward windows, fitting the scaler and graph using only each window's history.

## Proposed next experiment

Use a small prespecified grid chosen only on training and validation data. Vary the graph's energy weight, the strength of NPP regularization and feature families associated with resistance, friction, liquidity, concentration and information. This would help distinguish insufficient NPP weighting from weak proxies or a genuinely modest contribution. Confirm the chosen settings in previously unused time windows.
