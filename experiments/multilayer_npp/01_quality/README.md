# 01 | Coverage and stability

[01_quality.ipynb](01_quality.ipynb) · [Setup and data schema](../README.md) · [Analysis plan](../protocol.md)

## Question

Can the three cross-market ratios be studied in levels?

## Method

Reconcile exchange sessions and UTC days. Compare ADF and KPSS with intercept and trend, Zivot–Andrews breaks, tails, serial dependence and Engle–Granger with Holm.

[Read the full study report](../REPORT.md) · [Inspect all tables](../results/)

## Reproduction

Use Python 3.12 and the shared requirements. Place the private `inputs.zip` beside the notebook or in its parent, or set `NPP_HOME` to the directory containing it. In Colab select the snapshot when prompted. Execute every cell in order. The notebook reads the External daily markets panel independently of every other notebook. Existing output tables with the same prefix in the working directory are replaced.

## Decision

Treat unstable levels and failed integration screens as warnings. No cointegration statistic identifies demand substitution.

## Reference tables

- [01_alignment.csv](../results/01_alignment.csv)
- [01_breaks.csv](../results/01_breaks.csv)
- [01_coverage.csv](../results/01_coverage.csv)
- [01_engle_granger.csv](../results/01_engle_granger.csv)
- [01_mean_splits.csv](../results/01_mean_splits.csv)
- [01_shape.csv](../results/01_shape.csv)
- [01_stationarity.csv](../results/01_stationarity.csv)
