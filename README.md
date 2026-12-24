# Nested Proportionality Principle (NPP)

**Where does trading activity move, and how much does a market hierarchy help us predict?** This research follows trading volume across assets, categories and larger groups. The main descriptive result is that most measured redistribution occurs among close peers. Predictive gains depend on the benchmark.

[Research guide](studies/) · [Original December study](docs/original-layer-study.md) · [Daily experiments](docs/early.md) · [Intraday notes](docs/history/) · [Data pipeline](experiments/market_data/)

## E3–E8 · From the hierarchy to the forecast

| Study | Main result | Report |
| --- | --- | --- |
| [E3 · Layer tests](studies/E3/) | The square-root restriction failed at all three Binance layers. The proposed grouping ranked 54th among 201 trees. | [PDF](studies/E3/E3_Research_Report.pdf) |
| [E4 · Location of change](studies/E4/) | Changes within categories accounted for 64.35% of measured redistribution on Binance and 77.27% on the ETF panel. | [PDF](studies/E4/E4_Research_Report.pdf) |
| [E5 · Negentropy](studies/E5/) | On Binance, 72.09% of the same-day divergence between turnover and normalized index weights arose inside categories. | [PDF](studies/E5/E5_Research_Report.pdf) |
| [E6 · Direction](studies/E6/) | None of six cross-layer directions passed in both windows. None of five weekly targets passed all comparisons. | [PDF](studies/E6/E6_Research_Report.pdf) |
| [E7 · Resistance](studies/E7/) | Across 28-day changes, the pooled contribution of resistance was 13.60% at the asset layer, 1.50% at the category layer and 4.39% at the block layer. | [PDF](studies/E7/E7_Research_Report.pdf) |
| [E8 · Ten functions and two neural architectures](studies/E8/) | On Binance the selected formula with share controls beat the selected MLP and LSTM by 6.91% and 10.40%. Root-share history alone still had the lowest error. | [PDF](studies/E8/E8_Research_Report.pdf) |

**Why the benchmark matters.** In the [score-only follow-up](studies/E8/E8_Formula_Only.ipynb), all ten fitted score histories trailed root-share history on both panels. In the main ETF comparison the selected formula's lead over the neural finalists was statistically uncertain. These are forecasts of changes in turnover share. The July–November 2026 window had appeared in earlier research.

Read the [E3–E6 comparison](studies/mid.md) and the [E7–E8 comparison](studies/latest.md) for definitions, horizons and uncertainty. The original market snapshots stay private. Public notebooks preserve their recorded results. Full numerical replay requires matching inputs.

## Earlier daily studies

[Three-layer measurement](docs/three-layers.md) · [First predictive tests](docs/translations/daily-hierarchy.md) · [Economic substitution](docs/translations/economic-substitution.md) · [One-page review through E2](docs/NPP_One_Page.pdf) · [Detailed review through E2](docs/NPP_Research_Report.pdf)

## E2 · Can nested scores beat a share forecast?

[Study guide](experiments/npp_e2/) · [20 candidates](experiments/npp_e2/01_screen/) · [Locked test](experiments/npp_e2/02_holdout/) · [BTC models](experiments/npp_e2/03_beta/) · [Gold and tokenized securities](experiments/npp_e2/04_securities/)

**The selected three-level model reduced held-out mean squared error by 0.926%, below the 1% decision threshold.** The 95% block interval ran from −0.117% to +2.094%. We selected trade count, bilateral balance and observed archive age before scoring 146 origins from July through November 2026. The model beat a randomized tree by 0.821%. The simple share-reversion signal had a stronger rank correlation with subsequent changes than the compact negentropy gap.

The separate descriptive study found a different index and volume leader on 37 of 145 eligible dates in a pool of PAXG and tokenized securities. The BTC neural network and time-series system failed to beat the share benchmark in validation. Run Python on [the verification script](experiments/npp_e2/verify.py) to audit all 24 public E2 output tables.

