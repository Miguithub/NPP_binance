# 04 | Fee changes and execution routes

[04_routes.ipynb](04_routes.ipynb) · [Study overview](../README.md) · [Data notes](../SOURCES.md)

## Research question

Does a relative fee change redirect volume between quote currencies?

## What to check

Compare both routes against donor assets at entry and expiry. A switch in quote currency holds the underlying asset fixed. This is an auxiliary mechanism test. A negative conditional association can arise from common shocks or timing differences. Account-level switching requires further identification.

## Reproduction

Use Python 3.12 with the shared requirements. Put the study snapshot next to this notebook or in its parent folder. Run all cells in order. Every experiment is independent. Tables with this experiment's prefix in the local results directory will be replaced.

### Required input tables

- routes.parquet

### Generated tables

- 04_checks.csv
- 04_decision.csv
- 04_labels.csv
- 04_primary.csv
