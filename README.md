# NPP + Graph Attention Networks: redistribución del volumen cripto

> EN: Graph Attention Network that jointly forecasts the 10-minute redistribution of transaction volume across crypto assets, with an economic prior (Nested Proportionality Principle). Ten paired seeds: −31% KL vs persistence; the NPP prior adds a small but 10/10-consistent gain.

Pronostica qué porcentaje del volumen total del mercado cripto captará cada activo en los próximos 10 minutos. Cada activo es un nodo de una red de grafos con atención (GAT), y un principio económico de proporcionalidad anidada (NPP) se incorpora como restricción. Su aporte se mide con ablaciones: por las aristas del grafo y por una regularización en la pérdida.

**Pregunta:** ¿una representación energética del NPP mejora el pronóstico de la distribución del volumen frente a un GAT sin esa información?

## Resultado clave: ablación de 10 semillas emparejadas (test cronológico de 2.016 observaciones)

| Modelo | CE | KL | JS | MAE | RMSE |
|---|---:|---:|---:|---:|---:|
| Persistencia | 3,0562 | 0,2639 | 0,0511 | 0,000969 | 0,00866 |
| GAT 100 % libre (grafo CLR) | 2,9756 | 0,1833 | 0,0391 | 0,000844 | 0,00727 |
| GAT NPP solo aristas | 2,9748 | 0,1825 | **0,0389** | **0,000842** | 0,00728 |
| **GAT + NPP** (aristas + pérdida) | **2,9743** | **0,1820** | 0,0390 | 0,000843 | **0,00727** |

```mermaid
xychart-beta
    title "KL medio en test (menor es mejor)"
    x-axis ["Persistencia", "GAT libre", "NPP aristas", "GAT + NPP"]
    y-axis "KL" 0.17 --> 0.27
    bar [0.2639, 0.1833, 0.1825, 0.1820]
```

- **GAT + NPP frente a persistencia:** KL −31,1 %, JS −23,8 %, MAE −13,0 %, RMSE −16,0 %. Los tres GAT superan a persistencia en las 10 semillas.
- **Canal de aristas:** frente al GAT libre, mejora CE, KL, JS y MAE en **10/10 semillas**. El IC bootstrap 95 % de ΔKL es [−0,00097; −0,00051].
- **Regularización adicional:** mejora CE y KL en 9/10 semillas, a cambio de JS y MAE ligeramente peores.
- **Tamaño del efecto:** el GAT explica el 98,4 % de la ganancia en KL y el NPP aporta el 1,6 % restante. Es un sesgo inductivo **pequeño pero estable y medible**.
- **Geometría:** en distancia de Aitchison gana persistencia (2,78 contra 4,66). Los GAT reparten mejor la masa pero reproducen peor los log-ratios de la cola.

### Topología informacional de BTC (holdout cronológico, 7.808 observaciones)

La cuota de BTC en el simplex (`BTC_y`) se evaluó como descriptor de régimen de volatilidad con modelos anidados de la misma arquitectura:

| Clasificación de 3 regímenes | BA | Macro F1 |
|---|---:|---:|
| Dummy (clase mayoritaria) | 0,333 | 0,184 |
| LightGBM solo topología | 0,444 | 0,429 |
| LightGBM solo volatilidad | 0,505 | 0,502 |
| **LightGBM volatilidad + topología** | **0,512** | **0,506** |

La topología agrega información incremental a la volatilidad observable. Es más útil como descriptor de régimen que como predictor directo del precio.

**Stack:** Python · PyTorch (GAT) · LightGBM · XGBoost · scikit-learn · statsmodels · pandas · PyArrow

## Datos

- Panel de criptoactivos con todas las transacciones convertidas a dólares corrientes (pares en stablecoins), en barras de 10 minutos.
- 20 variables por nodo calculadas de forma causal a partir de OHLCV y de la cuota: sorpresa de Shannon, proxies de liquidez y estabilidad, medias móviles, MACD, RSI, asimetría, curtosis y el índice operativo `n = EMA_precio / sorpresa`.
- Cortes cronológicos, purga, escalado ajustado solo en train y `shuffle=False`.

## Proceso

