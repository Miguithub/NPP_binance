# 07 | Sector reactions to wider crypto access

[07_access_sectors.ipynb](07_access_sectors.ipynb) · [Study overview](../README.md) · [Data notes](../SOURCES.md)

## Research question

Did crypto fund trading and net demand rise while sector activity fell?

## What to check

Inspect all sectors over 5, 10 and 20 sessions around the same policy event. Compare gross volume with international funds and historical Tuesdays. A negative conditional association can arise from common shocks or timing differences. Account-level switching requires further identification.

[Read the full study report](../REPORT.md) · [Inspect all tables](../results/)

## Reproduction

Use Python 3.12 with the shared requirements. Put the study snapshot next to this notebook or in its parent folder. Run all cells in order. Every experiment is independent. Tables with this experiment's prefix in the local results directory will be replaced.

### Required input tables

- flows.parquet
- market_B.parquet

### Reference tables

- [07_persistence.csv](../results/07_persistence.csv)
- [07_windows.csv](../results/07_windows.csv)
