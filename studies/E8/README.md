# E8 · Ten functional forms versus neural networks

[Research guide](../README.md) · [Study report](E8_Research_Report.pdf) · [Executed notebook](E8_Run_All.ipynb) · [Methods](METHODS.md) · [Sources and input hashes](SOURCES.md)

With share histories included, the validation-selected F10 model reduced Binance replay MSE by 6.91% versus the selected MLP and 10.40% versus the selected LSTM. Both survived the Holm adjustment. Root-share history alone achieved the lowest Binance error. The F10 model had 0.79% higher error than that benchmark. The selected ETF formula, F09, showed no statistically clear advantage over either network.

The [separate score-only notebook](E8_Formula_Only.ipynb) removed direct share controls. All ten fitted score histories trailed root-share history on both markets. The two proposed powers give reciprocal scores and opposite direct rankings. The supervised regressions can infer either sign.

Read the [cross-study comparison](../latest.md) for the sample definitions and neighboring experiments.

## Reproduction

The report and recorded notebook outputs can be inspected directly. Running the notebook requires the matching input snapshots. Those files remain private. The source guide lists the inputs and their provenance. The notebook verifies each input hash before analysis.

1. Use a clean Python 3.12 environment. In this directory run **python -m pip install -r requirements.txt**.
2. Place the matching **E8_replication.zip** beside the notebook or set **NPP_HOME** to the extracted folder containing **data/**.
3. Start JupyterLab with **python -m jupyterlab**, open **E8_Run_All.ipynb**, restart the kernel and run all cells. Use an empty output directory. By default the results go to **E8_results/**.

Run **E8_Formula_Only.ipynb** independently with a fresh kernel. Its default destination is **E8_formula_results/**. The network study fits 36 models across markets, inputs, architectures and random initializations. Floating-point differences can alter the selected training checkpoint.

The private archive includes the reference outputs and a checker. Instructions inside the original report for verifying local output refer to that archive. The published notebooks preserve the analysis code, including the routines that regenerate the detailed tables.
