# NPP + Graph Attention Networks: crypto volume redistribution

> EN: Graph Attention Network that jointly forecasts the 10-minute redistribution of transaction volume across crypto assets, with an economic prior (Nested Proportionality Principle). Ten paired seeds: −31% KL vs persistence; the NPP prior adds a small but 10/10-consistent gain.

The model forecasts each asset's share of total crypto market volume over the next 10 minutes. Each asset is a node in a graph attention network (GAT), with the economic Nested Proportionality Principle (NPP) incorporated as a constraint. Ablation tests isolate its contributions through the graph edges and a regularization term in the loss.

**Question:** Does an energy-based representation of NPP improve volume distribution forecasts over a GAT without that information?

## Key result: 10-seed paired ablation (chronological test set of 2,016 observations)

| Model | CE | KL | JS | MAE | RMSE |
|---|---:|---:|---:|---:|---:|
| Persistence | 3.0562 | 0.2639 | 0.0511 | 0.000969 | 0.00866 |
| Unconstrained GAT (CLR graph) | 2.9756 | 0.1833 | 0.0391 | 0.000844 | 0.00727 |
| GAT with NPP edges only | 2.9748 | 0.1825 | **0.0389** | **0.000842** | 0.00728 |
| **GAT + NPP** (edges + loss) | **2.9743** | **0.1820** | 0.0390 | 0.000843 | **0.00727** |

```mermaid
xychart-beta
    title "KL medio en test (menor es mejor)"
    x-axis ["Persistencia", "GAT libre", "NPP aristas", "GAT + NPP"]
    y-axis "KL" 0.17 --> 0.27
    bar [0.2639, 0.1833, 0.1825, 0.1820]
```

- **GAT + NPP vs. persistence:** KL −31.1%, JS −23.8%, MAE −13.0%, and RMSE −16.0%. All three GAT variants outperform persistence on CE, KL, JS, node-level MAE, and node-level RMSE across all 10 seeds.
- **Edge contribution:** Compared with the unconstrained GAT, NPP edges improve CE, KL, JS, and MAE in **10/10 seeds**. The 95% bootstrap CI for ΔKL is [−0.00097, −0.00051].
- **Additional regularization:** CE and KL improve in 9/10 seeds, with slightly worse JS and MAE.
- **Effect size:** The GAT accounts for 98.4% of the KL improvement, and NPP contributes the remaining 1.6%. The inductive bias is **small, consistent, and measurable**.
- **Geometry:** Persistence has the lower Aitchison distance (2.78 vs. 4.66). The GAT variants allocate mass more accurately but reproduce tail log-ratios less accurately.

### BTC information topology (chronological holdout, 7,808 observations)

The BTC share in the simplex (`BTC_y`) was evaluated as a volatility regime descriptor using nested models with the same architecture:

| Three-regime classification | BA | Macro F1 |
|---|---:|---:|
| Dummy (majority class) | 0.333 | 0.184 |
| LightGBM with topology only | 0.444 | 0.429 |
| LightGBM with volatility only | 0.505 | 0.502 |
| **LightGBM with volatility + topology** | **0.512** | **0.506** |

On this holdout, adding topology to observable volatility improved both classification metrics. The experiments support its use as a volatility regime descriptor.

**Stack:** Python · PyTorch (GAT) · LightGBM · XGBoost · scikit-learn · statsmodels · pandas · PyArrow

## Data

- Cryptoasset panel with all transactions converted to current U.S. dollars (stablecoin pairs), using 10-minute bars.
- 20 features per node, computed causally from OHLCV and volume share: Shannon surprisal, liquidity and stability proxies, moving averages, MACD, RSI, skewness, kurtosis, and the operational index `n = EMA_precio / sorpresa`.
- Chronological splits, purging, scaling fitted on training data only, and `shuffle=False`.

## Workflow

