# E5 · What the negentropy index changes

[Research guide](../README.md) · [Study report](E5_Research_Report.pdf) · [Executed notebook](E5_Run_All.ipynb) · [Methods](METHODS.md) · [Sources and input hashes](SOURCES.md)

Within categories we find 72.09% of the divergence between turnover shares and normalized negentropy weights on Binance and 89.19% on the ETF panel. Those figures compare two distributions on the same date. E4 compared consecutive windows.

In the Binance replay, resistance accounted for 0.99% of asset-level index movement at one day and 10.94% at 28 days. The index displaced the turnover leader on 56 of 1,022 category-days. None of the five ranking tests passed.

Read the [cross-study comparison](../mid.md) for the sample definitions and neighboring experiments.

## Reproduction

The report and recorded notebook outputs can be inspected directly. Running the notebook requires the matching input snapshots. Those files remain private. The source guide lists the inputs and their provenance. The notebook verifies each input hash before analysis.

1. Use a clean Python 3.12 environment. In this directory run **python -m pip install -r requirements.txt**.
2. Place the matching **E5_replication.zip** beside the notebook or set **NPP_HOME** to the extracted folder containing **data/**.
3. Start JupyterLab with **python -m jupyterlab**, open **E5_Run_All.ipynb**, restart the kernel and run all cells. Use an empty output directory. By default the results go to **E5_results/**.

The private archive includes the reference outputs and a checker. Instructions inside the original report for verifying local output refer to that archive. The published notebooks preserve the analysis code, including the routines that regenerate the detailed tables.
