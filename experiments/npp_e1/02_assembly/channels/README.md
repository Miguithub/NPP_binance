# Remittances and passive yield

[Assembly study](../README.md) · [Analysis code](run.py) · [Reference tables](results/)

**Decision.** Use a separate simplex for reported remittances. Keep savings rates and lending balances in a separate comparison of opportunities. Neither source identifies Bitcoin trading volume. The rate evidence is consistent with adjustment inside lending pools. It cannot show that the capital came from Treasury bills or money market funds.

## Remittances

El Salvador's central bank reports family remittances received through cryptocurrency wallets and the total received through all reported channels. The two exhaustive categories within this reporting system are wallet and residual receipts. They need not correspond to two firms, assets or settlement currencies. A crypto wallet can carry dollars. Other channels can include banks and transfer operators. Neither the channel breakdown within that residual nor unrecorded remittances can be identified here.

| Year | Wallet, USD millions | Total, USD millions | Wallet share | Change in other channels, USD millions |
| --- | ---: | ---: | ---: | ---: |
| 2022 | 126.72 | 7,819.57 | 1.621% | — |
| 2023 | 82.93 | 8,181.79 | 1.014% | +406.01 |
| 2024 | 85.50 | 8,479.70 | 1.008% | +295.34 |
| 2025 | 57.67 | 9,987.91 | 0.577% | +1,536.04 |

In 2024 wallet receipts **rose by USD 2.57 million while losing share**. Absolute changes went in opposite directions in two of the three transitions. Four annual observations support a description only.

The [annual results](results/remittance_shares.csv) compute natural-log surprisal and Shannon entropy on the observed simplex. The [three transitions](results/remittance_changes.csv) also use each channel's previous annual share as the single normalized resistance factor. The resulting index is highly sensitive to aggregation because the residual category has almost all the measured mass. Treating that residual as a single firm would imply a spurious near-monopoly.

If reporting omits a fraction $u$ of the true total, the true wallet share lies in $[(1-u)q,(1-u)q+u]$, allowing the omitted activity to use either channel. For example, the 2025 bounds are 0.520% to 10.520% if $u=10$%. This is a sensitivity calculation. No estimate of the unrecorded fraction is available.