The [formation ranking](experiments/npp_e2/taxonomy.csv) covers 371 assets. The [E2 data guide](experiments/npp_e2/#published-data) links all 24 result tables. The underlying source data remain private.

## E1 · What changes when the ranking changes?

[Study guide](experiments/npp_e1/) · [October reconstruction](experiments/npp_e1/01_october/) · [BTC and adjacent markets](experiments/npp_e1/02_assembly/) · [Resistance and ranking](experiments/npp_e1/03_factors/) · [Industry comparisons](experiments/npp_e1/04_industries/)

The product of conditional shares is an accounting identity at each date. E1 separates its numerical verification from resistance stability and the ability of a ranking to track changes in competitive position. Here $p$ counts enclosing markets and $q$ counts resistance factors.

- **Measurement.** We recovered 41 Binance pairs for October 2024 and kept modeled values separate. Across 31 masked months, median BTC share error fell from 24.80 percentage points with only eight assets to 1.05 with the observed core and a modeled remainder.
- **Daily rankings.** Relative trade counts passed both one-level screens. A new trailing-turnover transformation tracked current ranks closely. A simpler geometric blend slightly outperformed it on the following week. The first two-level candidate missed its evaluation thresholds.
- **Market structure.** Across four industries the index tracked the direction of 88 of 110 changes in concentration on comparable rosters. The recorded market denominator and hidden activity remain central to interpretation.

Run `python experiments/npp_e1/verify.py` to check the 38 E1 reference tables. The two earlier daily studies below retain their original specifications.

## Main findings from the earlier studies

| Question | Evidence | Interpretation |
| --- | --- | --- |
| Do NPP features improve ten-minute forecasts? | [Ten paired seeds](resultados/ablacion_10_semillas/contraste_emparejado_resumen.csv) on 2,016 test observations | The full graph attention network (GAT) reduced mean KL loss by **31.05%** relative to persistence. The incremental reduction relative to the unconstrained GAT was **0.71%**. |
| Does signed negentropy improve daily forecasts? | [546 daily forecasts](experiments/multilayer_npp/results/03_paired.csv) from January 2025 through June 2026 | The model beat persistence by **20.82%**. Against the same model with the ratio's ingredients, the estimated gain was **−0.09%** (95% block interval −0.37% to +0.15%). |
| Does the hierarchy reveal competing markets? | [Two proposed hierarchies](experiments/multilayer_npp/REPORT.md) and [315 alternative trees](experiments/multilayer_npp/results/06_survival.csv) | **None** met the requirement that higher activity in either branch predict lower activity in its sibling. |
| Which markets might substitute for crypto? | [26 instruments](experiments/economic_substitution/results/01_replication.csv) across two periods and [35 funds](experiments/economic_substitution/results/05_tests.csv) across five timing assumptions | No stable aggregate displacement emerged. Individual investors may still switch between alternatives. |

The intraday and daily studies use different models, features and horizons. Each percentage compares losses within one experiment. Lower Kullback–Leibler (KL) divergence means a closer forecast of the distribution of trading volume.

## Which markets compete with crypto?

A trader can switch between crypto and equities to speculate. A saver can choose between crypto funds and gold to hold wealth. The first decision may change trading activity, while the second may change net subscriptions or holdings. We examine those outcomes separately.

![All eleven sector ETFs had positive partial volume correlations with crypto in both samples. The estimated relationship between real estate and crypto fund flows was negative with an interval crossing zero.](experiments/economic_substitution/sectors.svg)

**Trading activity.** Across 1,682 US sessions, all eleven S&P 500 sector ETFs had positive conditional volume correlations with the eight-asset crypto basket in both periods. A [second calculation](experiments/economic_substitution/06_breadth/) matched 364–448 active Binance labels between consecutive sessions. Again, no instrument showed a negative association in both periods.

**Fund flows.** The right panel estimates the change in sector flows associated with an additional USD 100 million in net BTC and ETH fund flows. The sample covers 59 sessions in early 2026 before exclusions. Real estate (XLRE) was the only sector with a negative sign at all five offsets. At the reference offset, the estimate was **−USD 2.75 million**, with a pointwise 95% interval from −7.02 to +1.52 million. None of the 175 comparisons passed the one-sided Holm screen at 5%.

[Sector estimates](experiments/economic_substitution/results/01_replication.csv) · [Flow estimates](experiments/economic_substitution/results/05_tests.csv) · [Timing checks](experiments/economic_substitution/results/05_sector_signs.csv) · [Figure code](experiments/economic_substitution/plot_sectors.py)

## What the principle predicts

For a leaf with turnover $V_0$ and successive parent totals $V_1,\ldots,V_K$, define the conditional share $q_k=V_{k-1}/V_k$. If each parent sums disjoint children in comparable units, the leaf's root share and its surprisal satisfy

$$
\frac{V_0}{V_K}=\prod_{k=1}^K q_k,
\qquad
-\ln\frac{V_0}{V_K}=\sum_{k=1}^K -\ln q_k.
$$

This is an accounting identity. The choice of parent changes the economic interpretation. On the same 1,682 dates, expanding the crypto basket from two assets to eight changed the median BTC share of the outer basket from [41.76% to 31.50%](experiments/market_data/sensitivity.csv). The change in denominator alone explains that difference.

The daily study makes two claims testable.

- **Prediction.** With taker buy and sell turnover $B,S$, the signed index is $\eta=((B-S)/(B+S))/(-\ln q)$ for $0<q<1$ and $B+S>0$. Its incremental value depends on whether adding the ratio improves forecasts beyond its ingredients. The [forecast experiment](experiments/multilayer_npp/03_forecast/) requires at least 1% lower mean KL and stable gains across half-years.
- **Competition.** For comparable investors, demand for one alternative should rise when an external change makes the other more costly. The [daily tests](experiments/economic_substitution/REPORT.md) examine absolute turnover, net flows, holdings, fees and access. Aggregate data cannot trace both sides of an individual portfolio decision.

**Research decision.** Keep the proposed cross-market layer provisional. The strongest next test would compare eligible and unaffected investors around a fee or access change, observing purchases on both sides alongside deposits and withdrawals.

## Explore the repository

| Directory | Contents | Start here |
| --- | --- | --- |
| [Market data](experiments/market_data/) | 11 notebooks for 38 Yahoo Finance and FRED series, PyArrow, SQLite and calendar checks | [Build all panels](experiments/market_data/00_all.ipynb) · [Coverage](experiments/market_data/coverage.csv) |
| [Multilayer NPP](experiments/multilayer_npp/) | Six executed notebooks covering diagnostics, displacement, next-day forecasts, veto tests, ETF approval and alternative trees | [Protocol](experiments/multilayer_npp/protocol.md) · [Methods](experiments/multilayer_npp/Methods.md) · [Tables](experiments/multilayer_npp/results/) |
| [Economic substitution](experiments/economic_substitution/) | Seven executed notebooks covering sectors, exchange closures, gold, trading fees, fund flows, Binance breadth and platform access | [Sources](experiments/economic_substitution/SOURCES.md) · [Preparation](experiments/economic_substitution/preparation/) · [Tables](experiments/economic_substitution/results/) |
| [Intraday research](docs/intraday.md) | Graph models, ten-seed ablations, BTC regime classification and the original research history | [GAT notebook](Modelo_GAT_NPP.ipynb) · [Ablations](GAT_crypto_contraste_experimental.ipynb) · [BTC topology](Importancia_topologia_informacional_BTC.ipynb) |

## Check the published results

From the repository root, run the following with Python 3.12. The check uses the standard library and the committed tables. It recomputes headline comparisons without downloading data or training models.

```bash
python experiments/verify.py
```

For a full rerun, use a separate environment for each study. For example, to work with the substitution experiments, run

```bash
cd experiments/economic_substitution
python -m pip install -r requirements.txt
python -m jupyter lab
```

The notebooks show their original estimates. Exact replay requires the matching source vintages and venue data. The two earlier daily studies contain **61 complete research tables and one event table limited to dates, offsets and log ratios** across the two studies. The [data pipeline](experiments/market_data/) also includes coverage and basket sensitivity. Raw provider records, account data and private archive links are excluded. The [intraday guide](docs/intraday.md) links the English research notes and original code.
