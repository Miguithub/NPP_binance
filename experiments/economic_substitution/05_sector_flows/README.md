# 05 | Net creation and redemption across funds

[05_sector_flows.ipynb](05_sector_flows.ipynb) · [Study overview](../README.md) · [Data notes](../SOURCES.md)

## Research question

Is the net buying of sector funds lower on days with crypto inflows?

## What to check

Check IBIT timing before comparing sectors. Apply Holm across every eligible ticker and offset. The short, incomplete archive supports exploratory screening only. A negative conditional association can arise from common shocks or timing differences. Account-level switching requires further identification.

[Read the full study report](../REPORT.md) · [Inspect all tables](../results/)

## Reproduction

Use Python 3.12 with the shared requirements. Put the study snapshot next to this notebook or in its parent folder. Run all cells in order. Every experiment is independent. Tables with this experiment's prefix in the local results directory will be replaced.

### Required input tables

- fund_flows.parquet

### Reference tables

- [05_coverage.csv](../results/05_coverage.csv)
- [05_sector_signs.csv](../results/05_sector_signs.csv)
- [05_tests.csv](../results/05_tests.csv)
- [05_timing.csv](../results/05_timing.csv)