The script transcribes paired annual observations from [EFE reporting central bank figures for 2022–23](https://www.prensa.com/centroamerica/las-remesas-con-billeteras-de-criptomonedas-cayeron-345-en-el-salvador-en-2023/) and [EFE reporting central bank figures for 2024–25](https://www.swissinfo.ch/spa/las-remesas-en-billeteras-de-criptomonedas-caen-un-32-%25-en-el-salvador-en-2025/90853113). The [earlier 2022 release](https://www.swissinfo.ch/spa/el-salvador-recibi%C3%B3-126-7-millones-con-billeteras-de-criptomonedas-en-2022/48271054) gave USD 7,741.9 million in total. We use the later comparative report for both 2022 values. Comparisons spanning the two releases can include revisions. Source percentages are recomputed from amounts.

## Passive yield

### Which alternative quoted a higher rate?

Compare Ethereum Morpho supply APYs to the [three-month Treasury constant maturity yield](https://fred.stlouisfed.org/series/DGS3MO) and the [Vanguard Federal Money Market Fund](https://advisors.vanguard.com/investments/products/vmfxx/vanguard-federal-money-market-fund) seven-day yield. Restrict the comparison to date labels with all required quotes. Drop every VMFXX row labeled as gap-filled. Each cohort uses an unweighted cross-market median within day. The table reports the median daily DeFi quote minus each external quote in percentage points.

| Fixed cohort | Common dates | Days | Treasury spread | VMFXX spread |
| --- | --- | ---: | ---: | ---: |
| Seven lending markets | 15 Dec 2025 – 29 Jun 2026 | 134 | −0.595 | −0.456 |
| Two earliest markets | Same dates | 134 | +0.995 | +0.967 |
| Two earliest markets | 15 Mar 2024 – 12 Dec 2025 | 435 | +2.837 | +2.796 |

Market selection alone reversed both signs on the same dates. The [full table](results/yield_comparisons.csv) includes every individual market, both cohorts and a sensitivity converting each cohort APY $a$ in percentage points into $100\ln(1+a/100)$. On the balanced seven-market sample the median quote exceeded the Treasury on 12.69% of dates and VMFXX on 19.40%.

The seven markets come from a study of leveraged borrowers. They are a selected set. The two earliest markets both lend DAI against sUSDe. Relative rates cannot measure invested shares. The [Morpho protocol](https://docs.morpho.org/developers/contracts/irm/) compounds a utilization-dependent supply rate. DGS3MO is a constant-maturity investment-basis quote. VMFXX has a backward-looking seven-day measure. These quote differences do not align day-count conventions, timing, token parity, eligibility, liquidity, fees or risk. They cannot be read as realized returns.

### Does observed lending activity respond to external rates?

For two separately sourced Aave V3 series, regress $100\ln(TVL_{t+7}/TVL_t)$ on the reported pool APY less the comparator in percentage points, with an intercept. Repeat for growth over the **preceding** seven days on the same dates. Use exact calendar lags and only dates with pool and both benchmark quotes. These are retrospective associations. The rate publication time within each day is unavailable.

| Pool | Date range of origins | Days | Next week vs Treasury spread | Prior week vs Treasury spread |
| --- | --- | ---: | ---: | ---: |
| DAI | 13 Feb 2023 – 11 Feb 2026 | 747 | +4.33 | −4.16 |
| USDC | 15 Nov 2024 – 11 Feb 2026 | 307 | +7.47 | −6.83 |

The signs reverse for both benchmarks. All eight [slope tests](results/pool_response.csv) survive two-sided Holm adjustment within that family. A pool's own rate can rise when liquidity falls. The time pattern is compatible with mean reversion and cannot isolate external competition.

To separate the external rate from the pool's own rate, regress next-week growth on both quotes separately, prior growth and year-month indicators. None of the four [external-rate coefficients](results/external_rate_control.csv) survives its own two-sided Holm family (minimum adjusted p = 0.272). Little external rate variation remains within months. The wide intervals leave even economically large effects unresolved. Both regressions use asymptotic normal inference and Bartlett HAC with 14 calendar lags. Excluded dates contribute zero score to the covariance only. No missing return is filled. These exploratory tests are conditional on model specification and do not adjust across all design choices.

The [monthly balance check](results/stock_comparisons.csv) compares changes in log total value locked in each pool with changes in log VMFXX net assets on exact report dates. Opposite directions occurred in 18 of 35 consecutive monthly changes for DAI and 7 of 14 for USDC. Dollar balances include valuation effects and lending dynamics. No deposit or redemption has been traced between these instruments.

## Source and replay notes

The original exports are mirrored by independent repositories. The study pins each revision, checks the five CSVs using SHA-256 after newline normalization and reports the limits of those exports.

- [Morpho data](https://github.com/Igluminati/recursive-leverage-defi/blob/c4e84b4700583ce76b49b5ca42c4d1b732d5e3ab/feature_engineering/data/morpho/morpho_supply_rates.csv) and [query](https://github.com/Igluminati/recursive-leverage-defi/blob/c4e84b4700583ce76b49b5ca42c4d1b732d5e3ab/feature_engineering/src/morpho/get_morpho_supply_rates.py). The [market map](https://github.com/Igluminati/recursive-leverage-defi/blob/c4e84b4700583ce76b49b5ca42c4d1b732d5e3ab/feature_engineering/src/morpho/build_rates.py) and [collateral and loan labels](https://github.com/Igluminati/recursive-leverage-defi/blob/c4e84b4700583ce76b49b5ca42c4d1b732d5e3ab/analysis/whale-archetypes/output/whale_markets_ltv_summary.csv) identify the two earliest markets.
- VMFXX [yield history](https://github.com/AlienShuffle/CashOptimizer/blob/95899810cf73b82eee8a00f06c5d242f2f3e6c50/public/MM/VMFXX/VMFXX-rate-history.csv) and [fund reports](https://github.com/AlienShuffle/CashOptimizer/blob/95899810cf73b82eee8a00f06c5d242f2f3e6c50/public/EDGAR/VMFXX/EDGAR-VMFXX-reports.csv). Quoted decimal yields are multiplied by 100.
- [Aave pool exports](https://github.com/AldanJJay/vaxai/tree/6b063a69c05bdb73a668cc0c9c1e6174f52d6de7/data/raw/defillama) and [collection script](https://github.com/AldanJJay/vaxai/blob/6b063a69c05bdb73a668cc0c9c1e6174f52d6de7/src/data/defillama.py). The source selects Ethereum pools by protocol and symbol. Exported CSVs omit pool IDs. The DAI and USDC labels apply only to the two archived series. They cannot establish complete Aave coverage.

Use Python 3.12, NumPy, pandas, SciPy and PyArrow. From this folder, run the following with your local input directory.

```bash
python run.py --home /path/to/private
```

The directory must contain `series/DGS3MO.parquet` with time and value fields from the [market data pipeline](../../../market_data/) plus `channels/` with the five cached CSVs named in [run.py](run.py). To obtain missing CSVs from the fixed GitHub revisions, append `--download`. Without that option the analysis runs offline. The six tables go to `results/` by default. Supply `--results` to write an independent replay. Only the offline path was executed for the reference run.
