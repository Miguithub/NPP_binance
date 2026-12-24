# BTC turnover share as a descriptor of volatility regimes

[Research notes](./README.md) · [Intraday results](../intraday.md)

## Scope

This experiment turns the initial exploration into a reproducible pipeline. It asks what economic information BTC's relative position in the transaction simplex contains. The share `BTC_y` is a compositional coordinate. Its meaning depends on the total mass of the system.

The term *informational topology* here refers to this operational description of BTC's position. The analysis tests the incremental predictive value of one coordinate of the system. It cannot establish a complete mathematical topology or a causal NPP mechanism.

## Hypothesis

The exploratory analysis started with a direct price forecast.

$$
\mathrm{BTC\_y}(t)\longrightarrow \mathrm{BTCUSDT}(t+h)
$$

After screening the alternatives, the focus shifted to the probability of a future volatility regime.

$$
\mathrm{BTC\_y}(t)\longrightarrow P(Z^{\mathrm{vol}}_{t+h}=k)
$$

The working hypothesis is that BTC share is more useful as a state descriptor or gating variable than as a direct predictor of price, returns or point volatility.

## Findings from the preceding exploration

These figures belong to the exploratory work that motivated the script. The script estimates the quantities again from the supplied files, exporting the model and split associated with each result. The [intraday summary](../intraday.md) reports the subsequent classifier results separately.

- Contemporaneous correlations of `BTC_y` with `BTCUSDT` were near zero. Pearson was −0.01754 and Spearman was −0.05768.
- Mutual information detected small positive nonlinear dependence with future price. Much of it disappeared after conditioning on the current price level.
- The change in BTC share showed little useful signal for future direction (AUC approximately 0.5012) or expected return.
- Return variance differed across regions of `ΔBTC_y(t−4)`, with a Levene p-value near 0.00188.
- Mutual information fell after normalizing returns by past volatility. This linked the finding to volatility regimes more strongly than to direction.
- Adding the change in BTC share to direct volatility regression yielded almost no gain.
- For three regimes, BTC share and its first difference alone reached 41.8% balanced accuracy against a 33.3% baseline.
- In the combined three-regime decision tree, macro F1 rose from 0.4406 to 0.4650. Walk-forward macro F1 increased from 0.4083 to 0.4233, improving in all five folds.
- Multiscale BTC-share features added little for three regimes. In five regimes with 4.5% tails, holdout macro F1 rose from 0.2588 to 0.2895, a relative gain of 11.9%. Walk-forward macro F1 rose from 0.2304 to 0.2562, a relative gain of 11.2%, winning in all five folds.
- For five unconstrained quintiles, the relative gains were 7.4% on holdout and 4.8% in walk-forward evaluation.

## Experimental blocks A–K

The script `analisis_topologia_informacional_btc.py` implements the following tests.

| Block | Question | Main output |
| --- | --- | --- |
| A | How does current BTC share relate to price? | Pearson, Spearman and mutual information |
| B–C | Does dependence with future price survive adjustment for current price? | Dependence and partial correlation |
| D | Does changing BTC share relate to level, change or return? | Metrics by target and lag |
| E | Which past lags carry information? | Lag sweep using available history |
| F | Does the candidate lag inform direction, magnitude, tails or variance? | AUC, mutual information, Levene test and standardized returns |
| G | Does it inform future volatility, and at what horizon? | Lag-by-horizon matrix |
| H | Does it improve regression given past volatility? | Holdout and walk-forward regression results |
| I | Does it help distinguish three regimes? | Dummy model, trees and nested boosting comparisons |
| J | Does its utility increase with five regimes and explicit tails? | Holdout, class-level and walk-forward metrics |
| K | How much does topology add against a matched control? | Paired comparisons within model families |

## Measuring incremental information

Comparing a simple tree to a high-dimensional boosting model confounds new information with model capacity and feature count. The script therefore uses the following comparisons.

1. `tree_topology` against `dummy_most_frequent` measures basic standalone signal.
2. `tree_volatility_plus_topology` against `tree_volatility` measures incremental value in a tree.
3. `advanced_volatility_plus_topology` against `advanced_volatility_multiscale` measures incremental value within the same boosting architecture.
4. `advanced_topology_multiscale` measures the standalone capacity of the multiscale topology family.

