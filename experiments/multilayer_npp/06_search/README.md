# 06 | Exhaustive balanced-tree stress test

[06_search.ipynb](06_search.ipynb) · [Setup and data schema](../README.md) · [Analysis plan](../protocol.md)

## Question

Can any balanced three-level hierarchy among eight selected platform tokens survive the reciprocal screen?

## Method

Enumerate 315 labeled balanced trees, deduplicate 273 splits, correct all 546 directions jointly and check the estimator on a simulated effect.

[Read the full study report](../REPORT.md) · [Inspect all tables](../results/)

## Reproduction

Use Python 3.12 and the shared requirements. Place the private `inputs.zip` beside the notebook or in its parent, or set `NPP_HOME` to the directory containing it. In Colab select the snapshot when prompted. Execute every cell in order. The notebook reads the Binance daily USDT panel independently of every other notebook. Existing output tables with the same prefix in the working directory are replaced.

## Decision

A tree needs all seven splits to pass in both directions with stable signs. This exploratory search uses the same data and cannot replace independent validation.

## Reference tables

- [06_directions.csv](../results/06_directions.csv)
- [06_pairs.csv](../results/06_pairs.csv)
- [06_simulation.csv](../results/06_simulation.csv)
- [06_summary.csv](../results/06_summary.csv)
- [06_survival.csv](../results/06_survival.csv)
- [06_trees.csv](../results/06_trees.csv)
