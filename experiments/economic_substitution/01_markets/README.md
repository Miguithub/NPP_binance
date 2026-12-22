# 01 | Trading across 11 sectors and rival markets

[01_markets.ipynb](01_markets.ipynb) · [Study overview](../README.md) · [Data notes](../SOURCES.md)

## Research question

Do negative residual activity associations repeat across two trading windows?

## What to check

Compare all 26 common candidates with an intersection-union test, Holm and HAC(10). Inspect all nine supplementary proxies. Lag effects and removal of general trading activity are diagnostic. A negative conditional association can arise from common shocks or timing differences. Account-level switching requires further identification.

[Read the full study report](../REPORT.md) · [Inspect all tables](../results/)

## Reproduction

Use Python 3.12 with the shared requirements. Put the study snapshot next to this notebook or in its parent folder. Run all cells in order. Every experiment is independent. Tables with this experiment's prefix in the local results directory will be replaced.

### Required input tables

- market_A.parquet
- market_B.parquet
- vendor_deltas.parquet

### Reference tables

- [01_coins.csv](../results/01_coins.csv)
- [01_estimates.csv](../results/01_estimates.csv)
- [01_extensions.csv](../results/01_extensions.csv)
- [01_replication.csv](../results/01_replication.csv)
- [01_robustness.csv](../results/01_robustness.csv)
- [01_vendor.csv](../results/01_vendor.csv)
