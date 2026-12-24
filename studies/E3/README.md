# E3 · Testing the NPP layer by layer

[Research guide](../README.md) · [Study report](E3_Research_Report.pdf) · [Executed notebook](E3_Run_All.ipynb) · [Methods](METHODS.md) · [Sources and input hashes](SOURCES.md)

The proposed square-root scaling restriction failed at all three Binance layers. In a forecast contest against 200 random classifications, the economic grouping ranked 54th of 201. This is a test of the proposed tree and forecasts. The identity linking conditional shares holds by construction.

The [original December study](../../docs/original-layer-study.md) used a larger tape and a different search. The independent reconstruction used 240,020 daily pair observations for the fixed 100-name cohort. The two studies have different sample definitions. Read the original proposal together with the audit.

Read the [cross-study comparison](../mid.md) for the sample definitions and neighboring experiments.

## Reproduction

The report and recorded notebook outputs can be inspected directly. Running the notebook requires the matching input snapshots. Those files remain private. The source guide lists the inputs and their provenance. The notebook verifies each input hash before analysis.

1. Use a clean Python 3.12 environment. In this directory run **python -m pip install -r requirements.txt**.
2. Place the matching **E3_replication.zip** beside the notebook or set **NPP_HOME** to the extracted folder containing **data/**.
3. Start JupyterLab with **python -m jupyterlab**, open **E3_Run_All.ipynb**, restart the kernel and run all cells. Use an empty output directory. By default the results go to **E3_results/**.

The private archive includes the reference outputs and a checker. Instructions inside the original report for verifying local output refer to that archive. The published notebooks preserve the analysis code, including the routines that regenerate the detailed tables.
