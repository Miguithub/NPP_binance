# 02 | Equity-market access and crypto turnover

[02_access.ipynb](02_access.ipynb) · [Study overview](../README.md) · [Data notes](../SOURCES.md)

## Research question

Does closing US stock exchanges increase global crypto trading?

## What to check

Compare US closures with symmetric open weekdays. Inspect year blocks, calendar placebos, the two earlier assets, scheduled holidays and national days of mourning. A negative conditional association can arise from common shocks or timing differences. Account-level switching requires further identification.

[Read the full study report](../REPORT.md) · [Inspect all tables](../results/)

## Reproduction

Use Python 3.12 with the shared requirements. Put the study snapshot next to this notebook or in its parent folder. Run all cells in order. Every experiment is independent. Tables with this experiment's prefix in the local results directory will be replaced.

### Required input tables

- access.parquet

### Reference tables

- [02_calendar.csv](../results/02_calendar.csv)
- [02_events.csv](../results/02_events.csv)
- [02_sensitivity.csv](../results/02_sensitivity.csv)
- [02_summary.csv](../results/02_summary.csv)