| Date (revision) | Stage | Decision |
|---|---|---|
| Aug 2026 | Initial single-agent approach (future BTC share) using mutual information, ARX, XGBoost, and walk-forward evaluation | The full simplex requires a joint model |
| Sep 2026 | Data engineering and EDA for the 5-minute (`freq-5min`) and daily (`freq-diaria`) panels | Common causal features across all three frequencies |
| Sep 2026 | **GAT + NPP model** (`Modelo_GAT_NPP.ipynb`, `modelo_gat_npp.py`) | Each asset is a node, with a causal CLR graph and softmax output over the simplex |
| Sep 2026 | Three-seed comparison | The "unconstrained GAT" shared energy-based edges, so a clean control was needed |
| Sep 2026 | **10-seed ablation** with three separately identifiable GAT variants | Main result (table above) |
| Sep–Oct 2026 | BTC information topology (`analisis_topologia_informacional_btc.py`) | `BTC_y` contributes as a regime gate |
| Oct 2026 | End-of-cycle analysis: NPP strength, identification, compositional coherence, and stability within the test set | [`FIN_DE_CICLO_DATOS_GAT.md`](FIN_DE_CICLO_DATOS_GAT.md) |

Research notes: [energy-based head vs. GAT](NOTA_CIENTIFICA_CABEZA_ENERGETICA_VS_GAT_NPP.md) · [3 seeds](NOTA_CIENTIFICA_CONTRASTE_TRES_SEMILLAS.md) · [10 seeds](NOTA_CIENTIFICA_ABLACION_10_SEMILLAS.md) · [BTC topology](NOTA_CIENTIFICA_TOPOLOGIA_INFORMACIONAL_BTC.md).

## Repository structure

| File | Purpose |
|---|---|
| `Modelo_GAT_NPP.ipynb` · `modelo_gat_npp.py` | Joint model: executed notebook and reproducible source code |
| `GAT_crypto_contraste_experimental.ipynb` | Three-seed comparison and 10-seed ablation |
| `Importancia_topologia_informacional_BTC.ipynb` · `analisis_topologia_informacional_btc.py` | BTC information topology |
| `Primer_acercamiento_modelo_un_solo_agente.ipynb` | Single-agent model |
| `resultados/` | Per-seed CSVs, paired comparisons, and holdout / walk-forward metrics |

## Reproduction

1. `pip install -r requirements.txt` (with PyTorch for the GAT).
2. Provide the price, volume, activity, and simplex Parquet files specified by each `Config`. In Colab, check the configured input paths and `GAT_RESULTS_DIR` against your Drive layout before running.
3. For the GAT, run `Modelo_GAT_NPP.ipynb` or `python modelo_gat_npp.py`.
4. For the topology analysis: `python analisis_topologia_informacional_btc.py --output-dir resultados/topologia_informacional_btc`.

## Branches

| Branch | Contents |
|---|---|
| `main` | 10-minute GAT + NPP model, ablations, notes, and results |
| `exp/modelo-gat` | First joint GAT + NPP model |
| `exp/contraste-tres-semillas` | Initial stability comparison |
| `exp/ablacion-10-semillas` | Ablation with separately identifiable controls |
| `exp/topologia-informacional-btc` · `exp/topologia-informacional-btc-a-k` | Information topology pipeline |
| `exp/gat-fin-de-ciclo-conclusiones` | End-of-cycle data analysis |
| `freq-5min` (+ `-eda`, `-experimentos`, `-id-bucle`, `-analisis-btc`) | 5-minute panel (Nov 2024 → Jan 2026): merge, data engineering, EDA, and BTC/BS experiments |
| `freq-diaria` (+ `-id`) | Daily panel (Jul 2023 → Jul 2026): initial exploration of NPP and negentropy |

## Limitations

- The seeds measure optimization stability on a single chronological split. Robustness across periods requires walk-forward evaluation with the graph and scaling refitted in each window.
- The 20 features operationalize NPP without market microstructure or conditional volatility. The estimated effect applies to this feature set and test period.
- The experiments do not establish economic causality or profitability.
