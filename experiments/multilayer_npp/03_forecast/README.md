# 03 | Incremental value of signed negentropy

[03_forecast.ipynb](03_forecast.ipynb) · [Setup and data schema](../README.md) · [Analysis plan](../protocol.md)

## Question

Does adding the signed imbalance-to-surprisal ratio improve next-day share forecasts?

## Method

Fit monthly expanding ridge models on conditional log odds. Select penalties on April–September 2024. Score January 2025 through June 2026. Check paired KL, all 15 four-leaf trees, horizons, tail dates and rolling interval coverage.

[Read the full study report](../REPORT.md) · [Inspect all tables](../results/)

## Reproduction

Use Python 3.12 and the shared requirements. Place the private `inputs.zip` beside the notebook or in its parent, or set `NPP_HOME` to the directory containing it. In Colab select the snapshot when prompted. Execute every cell in order. The notebook reads the Binance daily USDT panel independently of every other notebook. Existing output tables with the same prefix in the working directory are replaced.

## Decision

Require four one-sided Holm comparisons at 5%, at least 1% lower mean KL against matched components and savings in every half-year. This test concerns a chosen prediction rule.

## Reference tables

- [03_folds.csv](../results/03_folds.csv)
- [03_intervals.csv](../results/03_intervals.csv)
- [03_levels.csv](../results/03_levels.csv)
- [03_losses.csv](../results/03_losses.csv)
- [03_paired.csv](../results/03_paired.csv)
- [03_performance.csv](../results/03_performance.csv)
- [03_residuals.csv](../results/03_residuals.csv)
- [03_topologies.csv](../results/03_topologies.csv)
- [03_tuning.csv](../results/03_tuning.csv)
