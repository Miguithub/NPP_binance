# E2 · Does the nested ranking improve on market share?

**The three-level model reduced seven-day forecast MSE by 0.926%. The decision rule required 1%.** The 95% block interval ranged from −0.117% to +2.094%. These results leave a useful effect uncertain. They also show why the accounting identity, the present ranking and the forecast require separate tests.

| Study | Evidence | Materials |
| --- | --- | --- |
| 01 · Daily validation | Among 20 candidates the best M2 used trade count, bilateral balance and archive age at three levels. | [Report](01_screen/) · [Notebook](01_screen/01_screen.ipynb) · [20 fits](01_screen/results/validation.csv) |
| 02 · Held-out dates | The selected model beat the random tree by 0.821%. The rank-gap signal trailed simple reversion, 0.034 vs 0.300. | [Report](02_holdout/) · [Notebook](02_holdout/02_holdout.ipynb) · [Decision](02_holdout/results/locked_result.csv) |
| 03 · BTC slope models | The two-slope neural network had 4.29% higher MSE than M0. The cointegration screen led to a VAR in differences. | [Report](03_beta/) · [Notebook](03_beta/03_beta.ipynb) · [Benchmarks](03_beta/results/metrics.csv) |
| 04 · Gold and certificates | With a fixed June cohort the leading eligible asset differed between the share and index rankings on 37 of 145 scored dates. | [Report](04_securities/) · [Notebook](04_securities/04_securities.ipynb) · [Paths](04_securities/results/extension_paths.csv) |

## Published data

The [formation ranking](taxonomy.csv) orders 371 assets by measured activity from 1 June through 31 July 2023. The first 100 represented 90.91% of formation activity. The [classification guide](TAXONOMY.md) explains how the other assets enter the denominator.

The 24 result tables cover [selection and BTC paths](01_screen/results/) (5), [test losses and coverage](02_holdout/results/) (7), [BTC estimates and predictions](03_beta/results/) (5) and [gold and security certificates](04_securities/results/) (7). The formation ranking is separate. The original market databases, price histories and replication archives remain private.

## The selected model

Follow each asset up to its category, then its block, then the covered Binance panel. The [tree](TAXONOMY.md) groups assets by economic use, with a residual for unclassified names. $p=3$ counts enclosing volumes and $q=3$ counts inputs to resistance. For child $i$ at edge $k$,

$$
r_{ik}=\frac{v_{ik}}{V_{\mathrm{parent},k}},\quad
s_{ik}=-\ln r_{ik},\quad
a_{ik}=(C_{ik}B_{ik}A_{ik})^{1/3},\quad
G_{ik}=\frac{a_{ik}}{\sum_{j\in E_k}a_{jk}},\quad
\eta_{ik}=\frac{G_{ik}}{s_{ik}}.
$$

C counts trades, B measures balance between buyer- and seller-initiated trading, and A measures observed age. All three use information from the preceding 28 days. Q measures available quote currencies and entered the candidate search. The winning specification uses C, B and A. $E_k$ contains eligible siblings. Market shares include the measured residual. The product of local shares recovers venue share. The predictor keeps each $\ln\eta_k$ separate. The descriptive summary is $\bar\eta=(\eta_1\eta_2\eta_3)^{1/3}$.

The [decision record](01_screen/LOCK.md) was committed before evaluating the held-out period. The sample is historical and the classification depends on research judgment. The denominator measures selected spot routes on one venue. Neither the hierarchy nor the prediction exercise identifies causal substitution.

## Run the four studies

The private **NPP_E2_replication.zip** includes the frozen inputs. Extract it fully. Open a terminal in the extracted directory, install dependencies and launch JupyterLab.

~~~bash
python -m pip install -r requirements.txt
python -m jupyter lab
~~~

Select a Python 3.12 kernel. Open any numbered notebook, restart the kernel and run all cells. Each notebook stands alone. Once dependencies are installed, the default replay needs no network, credentials, Drive mount or earlier E1 run. It verifies the input manifest and compares new results against the 24 reference tables across all studies. CSVs are written below the replay directory. Set NPP_E2_HOME to the extracted private folder or edit INPUT_OVERRIDE if the inputs were moved. Set NPP_E2_OUTPUT to relocate the replay folder. On Windows, extract near the drive root to keep paths short.

Study 01 rebuilds the quote catalog from the original archive keys and pair map. The numeric panel is a pickle-free cache derived from the E1 Parquets. An optional cell can verify that cache against a separate E1 extraction. The private node_scores.parquet contains 89,994 asset paths through June 2026. Study 02 reconstructs the test panel from cached daily candle responses. Its optional live refresh is disabled by default. The frozen input metadata retain only pair symbols, base, quote and status. A later API download can change.

The [source archive](https://github.com/binance/binance-public-data), [spot API](https://developers.binance.com/en/docs/catalog/core-trading-spot-trading/api/rest-api/market), [earlier daily research](../npp_e1/) and each study report document the measurements. Source snapshots stay in the private replication package. Public readers can run **python verify.py** with the standard library to audit the published summaries without downloading market inputs.
