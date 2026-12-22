# Intraday crypto volume forecasts

[Research overview](../README.md) · [Joint model](../Modelo_GAT_NPP.ipynb) · [Model comparison](../GAT_crypto_contraste_experimental.ipynb) · [BTC regimes](../Importancia_topologia_informacional_BTC.ipynb)

## Forecasting the full distribution

The target is the vector of transaction volume shares across crypto assets in the next ten-minute interval. Each asset is a node in a graph attention network (GAT). A softmax layer ensures that predicted shares sum to one. The experiment asks how much a prior based on the Nested Proportionality Principle contributes through graph edges and an additional term in the loss function.

The panel expresses stablecoin-pair turnover in current US dollars. Twenty node features use information through the forecast origin, including price and volume histories, Shannon surprisal, liquidity and stability measures, moving averages, MACD, RSI, skewness and kurtosis. The intraday index divides a price exponential moving average by surprisal. The [daily study](../experiments/multilayer_npp/03_forecast/) uses signed taker imbalance as its numerator.

The training pipeline uses chronological splits, purging, training-only scaling and ordered batches. The unconstrained graph uses centered log-ratio (CLR) information. The edge-only variant changes the graph. The full variant also changes the objective.

## Paired comparison across ten seeds

All models share a chronological test set of 2,016 observations. Each entry is an average across seeds. Lower values indicate smaller errors.

| Model | Cross-entropy | KL | Jensen–Shannon | Node MAE | Node RMSE | Aitchison |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Persistence | 3.0562 | 0.2639 | 0.0511 | 0.000969 | 0.008658 | **2.78** |
| Unconstrained GAT | 2.9756 | 0.1833 | 0.0391 | 0.000844 | 0.007274 | 4.59 |
| GAT with NPP edges | 2.9748 | 0.1825 | **0.0389** | **0.000842** | 0.007276 | 4.60 |
| GAT with NPP edges and loss | **2.9743** | **0.1820** | 0.0390 | 0.000843 | **0.007271** | 4.66 |

[Model means](../resultados/ablacion_10_semillas/resumen_por_modelo.csv) · [Individual seeds](../resultados/ablacion_10_semillas/metricas_globales_por_semilla.csv) · [Paired differences](../resultados/ablacion_10_semillas/contraste_emparejado_resumen.csv)

All three GAT variants beat persistence on the first five metrics in all ten seeds. Adding NPP edges improved KL in ten of ten paired runs. The 95% seed-bootstrap interval for the difference in KL was −0.00097 to −0.00051. Adding the loss term improved KL in nine runs out of ten, with slightly worse mean Jensen–Shannon divergence and mean absolute error than the edge-only model.

The full model reduced KL by 31.05% relative to persistence and 0.71% relative to the unconstrained GAT. Of the absolute reduction from persistence to the full model, the unconstrained GAT accounted for 98.4%. Persistence retained the lowest Aitchison distance, which measures errors in relative log shares. A better fit to the mass of the distribution can coexist with larger mistakes in the tails.

These ten runs measure optimization variability on one split. Generalization across market regimes requires new time splits and a graph and scaler fitted separately within each training window.

## Does BTC's position in the distribution describe volatility regimes?

We evaluated the BTC volume share and related features in a three-regime classification task. The chronological holdout contained 7,808 observations.

| Feature set | Balanced accuracy | Macro F1 |
| --- | ---: | ---: |
| Majority class | 0.333 | 0.184 |
| LightGBM with topology | 0.444 | 0.429 |
| LightGBM with volatility | 0.505 | 0.502 |
| LightGBM with volatility and topology | **0.512** | **0.506** |

Adding topology to volatility improved both metrics on the [holdout](../resultados/topologia_informacional_BTC/09_clasificacion_holdout.csv). Across [six evaluation splits](../resultados/topologia_informacional_BTC/14_resumen_utilidad_topologia.csv), the three-regime version gained 0.0061 in mean balanced accuracy and 0.0034 in mean macro F1. It won on macro F1 in four splits. The five-quintile version lost ground on both averages. The usefulness of topology depends on the regime definition.

## Reproduction

Run from the repository root with a separate Python environment. Supply the price, volume, activity and share Parquet files specified by each model configuration. Check the configured paths and `GAT_RESULTS_DIR` before training. Existing result files may be replaced, so use a separate output directory for replication.

```bash
python -m pip install -r requirements.txt
python modelo_gat_npp.py
python analisis_topologia_informacional_btc.py --output-dir results_local/btc_topology
```

The [GAT implementation](../modelo_gat_npp.py) uses PyTorch. The [topology analysis](../analisis_topologia_informacional_btc.py) also has a [smaller dependency file](../requirements_topologia_informacional.txt). The [comparison notebook](../GAT_crypto_contraste_experimental.ipynb) contains both the initial three-seed study and the ten-seed ablation. The first comparison shared energy-derived edges between models, motivating a separate unconstrained baseline.

## Research history

The original filenames and historical notes below retain their Spanish names. The links preserve the original analyses and results.

| Stage | Research decision | Original material |
| --- | --- | --- |
| August 2026 | Forecast BTC's future share with mutual information, ARX, XGBoost and forward evaluation, then model the joint distribution | [Single-asset notebook](../Primer_acercamiento_modelo_un_solo_agente.ipynb) |
| September 2026 | Build the joint graph model and compare the energy-based head | [Model note](../NOTA_CIENTIFICA_CABEZA_ENERGETICA_VS_GAT_NPP.md) |
| September 2026 | Separate edge construction and loss regularization | [Three seeds](../NOTA_CIENTIFICA_CONTRASTE_TRES_SEMILLAS.md) · [Ten seeds](../NOTA_CIENTIFICA_ABLACION_10_SEMILLAS.md) |
| September–October 2026 | Evaluate BTC topology as a regime descriptor | [Topology note](../NOTA_CIENTIFICA_TOPOLOGIA_INFORMACIONAL_BTC.md) |
| October 2026 | Assess strength, identification, compositional coherence and stability | [Closing analysis](../FIN_DE_CICLO_DATOS_GAT.md) |

The original development branches include `exp/modelo-gat`, `exp/contraste-tres-semillas`, `exp/ablacion-10-semillas`, `exp/topologia-informacional-btc`, `exp/topologia-informacional-btc-a-k` and `exp/gat-fin-de-ciclo-conclusiones`. The `freq-5min` family covers the November 2024–January 2026 five-minute panel. The `freq-diaria` family covers the July 2023–July 2026 daily panel. The current daily falsification and substitution studies are under [experiments](../experiments/) on `main`.