Both gains are oriented so that a positive value favors topology.

$$
\mathrm{Gain}_{F1}=F1_{\mathrm{with\ topology}}-F1_{\mathrm{control}}
$$

$$
\mathrm{Gain}_{\mathrm{log\ loss}}=\mathrm{LogLoss}_{\mathrm{control}}-\mathrm{LogLoss}_{\mathrm{with\ topology}}
$$

The script saves comparisons in `13_utilidad_topologia.csv` and summaries by regime in `14_resumen_utilidad_topologia.csv`.

## Time ordering and leakage controls

- The pipeline preserves chronological order.
- Rolling features, exponential moving averages, momentum and lags use information through $t$.
- Only the target uses volatility observations from $t+1$ through $t+h$.
- The last 30% of the series forms a chronological holdout.
- The pipeline purges $h$ observations between training and test to prevent training targets from entering the test period.
- Each walk-forward fold uses an expanding training window and a gap of $h$.
- Each split's training sample determines regime cutoffs, tail definitions and comparison groups.
- Lag exploration stays within the development sample. The holdout plays no role in hypothesis selection.

The last restriction makes this pipeline more conservative than the initial exploration. The numerical results can consequently differ.

## Feature families

**Transaction topology.** BTC share, its first difference, absolute change and log difference, Shannon surprisal $-\log(\mathrm{BTC\_y})$, logit, lags from ten minutes to six hours, rolling means, dispersion, momentum and deviations from simple and exponential moving averages.

**Volatility state.** Past root-mean-square volatility, multiscale lags, means, dispersion and volatility deviations.

**Interactions.** Products of observed volatility with BTC-share levels, changes, dispersion and deviations. The conditional hypothesis is

$$
P(Z_{\mathrm{future}}\mid\sigma_{\mathrm{past}},\mathrm{BTC\_y})
\ne P(Z_{\mathrm{future}}\mid\sigma_{\mathrm{past}}).
$$

These first-order NPP components come from prices and the simplex. They are transferable and auditable. The study omits market microstructure, order books, effective costs, advanced conditional volatility and direct, separately identified measurements of $gp$ and $\eta$.

## Reading the results

Macro F1 is the main classification metric because it gives each regime equal weight. Accuracy can rise even if the model ignores an entire minority tail. Read it alongside balanced accuracy, recall by class and log loss.

A favorable conclusion requires all of the following.

- A positive incremental gain against a control with the same architecture.
- Improvement in most chronological folds.
- Nonzero, economically useful tail recall.
- No disproportionate deterioration in log loss.
- Agreement between holdout and walk-forward evidence.

Feature importance cannot establish causality or the percentage of the phenomenon explained. Correlated predictors can share or substitute for each other's importance.

## Potential use as a gate

A five-state probability vector $[P_{XL},P_L,P_M,P_H,P_{XH}]$ could inform an ensemble or graph model, or weight specialist forecasts.

$$
\hat y=\sum_{k=1}^{5}P(Z=k\mid X_t)f_k(X_t)
$$

The script evaluates the regime vector before connecting it to a GAT. The first question is whether the vector has out-of-sample value. The second is how much of that value comes from BTC share.

## Reproduction

Run from the repository root. The empirical workflow requires the price and share files. Replace the example paths with accessible local files.

**Google Colab**

```bash
python -m pip install -r requirements_topologia_informacional.txt
python analisis_topologia_informacional_btc.py --mount-drive
```

**Local run**

```bash
python analisis_topologia_informacional_btc.py \
  --price-path /path/to/0626p.parquet \
  --simplex-path /path/to/0626dfyp.parquet \
  --output-dir results_local/btc_topology
```

**Synthetic integration test without the Parquet inputs**

```bash
python analisis_topologia_informacional_btc.py \
  --synthetic --synthetic-rows 4000 --folds 2 \
  --backend histgb --output-dir results_local/topology_smoke
```

The synthetic run checks the workflow only. Its output cannot reproduce the empirical findings.
