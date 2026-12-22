# Nested Proportionality Principle | Three-level falsification tests

[Research report](REPORT.md) · [Technical supplement](Methods.md) · [Analysis plan](protocol.md) · [Reference tables](results/)

**Main finding.** No hierarchy met the reciprocal displacement criterion. In the daily forecasting experiment, the signed ratio reduced mean KL loss by 20.82% relative to persistence. Relative to a model with its ingredients the estimated gain was −0.092% (95% block interval −0.369% to +0.153%).

Can the edges of a turnover hierarchy survive an independent competition test? Does signed negentropy help forecast tomorrow's distribution once its ingredients are known? This companion study separates these two questions from exact accounting. It uses daily observations. It has no dependency on the repository's intraday model.

## Experiments

Each folder contains a standalone Python notebook and an experiment-specific README. Open any folder for its assumptions, decision rule and output inventory.

| Study | Main contrast | Key output |
| --- | --- | --- |
| [01 · Coverage and stability](01_quality/) | Common sessions, tails, unit roots, breaks and cointegration | [01_stationarity.csv](results/01_stationarity.csv) |
| [02 · Cross-market competition](02_competition/) | Forward residualization, six directions, HAC and Holm | [02_primary.csv](results/02_primary.csv) |
| [03 · Incremental signed negentropy](03_forecast/) | Conditional logits vs matched ingredients and classical baselines | [03_paired.csv](results/03_paired.csv) |
| [04 · Same-venue veto](04_veto/) | Reciprocal effects, shifts and tail sensitivity | [04_veto.csv](results/04_veto.csv) |
| [05 · ETF event](05_event/) | Absolute volumes vs relative changes and historical ranks | [05_summary.csv](results/05_summary.csv) |
| [06 · Alternative hierarchies](06_search/) | All 315 balanced trees on eight labeled tokens | [06_survival.csv](results/06_survival.csv) |

See the [analysis plan](protocol.md). This is a retrospective investigation. Experiment 06 is exploratory and follows the primary tests. The panels overlap economically. Counts of trees and directions are never independent replications.

## Interpretation

For a child with turnover $V_i$ inside a parent $V_P$, write $q_i=V_i/V_P$ and $I_i=-\ln q_i$. Multiplying observed shares along a path recovers the leaf share by construction. Competing children must plausibly draw on the same finite resource. We look for reciprocal displacement in next-period growth of absolute turnover, with no conditioning on the contemporaneous parent sum. A failed screen restricts interpretation. A pass alone would still leave endogeneity unresolved.

The signed implementation uses taker imbalance $g=(B-S)/(B+S)$ and $\eta=g/I$ for $0<q<1$. Internal nodes aggregate buys and sells before computing the ratio. This feature is deterministic conditional on its inputs. Its forecast value is assessed against the same ridge model with the inputs and interactions available. The score is full-distribution KL in nats. A positive percentage gain favors the model with the ratio. Gains are measured in prediction loss, never in investment returns.

## Run

Use Python 3.12. In this directory install the dependencies and start JupyterLab.

```bash
python -m pip install -r requirements.txt
python -m jupyter lab
```

Place the authorized `inputs.zip` snapshot in this directory or set `NPP_HOME` to its containing directory. In Colab choose the file when prompted. Run all cells of each notebook. Inputs are checked against the archive's SHA-256 manifest and staged in a temporary directory. Every notebook writes its own CSV prefix to `results/` in the kernel working directory. Files with the same output name are overwritten on rerun. This directory includes executed notebooks, 32 complete derived tables and a ratio-only extract of the daily event table. The underlying market panels are excluded. The exact original sample requires its private snapshot. If using equivalent inputs instead, preserve the schemas and calendars below. A snapshot in the working directory takes precedence over explicit file paths.

### Reconstructing the inputs

- **External markets** — set `NPP_DATA` to a folder of one Parquet file per symbol, named `SYMBOL.parquet`. Use a unique, ascending, timezone-naive daily `time` key. The [market data pipeline](../market_data/) creates the external series. The study needs BTC, LTC, ETH, XRP, DOGE, BNB and ADA from 2017-11-09 through 2026-12-19 inclusive, SPY, EFA, EEM, GLD, IEF, HYG and UUP on US exchange sessions through 2026-12-18, plus IBIT and ETHA from their first trading sessions. Required market fields are `volume`, `close`, `high`, `low` and `usd`. For crypto use Yahoo Finance reported USD activity. For ETFs use raw close times shares. For IBIT and ETHA only `time` and `usd` are used. Add FRED `VIXCLS.parquet` with `time` and `value` for lagged controls. Common date labels do not imply simultaneous closes.
- **Single venue** — set `NPP_BINANCE` to a wide daily Parquet file with UTC `bar_start` and exclusive `bar_end`, June 2023 through June 2026. For SOL, ADA, ETH, BTC, AVAX, TRX, BNB, NEAR and SUI supply ticker-prefixed `_y` (base volume times close in USDT), `_observed` and `_active_trading`. For the first four also supply `_turnover_usdt_proxy`, `_taker_buy_usdt_proxy` and `_taker_sell_usdt_proxy` in consistent units. The panel includes October 2024 so that its exclusion is explicit. Computations never bridge that month.
- **Archive option** — package the 17 market files under `markets/`, the venue file as `binance.parquet` and a UTF-8 `manifest.json` mapping all 18 relative paths to lowercase SHA-256 hex digests. No archive is needed if the direct environment variables are set.

### Audit and limitations

Inspect the period flags and both legs before drawing conclusions. The Holm families, forecast cutoff, exclusion rules, lag choices and seeds are visible in code. Separate period checks and the event window are descriptive. Neither a lower KL nor liquidity moving across venues identifies a structural elasticity. The fixed token selection can be affected by listing survival, reported volumes can overlap, and ETF turnover does not measure fund subscriptions.

The experimental definition follows M. A. Arnold Barroso's working manuscript on the Negentropy Index and the Nested Proportionality Principle, especially the nested equations and the cross-entropy criterion. The signed imbalance, forecast link, horizon and 1% materiality screen are operational choices for these experiments.
