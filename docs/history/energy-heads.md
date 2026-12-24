# Two output heads in the same NPP-regularized graph network

[Research notes](./README.md) · [Three-seed follow-up](./three-seeds.md)

## Scope

The GAT + NPP prediction and the NPP energy prediction are two output distributions from a single regularized graph attention network. They share the same 20 features per node, graph built from information available at the forecast origin, attention layers and latent representation $h$.

The comparison asks whether a more constrained output parameterization can deliver similar performance given the same internal information. Testing whether NPP needs fewer data would require a separate experiment.

## Main predictive head

The main head maps each node representation to a logit.

$$
z_j=w_z^\top h_j+b_z,\qquad p_j=\frac{e^{z_j}}{\sum_k e^{z_k}}.
$$

Softmax makes the shares positive and ensures they sum to one. The logits can learn any relative pattern supported by the graph representation. Training conditions that flexibility on NPP. Alongside predictive cross-entropy, the objective penalizes deviations from the proposed energy relation.

## NPP energy head

From the same representation, the model estimates two positive latent quantities.

$$
gp_j=\sigma(w_{gp}^\top h_j+b_{gp}),\qquad
\eta_j=\operatorname{softplus}(w_\eta^\top h_j+b_\eta)+\varepsilon.
$$

It then forms a relative energy and a normalized distribution.

$$
E_j=\frac{gp_j}{\eta_j},\qquad
q_j^{\mathrm{NPP}}=\frac{e^{-E_j}}{\sum_k e^{-E_k}}.
$$

This head must construct its logits from the energy ratio $gp/\eta$. It implements the partition form proposed by NPP directly.

## How the objective couples the heads

$$
\mathcal L=\mathcal L_{\mathrm{CE}}(p,y)
+\lambda_{\mathrm{NPP}}\mathcal L_{\mathrm{residual}}
+\lambda_E\mathcal L_{\mathrm{CE}}(q^{\mathrm{NPP}},y)
+\lambda_\eta\mathcal L_{\mathrm{anchor}}
+\lambda_S\mathcal L_{\mathrm{smooth}}.
$$

- The first cross-entropy trains the main predictive head.
- The NPP residual penalizes the gap between $\log p$ and the energy identity $-E-\log Z$.
- The second cross-entropy trains the energy head to predict observed shares directly.
- Anchoring $\eta$ reduces scale indeterminacy during optimization.
- The smoothness penalty discourages excessively abrupt changes in energy over time.

The energy head therefore influences the shared representation during training.

## Reference run

| Metric | GAT + NPP | NPP energy head | Energy minus main |
| --- | ---: | ---: | ---: |
| Cross-entropy | 2.974420 | 2.974582 | +0.000161 |
| KL | 0.182114 | 0.182276 | +0.000161 |
| Jensen–Shannon | 0.038999 | 0.039103 | +0.000104 |
| RMSE | 0.007270 | 0.007277 | +0.000006 |
| MAE | 0.000842 | 0.000844 | +0.000001 |
| Aitchison | 4.682563 | 4.660449 | −0.022114 |

The table retains the differences reported in the original run. Subtracting the displayed rounded columns can differ in the final decimal. Lower values are better. The main head has a slight advantage on the first five metrics and the energy head has a slight advantage on Aitchison distance.

## Interpretation

The flexible solution lies close to the output the model produces using $\operatorname{softmax}(-gp/\eta)$. Within this architecture the energy parameterization retains most of the prediction quality. The shared encoder and an objective explicitly designed to align both heads can account for some of their agreement. This evidence supports internal compatibility. It cannot establish uniqueness, a causal law or a minimum information requirement.

## Identification

Given only transaction shares, the effective relative energy $E_j=gp_j/\eta_j$ is identifiable up to the additive constant that leaves softmax unchanged. The two latent terms cannot be interpreted separately as observed economic capital and resistance. Such an interpretation requires independent external proxies and further identifying restrictions.

## Tests proposed at this stage

1. Train a standalone energy model without the flexible head.
2. Remove feature families one at a time.
3. Repeat across multiple initialization seeds.
4. Use multiple out-of-sample time windows.
5. Test paired differences by date and node.
6. Audit dominant nodes, especially the ticker `U`.

A standalone energy model retaining performance with fewer features or parameters would provide direct evidence for a more parsimonious representation. The [closing analysis](./closing-analysis.md) records the follow-up experiments completed in this research cycle.