| Fecha (edición) | Etapa | Decisión |
|---|---|---|
| ago-2026 | Primer acercamiento: un solo agente (cuota futura de BTC) con información mutua, ARX, XGBoost y walk-forward | El simplex completo necesita un modelo conjunto |
| sep-2026 | Ingeniería de datos y EDA del panel a 5 min (`freq-5min`) y diario (`freq-diaria`) | Variables causales comunes a las tres frecuencias |
| sep-2026 | **Modelo GAT + NPP** (`Modelo_GAT_NPP.ipynb`, `modelo_gat_npp.py`) | Cada activo es un nodo; grafo CLR causal; salida softmax sobre el simplex |
| sep-2026 | Contraste de 3 semillas | El "GAT libre" compartía aristas energéticas, así que hacía falta un control puro |
| sep-2026 | **Ablación de 10 semillas** con tres GAT identificables | Resultado principal (tabla de arriba) |
| sep–oct 2026 | Topología informacional de BTC (`analisis_topologia_informacional_btc.py`) | `BTC_y` aporta como gate de régimen |
| oct-2026 | Cierre de ciclo: intensidad NPP, identificación, coherencia composicional y estabilidad dentro del test | [`FIN_DE_CICLO_DATOS_GAT.md`](FIN_DE_CICLO_DATOS_GAT.md) |

Notas científicas: [cabeza energética vs GAT](NOTA_CIENTIFICA_CABEZA_ENERGETICA_VS_GAT_NPP.md) · [3 semillas](NOTA_CIENTIFICA_CONTRASTE_TRES_SEMILLAS.md) · [10 semillas](NOTA_CIENTIFICA_ABLACION_10_SEMILLAS.md) · [topología BTC](NOTA_CIENTIFICA_TOPOLOGIA_INFORMACIONAL_BTC.md).

## Estructura

| Archivo | Función |
|---|---|
| `Modelo_GAT_NPP.ipynb` · `modelo_gat_npp.py` | Modelo conjunto: notebook ejecutado y fuente reproducible |
| `GAT_crypto_contraste_experimental.ipynb` | Contraste de 3 semillas y ablación de 10 semillas |
| `Importancia_topologia_informacional_BTC.ipynb` · `analisis_topologia_informacional_btc.py` | Topología informacional de BTC |
| `Primer_acercamiento_modelo_un_solo_agente.ipynb` | Modelo de un solo agente |
| `resultados/` | CSV por semilla, contrastes emparejados y métricas holdout / walk-forward |

## Reproducir

1. `pip install -r requirements.txt` (con PyTorch para el GAT).
2. Proveer los Parquet de precio, volumen, actividad y simplex que define cada `Config`.
3. Para el GAT, ejecutar `Modelo_GAT_NPP.ipynb` o `python modelo_gat_npp.py`.
4. Para la topología: `python analisis_topologia_informacional_btc.py --output-dir resultados/topologia_informacional_btc`.

## Ramas

| Rama | Contenido |
|---|---|
| `main` | Modelo GAT + NPP a 10 min, ablaciones, notas y resultados |
| `exp/modelo-gat` | Primer modelo conjunto GAT + NPP |
| `exp/contraste-tres-semillas` | Contraste inicial de estabilidad |
| `exp/ablacion-10-semillas` | Ablación con controles identificables |
| `exp/topologia-informacional-btc` · `exp/topologia-informacional-btc-a-k` | Pipeline de topología informacional |
| `exp/gat-fin-de-ciclo-conclusiones` | Cierre del ciclo de datos |
| `freq-5min` (+ `-eda`, `-experimentos`, `-id-bucle`, `-analisis-btc`) | Panel a 5 minutos (nov-2024 → ene-2026): merge, ingeniería, EDA y experimentos BTC/BS |
| `freq-diaria` (+ `-id`) | Panel diario (jul-2023 → jul-2026): primera aproximación al NPP y la neguentropía |

## Límites

- Las semillas miden estabilidad de optimización sobre un único corte temporal, no robustez entre períodos. El siguiente paso es un walk-forward con grafo y escalado reajustados en cada ventana.
- Las 20 variables son una operacionalización mínima del NPP, sin microestructura ni volatilidad condicional. El efecto observado es una cota conservadora.
- No se infiere causalidad económica ni rentabilidad.
