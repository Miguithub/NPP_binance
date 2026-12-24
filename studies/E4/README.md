# E4 · Where turnover changes occur

[Research guide](../README.md) · [Study report](E4_Research_Report.pdf) · [Executed notebook](E4_Run_All.ipynb) · [Methods](METHODS.md) · [Sources and input hashes](SOURCES.md)

Inside-category changes accounted for 64.35% of the two-window divergence on Binance and 77.27% in US sector funds. Adding branch locations and resistance gaps to the forecast increased replay error by 16.15% and 5.71%, respectively. The decomposition locates change. It does not track individual payments.

The broader Binance coverage exercise uses 909,138 pair-days. The core cohort and this extended panel answer different questions. The notebook also runs a constant-resistance sensitivity check.

Read the [cross-study comparison](../mid.md) for the sample definitions and neighboring experiments.

## Reproduction

The report and recorded notebook outputs can be inspected directly. Running the notebook requires the matching input snapshots. Those files remain private. The source guide lists the inputs and their provenance. The notebook verifies each input hash before analysis.

1. Use a clean Python 3.12 environment. In this directory run **python -m pip install -r requirements.txt**.
2. Place the matching **E4_replication.zip** beside the notebook or set **NPP_HOME** to the extracted folder containing **data/**.
3. Start JupyterLab with **python -m jupyterlab**, open **E4_Run_All.ipynb**, restart the kernel and run all cells. Use an empty output directory. By default the results go to **E4_results/**.

The private archive includes the reference outputs and a checker. Instructions inside the original report for verifying local output refer to that archive. The published notebooks preserve the analysis code, including the routines that regenerate the detailed tables.
