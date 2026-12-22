# 02 · Choosing the parent market for Bitcoin

[PDF brief](02_assembly.pdf) · [Python notebook](02_assembly.ipynb) · [Study guide](../README.md)

[Notebook](02_assembly.ipynb) · [Path calculations](run.py) · [Payment and yield study](channels/README.md) · [Monthly shares](results/monthly_shares.csv)

**Use a separate tree for each economic function.** Start with BTC and the other active labels in the covered Binance USDT panel. For trading comparisons, attach one compatible outside instrument at a time. Gold and technology serve different investor decisions. Pooling their turnover would change the question. The first level describes a venue. The second is a conditional accounting scenario, with economic substitution still unverified.

## Which quantities can enter the same denominator?

| Function | Comparison | Assembly decision |
| --- | --- | --- |
| Store of value | Gold (GLD) and silver (SLV) fund turnover | One metal fund per tree. Use changes in physical holdings separately to study accumulation. |
| Speculation | Technology (XLK), Nasdaq-100 exposure (QQQ) and US venture financing | One listed instrument per trading tree. Keep primary venture financing on its quarterly clock. |
| Payments | Wallet receipts and all other reported family remittances in El Salvador | Use an independent payments simplex. The residual includes multiple intermediaries. The dollar ETF UUP is a currency-market diagnostic. |
| Passive yield | Treasury bill ETF (BIL), Treasury yields, a money fund and stablecoin lending | BIL turnover supports a trading comparison. Compare yields as percentage points and stocks as changes in assets. A trading day can contain many transactions in the same balance. |

For an eligible day, $y_i$ is base units traded times the closing USDT price. Convert all covered assets using the same USDT/USD close. Let $B$ denote converted BTC activity, $C$ total covered venue activity including BTC, and $X$ one ETF's share volume times unadjusted close. Exclude the USDT self-reference. The venue remains a proxy for one trading ecosystem. It omits other venues, OTC trades, custody changes and unobserved transfers. ETF turnover can reflect market making and repeated trades.

$$
r_1=B/C,\quad r_2=C/(C+X),\qquad r_1r_2=B/(C+X).
$$

At the first split the sibling is $C-B$. At the second it is $X$. The observed product and surprisal identities held within floating-point tolerance across all six [path audits](results/path_audit.csv). This answers the accounting question for every admissible partition. A common date label does not align the UTC day with the exchange close. We only use US trading dates, and never substitute a zero for a missing exchange session.

## How much does the parent change the measured BTC share?

| ETF | Observed sessions | Median venue share in parent | Median BTC share in parent | Bias from retaining only eight assets, pp |
| --- | ---: | ---: | ---: | ---: |
| GLD | 749 | 82.23% | 15.56% | +12.64 |
| SLV | 249 | 83.61% | 14.35% | +12.00 |
| XLK | 749 | 87.22% | 16.77% | +15.02 |
| QQQ | 249 | 23.45% | 4.23% | +0.62 |
| BIL | 749 | 93.10% | 17.92% | +18.02 |
| UUP | 749 | 99.71% | 19.69% | +23.87 |

Each column is a separate median. The final column takes the daily difference between $B/(C_8+X)$ and $B/(C+X)$ before computing its median. All samples end on 30 June 2026. The two short panels begin on 3 July 2025. The others begin in June 2023. October 2024 is absent from observed estimates. Each available reconstruction has a separate scenario row. Differences between ETFs reflect units, instrument size and sample periods. The [common-window check](../03_factors/results/node_first.csv) uses the same 249 session labels and 28 prior sessions before scoring.

## Does activity move between markets?

The [13 exploratory regressions](results/activity.csv) use log changes in absolute turnover. We regress BTC or the covered venue on each candidate, with five lags of both series, weekday effects, SPY trading growth, absolute SPY returns, lagged log VIX and a vendor indicator when identified. The thirteenth regression compares BTC with the rest of its venue. Differences and lags restart after the missing month and the vendor change. Each contrast uses a one-sided negative test, ten-lag HAC uncertainty and a Holm adjustment across 13 comparisons. Monthly sign fractions describe residuals from the pooled specification. They allow time variation and carry no claim of separate identification.

| BTC versus | Partial correlation | Usable dates | Months with negative residual correlation |
| --- | ---: | ---: | ---: |
| Other covered Binance assets | +0.776 | 731 | 0.0% |
| Gold | +0.097 | 731 | 33.3% |
| Silver | +0.140 | 243 | 25.0% |
| Technology | +0.156 | 731 | 27.8% |
| Nasdaq-100 | +0.148 | 243 | 16.7% |
| Treasury bill ETF | +0.070 | 731 | 38.9% |
| US dollar ETF | +0.054 | 731 | 38.9% |

No comparison met the negative test. Both legs may grow during market-wide news even when individual investors switch. Establishing substitution requires a cost or access change and measurements of both choices for an overlapping population. The earlier [fund-flow experiment](../../economic_substitution/REPORT.md) also found a change of sign between two gold subsamples.

## Three separate allocation checks

- **Venture financing.** Over [seven full quarters](results/venture.csv), 2024 Q4 through 2026 Q2, the Spearman correlation between US venture deal value and net BTC and ETH fund flows was −0.50 in levels and −0.257 in differences. Leave-one-quarter-out level correlations ranged from −0.886 to −0.314. Seven observations, private deal values and potentially negative subscriptions cannot support a common positive turnover simplex.
- **Remittances.** Wallets accounted for 1.621% of recorded receipts in El Salvador in 2022 and 0.577% in 2025. Other channels moved in the opposite direction twice in three annual changes. Wallets may process fiat. These totals do not identify a BTC-specific share, distinguish banks from fintech or measure unrecorded transfers.
- **Yield.** Across 134 matched dates, the median seven-market stablecoin lending quote was 0.595 percentage points below the three-month Treasury quote and 0.456 below VMFXX. Using only the two earliest markets reversed the signs. None of four conditional tests on Aave pool assets isolated a significant external-rate effect after Holm correction. See the [channel report and source audit](channels/README.md).

## Reproduction and sources

Use the [replication instructions](../README.md). Rebuild October first if either panel is missing. Under `NPP_HOME` supply both October panels, `series/USDT.parquet` and `series/DGS3MO.parquet`, plus the original `market_A.parquet`, `market_B.parquet` and `flows.parquet` described in the [market source register](../../economic_substitution/SOURCES.md). The [preparation code](../../economic_substitution/preparation/) documents how to reconstruct the three market files. The USDT quote uses [Yahoo Finance](https://finance.yahoo.com/quote/USDT-USD/history/). For `silver.csv`, select the date, close and share volume rows for 3 July 2025 through 30 June 2026 from [ChartExchange SLV](https://chartexchange.com/symbol/nyse-slv/historical/). Store ascending ISO dates, with columns `time,close,volume`. The [Minnesota State Board of Investment meeting materials](https://www.msbi.us/sites/default/files/2026-12/meeting_materials_iac_meeting_december_2_2026.pdf#page=184), slide headed “U.S. Venture Capital Investments by Quarter”, supply the rounded deal values transcribed in the code.

Run `python run.py` and `python channels/run.py` from this directory. The notebook contains both implementations. It writes two private dated path tables and separate research CSVs. No credentials or live requests are needed with the archive.
