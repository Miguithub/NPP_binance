# E7 · Resistance across layers and horizons

[Research guide](../README.md) · [Study report](E7_Research_Report.pdf) · [Executed notebook](E7_Run_All.ipynb) · [Methods](METHODS.md) · [Sources and input hashes](SOURCES.md)

In the pooled 28-day comparisons on Binance, resistance accounted for 13.60% of index movement among assets, 1.50% among categories and 4.39% among blocks. The earlier E5 replay covers a shorter period. Its asset-level estimate was 10.94%.

The contribution of a factor depends on the horizon, the group and its exponent. Signed contributions can cancel. This attribution describes an index with a specified formula and observed constituents.

Read the [cross-study comparison](../latest.md) for the sample definitions and neighboring experiments.

## Reproduction

The report and recorded notebook outputs can be inspected directly. Running the notebook requires the matching input snapshots. Those files remain private. The source guide lists the inputs and their provenance. The notebook verifies each input hash before analysis.

1. Use a clean Python 3.12 environment. In this directory run **python -m pip install -r requirements.txt**.
2. Place the matching **E7_replication.zip** beside the notebook or set **NPP_HOME** to the extracted folder containing **data/**.
3. Start JupyterLab with **python -m jupyterlab**, open **E7_Run_All.ipynb**, restart the kernel and run all cells. Use an empty output directory. By default the results go to **E7_results/**.

The private archive includes the reference outputs and a checker. Instructions inside the original report for verifying local output refer to that archive. The published notebooks preserve the analysis code, including the routines that regenerate the detailed tables.
