# 05 | Spot Bitcoin approval as an event diagnostic

[05_event.ipynb](05_event.ipynb) · [Setup and data schema](../README.md) · [Analysis plan](../protocol.md)

## Question

Do changes in relative turnover around the US spot Bitcoin approval correspond to opposing absolute movements?

## Method

Compare geometric means across 5, 10 and 20 sessions on either side, exclude the announcement, inspect adjacent windows and historical Wednesday placebos.

[Read the full study report](../REPORT.md) · [Inspect all tables](../results/)

## Reproduction

Use Python 3.12 and the shared requirements. Place the private `inputs.zip` beside the notebook or in its parent, or set `NPP_HOME` to the directory containing it. In Colab select the snapshot when prompted. Execute every cell in order. The notebook reads the External daily markets panel independently of every other notebook. Existing output tables with the same prefix in the working directory are replaced.

## Decision

A relative gain with both legs falling contradicts a mechanical inflow interpretation. Overlapping placebos give descriptive ranks. Anticipation, direct effects and concurrent news block causal identification.

## Reference tables

- [05_contrasts.csv](../results/05_contrasts.csv)
- [05_daily_ratios.csv](../results/05_daily_ratios.csv) contains the event dates, session offsets and log ratios. A local run produces the full 05_daily.csv, including the source turnover levels.
- [05_placebos.csv](../results/05_placebos.csv)
- [05_summary.csv](../results/05_summary.csv)
