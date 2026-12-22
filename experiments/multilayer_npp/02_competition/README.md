# 02 | Reciprocal displacement across markets

[02_competition.ipynb](02_competition.ipynb) · [Setup and data schema](../README.md) · [Analysis plan](../protocol.md)

## Question

Does each sibling predict lower next-session growth in the other?

## Method

Estimate a forward partialling-out score with flexible ridge controls, a five-session gap and HAC(10). Compare a linear fit, different periods, calendar selections and shock exclusions.

[Read the full study report](../REPORT.md) · [Inspect all tables](../results/)

## Reproduction

Use Python 3.12 and the shared requirements. Place the private `inputs.zip` beside the notebook or in its parent, or set `NPP_HOME` to the directory containing it. In Colab select the snapshot when prompted. Execute every cell in order. The notebook reads the External daily markets panel independently of every other notebook. Existing output tables with the same prefix in the working directory are replaced.

## Decision

Require all six negative one-sided tests to survive Holm at 5% and all six signs to remain negative in three periods. Failure vetoes the proposed economic partition at this horizon.

## Reference tables

- [02_folds.csv](../results/02_folds.csv)
- [02_nuisance.csv](../results/02_nuisance.csv)
- [02_primary.csv](../results/02_primary.csv)
- [02_sensitivity.csv](../results/02_sensitivity.csv)
