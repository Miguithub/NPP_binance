# Initial comparison across three paired seeds

[Research notes](./README.md) · [Ten-seed follow-up](./ten-seeds.md)

## Design

Three paired seeds, `11`, `23` and `42`, used the same chronological test set of 2,016 observations. The data, features, chronological boundaries, purge, training-only scaling, graph construction using past information, hyperparameters and early-stopping criterion stayed fixed. Only initialization and other sources of training randomness varied.

The four outputs were as follows.

1. Persistence forecasts $p(t+1)$ with $p(t)$.
2. The cross-entropy GAT uses a logit head trained solely with predictive cross-entropy. The initial study called this model the free GAT.
3. GAT + NPP uses the same type of predictive head with NPP regularization.
4. The NPP energy head outputs $\operatorname{softmax}(-gp/\eta)$ from the GAT + NPP model.

## Mean results

| Model | CE | KL | JS | MAE | RMSE | Aitchison | Active-node Aitchison |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Persistence | 3.056244 | 0.263938 | 0.051146 | 0.000969 | 0.008658 | **2.777890** | **2.872151** |
| Cross-entropy GAT | 2.974464 | 0.182158 | **0.038953** | 0.00084247 | 0.00727189 | 4.600872 | 3.307978 |
| GAT + NPP | **2.974079** | **0.181773** | 0.038959 | **0.00084213** | **0.00726282** | 4.648013 | 3.309358 |
| NPP energy head | 2.974332 | 0.182026 | 0.039079 | 0.00084416 | 0.00727752 | 4.616565 | 3.307269 |

Relative to persistence, GAT + NPP reduced KL by about 31.1%, JS by 23.8%, MAE by 13.1% and RMSE by 16.1%.

## Marginal effect of regularization

GAT + NPP beat the cross-entropy GAT on CE and KL in two of three seeds and on MAE and RMSE in all three. Mean differences were about −0.000385 for CE and KL and −0.00000907 for RMSE. JS was effectively tied.

The bootstrap interval for CE and KL extended slightly across zero. Three seeds provide a preliminary operational check. Claims of statistical significance or robustness would be premature.

## Energy head

Across all three seeds, the energy head had higher CE, KL, JS, MAE and RMSE than the main GAT + NPP output, along with lower full Aitchison distance. The regularized main head allocated observed mass better. The energy parameterization more closely reproduced the relative log-ratio geometry.

Restricting Aitchison distance to active nodes substantially narrowed the differences among network outputs. Zero and very small shares account for much of the observed compositional discrepancy.

## The shared graph limits the comparison

The cross-entropy GAT used the same hybrid graph as GAT + NPP.

$$
A_{ij,t}=0.75\,S^{\mathrm{CLR}}_{ij,t}+0.25\,S^E_{ij,t}.
$$

Energy proximity used $E(t)=-\operatorname{CLR}(p(t))$ available at the forecast origin. Both models therefore received energy information through the graph before their losses differed. This comparison measures what NPP regularization adds to an encoder that already uses energy information. Estimating the full treatment effect requires a neutral graph.

## Control design proposed at this stage

The next experiment called for a pure centered log-ratio (CLR) graph with `edge_gamma_npp=0` and `edge_alpha_clr=1`. The full comparison would include the following variants.

1. A GAT with pure CLR edges.
2. A GAT with a hybrid graph and predictive loss alone.
3. A GAT with the hybrid graph and NPP regularization.
4. The coupled energy head.
5. A later standalone energy model.

This separates energy in the edges from energy constraints in the objective.

## Provisional conclusion

The network models substantially improved on persistence for the first five metrics. NPP regularization had a small, consistent advantage in MAE and RMSE over the control used here. The shared graph may explain part of the similarity between models. These three seeds warranted the next comparison. They could establish neither a causal economic effect of regularization nor general superiority.
