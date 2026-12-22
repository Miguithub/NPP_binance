# Economic substitution around crypto markets

[Research report](REPORT.md) · [Sector comparison](../../README.md#which-markets-compete-with-crypto) · [Source register](SOURCES.md) · [Reference tables](results/)

**Main finding.** All 26 common instruments had positive conditional activity correlations with crypto in both windows. Of the eleven sector funds, only real estate (XLRE) had a negative flow association at all five offsets. Its reference interval included zero. None of the 175 fund and offset comparisons passed the 5% Holm screen.

Which markets compete with crypto for the same investor's speculative activity or long-term savings? These seven standalone Python notebooks separate daily trading, net subscriptions, asset holdings and choice of execution route. The study screens the complete set of 11 S&P 500 sectors, broad US and international equity exposures, rates, credit, metals, agriculture, energy, currency and index instruments. It also repeats the sector comparison with a wider venue panel.

## Research design

Economic substitutes satisfy $\partial E[Q_i]/\partial c_j>0$ for comparable investors and a relevant exogenous change in the cost of obtaining service $j$. The effective cost can include fees, access frictions and execution costs. A price change can also carry news about future returns. None of the observed price series is a clean instrument for investor choice.

The candidate set is organized by the economic service. A speculator might choose between crypto, high-volatility equities and daily leveraged exposure. An investor seeking to store wealth might allocate savings between crypto funds, equities and gold. A choice between two quote currencies can change transaction counts without changing the position in the underlying asset.

| Experiment | Observable implication | Output to open first |
| --- | --- | --- |
| [01 · Markets](01_markets/) | Negative conditional activity in both windows | [01_replication.csv](results/01_replication.csv) |
| [02 · Closures](02_access/) | Crypto activity rises when shares are unavailable | [02_summary.csv](results/02_summary.csv) |
| [03 · Accumulation](03_accumulation/) | Crypto subscriptions rise while physical gold holdings fall | [03_timing.csv](results/03_timing.csv) |
| [04 · Routes](04_routes/) | Opposite changes in both routes when relative fees change | [04_decision.csv](results/04_decision.csv) |
| [05 · Fund flows](05_sector_flows/) | Negative sector flows conditional on crypto inflows | [05_tests.csv](results/05_tests.csv) |
| [06 · Breadth](06_breadth/) | Repeated result for common active instruments on Binance | [06_replication.csv](results/06_replication.csv) |
| [07 · Access event](07_access_sectors/) | Crypto access expansion coincides with lower sector turnover | [07_windows.csv](results/07_windows.csv) |

## Reproduction

Use Python 3.12. Install requirements from this directory, then start JupyterLab.

```bash
python -m pip install -r requirements.txt
python -m jupyter lab
```

Each notebook runs independently from top to bottom. Place the authorized `inputs_daily.zip` beside the notebook or in the parent directory. Alternatively set `NPP_HOME` to the containing directory, or `NPP_DATA` to a directory with the corresponding uncompressed Parquet files. An archive takes priority. Colab prompts for the private archive when needed. The archive includes a SHA-256 manifest keyed by file name. Each experiment overwrites only the CSV files with its prefix under `results/` in the working directory.

The [source register](SOURCES.md) describes the input schema, windows and measurement limitations. The executed notebooks show the original estimates. The [29 reference tables](results/) can be inspected directly. Exact historical replay requires the authorized snapshot or equivalent inputs. See [panel preparation](preparation/) and [the SQL builder](build_sqlite.py). To validate, compare tables within numerical tolerance and check dates and row counts.

## Decisions and limits

This is retrospective research. The two non-overlapping samples test temporal stability. They are not assumed independent draws. Different tables share instruments, public events and dates. The initial and expanded panels are different measures of crypto activity. The use of response autoregression, alternative settlement alignments and structural stability checks is exploratory. The family-specific Holm corrections do not control every choice across notebooks.

For a proposed nested partition, an observed leaf share is the product of its conditional shares. That identity cannot select a competitor. Expand a layer only when its proposed branches target an overlapping population, compete for the same resource, have compatible accounting units and withstand a separate test of reallocation. A pair of complementary shares mechanically moves in opposite directions. The code never treats this as substitution. Net subscriptions can be negative, so they cannot enter positive turnover denominators.

A useful follow-up would randomize access or fees across eligible brokerage clients, monitor signed purchases and pre-existing positions across platforms, test both cost directions and report interference. Aggregate data alone cannot link a purchase on one side to a sale on the other.


## Recreate the figure

From this directory, run `python plot_sectors.py` to render [the sector comparison](sectors.svg) from the published tables. The left panel shows partial correlations. The right panel shows slopes and marginal intervals at the reference offset. The two panels use different samples and units.

## Optional local database

With an authorized input archive, install the study requirements and run the command below from this directory. It builds a local SQLite database with the eight input panels, the published results, a coverage audit and two views. The script refuses to replace an existing database.

~~~bash
python build_sqlite.py --inputs /path/to/inputs_daily.zip --output study.sqlite
~~~

Use `sector_daily` for eight crypto and eleven ETF activity measures on 1,682 common session labels. Check the sample flag before taking differences. Use `sector_results` to compare the four activity coefficients with fund flows and marginal uncertainty. Volumes in USD and shares have different units.
