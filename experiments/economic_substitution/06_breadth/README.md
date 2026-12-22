# 06 | Broad Binance universe

[06_breadth.ipynb](06_breadth.ipynb) · [Study overview](../README.md) · [Data notes](../SOURCES.md)

## Research question

Does the activity result persist among the full set of available daily labels?

## What to check

Use the same cohort on adjacent sessions, exclude the invalid month, reset lags, and repeat with alternative inclusion and weighting rules. A negative conditional association can arise from common shocks or timing differences. Account-level switching requires further identification.

[Read the full study report](../REPORT.md) · [Inspect all tables](../results/)

## Reproduction

Use Python 3.12 with the shared requirements. Put the study snapshot next to this notebook or in its parent folder. Run all cells in order. Every experiment is independent. Tables with this experiment's prefix in the local results directory will be replaced.

### Required input tables

- breadth.parquet
- market_A.parquet
- market_B.parquet

### Reference tables

- [06_cohorts.csv](../results/06_cohorts.csv)
- [06_estimates.csv](../results/06_estimates.csv)
- [06_replication.csv](../results/06_replication.csv)
- [06_universe.csv](../results/06_universe.csv)
