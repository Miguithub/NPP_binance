# 04 | Same-venue displacement and veto

[04_veto.ipynb](04_veto.ipynb) · [Setup and data schema](../README.md) · [Analysis plan](../protocol.md)

## Question

Do SOL and ADA, their basket and ETH, and the combined basket and BTC act as reciprocal substitutes?

## Method

Estimate both log-growth directions for each sibling pair on separate contiguous segments pooled in one fit. Use HAC(14), within-segment shifts, temporal splits and clipping.

[Read the full study report](../REPORT.md) · [Inspect all tables](../results/)

## Reproduction

Use Python 3.12 and the shared requirements. Place the private `inputs.zip` beside the notebook or in its parent, or set `NPP_HOME` to the directory containing it. In Colab select the snapshot when prompted. Execute every cell in order. The notebook reads the Binance daily USDT panel independently of every other notebook. Existing output tables with the same prefix in the working directory are replaced.

## Decision

Each direction must pass the Holm and circular shift checks at 5% and retain its negative sign across subsamples and clipping. All three reciprocal pairs are necessary.

## Reference tables

- [04_segments.csv](../results/04_segments.csv)
- [04_sensitivity.csv](../results/04_sensitivity.csv)
- [04_veto.csv](../results/04_veto.csv)
