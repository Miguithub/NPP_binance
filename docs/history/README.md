# Intraday NPP research notes

[Intraday overview](../intraday.md) · [Repository overview](../../README.md)

These English editions preserve five historical studies, including their original estimates, checks, limitations and next steps. Read the closing analysis together with the earlier reports. The same benchmark appears in several comparisons. Revisiting one test period does not create independent evidence.

| Research question | Evidence | Full note |
| --- | --- | --- |
| Can an energy parameterization approximate the main predictive output? | Two heads sharing one graph encoder | [Energy and predictive heads](./energy-heads.md) |
| What does regularization add when both models already share energy-based edges? | Three paired seeds on 2,016 ten-minute intervals | [Three-seed comparison](./three-seeds.md) |
| How much comes from graph construction and how much from loss regularization? | Ten paired seeds, a pure CLR control and two NPP variants | [Ten-seed ablation](./ten-seeds.md) |
| Can BTC's share help classify volatility regimes? | Earlier exploratory estimates and the subsequent A–K testing protocol | [BTC share and regimes](./btc-regimes.md) |
| Where did the continuous forecast gains survive? | Development sweeps, error concentration, compositional geometry, discrete levels and transitions | [Closing analysis](./closing-analysis.md) |

## Comparing results

The joint graph experiments forecast transaction shares one ten-minute interval ahead. They use one chronological test period. The graph labeled free in the first three-seed experiment included energy-based edges. The later CLR-only control removes that channel. The subsequent BTC regime study addresses a different target. Its earlier exploratory estimates and the later [classifier results](../intraday.md) correspond to different stages.

CE denotes cross-entropy, KL denotes Kullback–Leibler divergence, and JS denotes Jensen–Shannon divergence. MAE and RMSE measure absolute and quadratic share errors. Aitchison distance measures discrepancies in centered log ratios. Lower values are better for all six. Higher macro F1 and balanced accuracy are better for the classification tasks.

## Original analyses

- [Joint graph notebook](../../Modelo_GAT_NPP.ipynb)
- [Model comparisons and development tests](../../GAT_crypto_contraste_experimental.ipynb)
- [BTC topology notebook](../../Importancia_topologia_informacional_BTC.ipynb)
- [Ten-seed mean scores](../../resultados/ablacion_10_semillas/resumen_por_modelo.csv) and [paired contrasts](../../resultados/ablacion_10_semillas/contraste_emparejado_resumen.csv)

The translations introduce no new model fits. Historical identifiers and filenames used in commands or source links remain unchanged for reproducibility. Original input databases and model weights are outside this documentation.
