# E6 · Can one layer predict another?

[Research guide](../README.md) · [Study report](E6_Research_Report.pdf) · [Executed notebook](E6_Run_All.ipynb) · [Methods](METHODS.md) · [Sources and input hashes](SOURCES.md)

None of the six cross-layer directions passed in both evaluation windows. None of the five weekly targets passed all required comparisons. For the Binance asset layer the verdict changed with the benchmark. A forecast using index movements across layers improved on one multivariate control and lost to the layer's own share history.

The test measures predictive information in measured redistribution. A lead in time cannot by itself identify a causal transfer of capital.

Read the [cross-study comparison](../mid.md) for the sample definitions and neighboring experiments.

## Reproduction

The report and recorded notebook outputs can be inspected directly. Running the notebook requires the matching input snapshots. Those files remain private. The source guide lists the inputs and their provenance. The notebook verifies each input hash before analysis.

1. Use a clean Python 3.12 environment. In this directory run **python -m pip install -r requirements.txt**.
2. Place the matching **E6_replication.zip** beside the notebook or set **NPP_HOME** to the extracted folder containing **data/**.
3. Start JupyterLab with **python -m jupyterlab**, open **E6_Run_All.ipynb**, restart the kernel and run all cells. Use an empty output directory. By default the results go to **E6_results/**.

The private archive includes the reference outputs and a checker. Instructions inside the original report for verifying local output refer to that archive. The published notebooks preserve the analysis code, including the routines that regenerate the detailed tables.
