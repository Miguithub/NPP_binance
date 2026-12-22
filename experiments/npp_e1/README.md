# E1 · Nested proportions and the competitive state of a market

**What remains exact when markets change?** With compatible positive volumes, multiplying conditional shares reconstructs the leaf share. Resistance affects the ranking. The empirical questions concern the definition of each parent, the measurement of its denominator, the stability of resistance and how the ranking responds to changes in economic activity.

| Study | Main result | Materials |
| --- | --- | --- |
| 01 · October 2024 | Recovered 41 Binance pairs. In 31 masked months, median BTC share error fell from 24.80 percentage points for the eight-name universe to 2.88 with a synthetic tail and 1.05 with an observed core plus tail. | [Report](01_october/) · [Notebook](01_october/01_october.ipynb) · [Tables](01_october/results/) |
| 02 · BTC and adjacent markets | Form one parent per economic function. Measured turnover, net cash flow, payment value and lending yields require separate denominators. | [Report](02_assembly/) · [Payment and yield evidence](02_assembly/channels/) · [Notebook](02_assembly/02_assembly.ipynb) · [Tables](02_assembly/results/) |
| 03 · Resistance and ranking | Relative trade counts passed both periods at one level. A concave trailing-turnover candidate moved less. The original two-level choice missed its later dispersion and ordering screens. | [Report](03_factors/) · [Notebook](03_factors/03_factors.ipynb) · [Tables](03_factors/results/) |
| 04 · Industry structure | Across four industries and five measurement windows, the index tracked 88 of 110 changes in effective concentration. Current share ranked the next year better in all five late samples. | [Report](04_industries/) · [Source guide](04_industries/DATA.md) · [Notebook](04_industries/04_industries.ipynb) · [Tables](04_industries/results/) |

## Definitions

NPP$(p,q)$ counts the number of nested enclosing economic volumes $p$ and the number of resistance factors $q$. A time window does not create a parent. At each split the immediate children form a probability simplex. A residual represents the unnamed portion of a measured market and must remain visible. Unknown unrecorded activity requires sensitivity bounds. Without a credible denominator, a measured share applies only to the observed universe.

For $q=1$, use a nonnegative endowment $c$, normalize it at each node and compute

$$
r_i=Y_p(i\mid m)=\frac{y_i}{Y_{S,m}},\qquad
G_{r,i}=\frac{c_i}{\sum_{j\in m}c_j},\qquad
\eta_i=\frac{G_{r,i}}{-\ln r_i}.
$$

For positive interior shares and positive resistance along the path, $V_0/V_p=\prod_k r_k=\exp(-\sum_k G_{r,k}/\eta_k)$. The largest numerical discrepancy for BTC in the main factor experiment was below $3\times10^{-16}$. The cancellation holds independently of the chosen resistance. The study follows M. A. Arnold Barroso's working manuscript on the Negentropy Index and the Nested Proportionality Principle, equations 2–8 and 10–16. The screening thresholds and alternative power transforms are choices for this retrospective study.

## Run the notebooks locally

Use the private E1 replication archive for the exact data vintage. Extract the entire archive before opening a notebook. Public GitHub readers can inspect the 38 result tables without the input data. Each directory contains a separate English report. The second report includes a channel supplement. The numbered notebooks embed their analysis code.

1. Use Python 3.12. From the directory containing this README, install the dependencies and start JupyterLab.
2. Keep the `private` directory beside the four study folders. If it lives elsewhere, set `NPP_HOME` to its absolute path or edit `INPUT_OVERRIDE` in the first notebook cell. No Drive mount or live API request is needed.
3. Open 03 or 04 directly and run all cells in order. Both use local inputs and compare their outputs with the published tables. Study 03 uses a numeric input cache that can be rebuilt with `build_cache(input_dir)` from the source Parquet files. Study 04 uses only the Python standard library. Study 01 rebuilds the October panels used in 02. The notebooks write CSVs to `replay/` beside the private directory by default. Set `NPP_OUTPUT` to choose a different root. If you change the source panels, rebuild the 03 cache explicitly.
4. Run `python verify.py` to check the published research tables using only the Python standard library. Use `python verify.py --replay /path/to/replay` to compare a new run against the reference results.

```bash
python -m pip install -r requirements.txt
python -m jupyter lab
```

On Windows PowerShell a custom input location can be specified before opening JupyterLab.

```powershell
$env:NPP_HOME = 'D:\Research\E1\private'
python -m jupyter lab
```

The reference modules used Python 3.12.14, NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1, PyArrow 26.0.1 and statsmodels 0.15.0. All four notebooks were replayed cell by cell in Python. All 38 outputs matched. For 03 and 04, isolated Python runs reproduced all 21 published CSVs byte for byte. Validation ran offline, outside the Jupyter interface. The last cell in each revised notebook checks the generated tables.

## Data contract and interpretation

- The daily panel covers 1 June 2023 to 30 June 2026. `062023-062026.parquet` uses a UTC `bar_start`, an exclusive `bar_end`, total `YS` and ticker-prefixed fields. Its SHA-256 digest is `236c14c61ce7b6685172e387b809fb5a85f69c242d665001e982bc87837b412d`. Retain the original simulated month solely for the source audit.
- Study 01 documents the Yahoo series, September controls, October source and recovered candles. Large original inputs stay outside the public repository. Each October variant uses a distinct file and source label. Study 03 excludes October from the selection and evaluation of G.
- Study 02 documents the external panels, the silver series, VC estimates and the supplementary yield files. Study 04 includes a pinned source register, transcription rules and missing-market scenarios.
- Every result applies to the stated sample. These data do not measure the full shadow economy. The study can describe concentration and rank changes. Estimating market power or structural substitution requires independent information about costs, demand or intervention effects.
