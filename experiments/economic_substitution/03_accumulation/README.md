# 03 | Crypto subscriptions and gold holdings

[03_accumulation.ipynb](03_accumulation.ipynb) · [Study overview](../README.md) · [Data notes](../SOURCES.md)

## Research question

Are net crypto fund flows associated with reduced gold accumulation?

## What to check

Use signed subscriptions and changes in physical holdings. Inspect offset estimates, different time periods, weekly aggregation and an access event. A negative conditional association can arise from common shocks or timing differences. Account-level switching requires further identification.

[Read the full study report](../REPORT.md) · [Inspect all tables](../results/)

## Reproduction

Use Python 3.12 with the shared requirements. Put the study snapshot next to this notebook or in its parent folder. Run all cells in order. Every experiment is independent. Tables with this experiment's prefix in the local results directory will be replaced.

### Required input tables

- flows.parquet

### Reference tables

- [03_event.csv](../results/03_event.csv)
- [03_placebos.csv](../results/03_placebos.csv)
- [03_robustness.csv](../results/03_robustness.csv)
- [03_stability.csv](../results/03_stability.csv)
- [03_timing.csv](../results/03_timing.csv)
