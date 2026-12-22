# 04 · Can negentropy describe the current competitive state?

[PDF brief](04_industries.pdf) · [Python notebook](04_industries.ipynb) · [Study guide](../README.md)

**The lagged-share version highlights concentration and often delays a leadership change.** It agreed with the current ordering of firms in 93.4% to 96.3% of comparable pairs, averaged by annual window. It captured the direction of 88 out of 110 contemporaneous changes in concentration among matched participants. Current market share alone ranked the following year's volumes better in all five late subsamples. These are different tests. A descriptive statistic can be useful even when it adds little to a forecast.

[Data and reconstruction guide](DATA.md) · [Source revisions](sources.csv) · [Annual states](results/state.csv) · [Results by industry](results/summary.csv) · [Code](run.py)

## Evidence across four industries

The study covers car sales, mobile devices, personal computers and commercial aircraft deliveries. The phone series changes scope in 2015, so we start a new panel. Figures come from historical annual tables, with 124 of 125 candidate annual distributions retained. We have no independent measure of unregistered sales, grey-market activity or other hidden transactions.

| Market definition | Accepted years | Median named share of reported total | Years with at least 80% named | Median HHI bounds |
| --- | ---: | ---: | ---: | ---: |
| French new passenger cars by brand, 2004–09 and 2017–23 | 13 | 95.0% | 13 | 0.097–0.099 |
| Worldwide mobile handsets, 1997–2014 | 18 | 71.9% | 2 | 0.140–0.220 |
| Worldwide smartphones, 2015–25 | 11 | 66.3% | 0 | 0.094–0.208 |
| Worldwide PC shipments by vendor, 1994–2024, excluding 2020 | 30 | 56.1% | 4 | 0.072–0.268 |
| Airbus and Boeing deliveries, 1974–2025 | 52 | 100% of the pair | 52 within the pair | 0.546–0.546 |

The first four rows use reported market totals. The aircraft denominator contains just the two producers. It gives a conditional duopoly benchmark, with unknown coverage of the wider aircraft market. The auto rows refer to brands. Common ownership can make concentration by corporate group higher. The reported HHI columns give separate medians of annual lower and upper bounds.

### What changed in the strongest sample?

In French new cars, the top two observed brands' combined share declined from 45.31% in 2004 to 29.27% in 2023. Allowing all unnamed reported sales to accrue to one additional brand, 2004 HHI still lies between 0.13694 and 0.13855, above the 2023 range of 0.07331 to 0.07847. If as much as 10% of true activity were absent from the reports, the earlier lower bound of 0.11092 still exceeds the later upper bound of 0.10175. At 20% the ranges overlap. This is a sensitivity calculation. The size of the hidden market remains unknown.

For comparable brands, the effective number implied by the negentropy scores increased from 4.06 in 2005 to 7.63 in 2023. The share-based comparison rose from 6.95 to 11.33. This indicates a wider distribution of relative strength across brands. The gap from 2010 through 2016 prevents uninterrupted tracking of that transition.

[Coverage stress test](results/hidden_mass.csv) · [Matched annual measures](results/matched.csv)

## What the index measures

For each immediate market, let $Y_S^{obs}$ be recorded volume, $V_{\mathrm{named}}$ the sum for individually named participants and $r_i=Y_p(i\mid m)=y_i/Y_S^{obs}$. Reported coverage is $\sum_i r_i=V_{\mathrm{named}}/Y_S^{obs}$. Assign the unidentified mass $u=1-\sum_i r_i$ to an outside category for accounting. We never rank that category as a firm. Shares entering surprisal use the full reported denominator.

For this operational NPP$(1,1)$, the endowment $G_r$ is the prior year's reported share, a dimensionless proxy for previously established scale. Its mass outside the common roster stays unallocated. The index and the effective number of matched scores are

$$
\eta_{it}=\frac{r_{i,t-1}}{-\ln r_{it}},\qquad
N_{\eta,t}=\frac{\left(\sum_{i\in M}\eta_{it}\right)^2}{\sum_{i\in M}\eta_{it}^2}.
$$

$M$ contains the individually observed participants in both years. We compare $N_\eta$ with $N_r$ from the same formula using $r$ on exactly the same roster. $N_\eta$ is an additional concentration summary for this study. It is distinct from the individual index. Its units are the number of equal-weight participants producing the same score concentration. It does not count firms. A large participant with high past scale and low current surprisal can dominate this summary.

### Immediate movement and rank coherence

| Panel | Current rank agreement | Different leader | Median $N_r$ | Median $N_\eta$ | Same direction of change |
| --- | ---: | ---: | ---: | ---: | ---: |
| French car brands | 95.9% | 1/11 | 9.40 | 5.94 | 8/9 |
| Handsets | 93.4% | 2/17 | 3.50 | 2.35 | 12/16 |
| Smartphones | 96.3% | 1/10 | 3.73 | 3.42 | 5/9 |
| PCs | 94.5% | 3/28 | 4.16 | 3.55 | 22/26 |
| Aircraft pair | 96.1% | 2/51 | 1.85 | 1.44 | 41/50 |

The movement test keeps the same participants at $t-2,t-1,t$ and compares the signs of the last changes in $N_\eta$ and $N_r$. A rule repeating the preceding change in $N_r$ got 65 of 110 directions right. The index uses current volume and shares information with the contemporaneous benchmark. The comparison describes how each measure responds. It provides no independent validation of market power.

Rank agreement counts correctly ordered pairs of participants. We omit tied targets and give half credit to a tie in the score. Each year has equal weight within its panel. The [movement table](results/movement.csv) uses overlapping observations. In 2003 the aircraft pair illustrates the lag. Airbus delivered 305 units against Boeing's 281, but the ratio still favored the previous leader.

### Does the score improve next year's ranking?

We selected the last third of available consecutive three-year windows in each panel, rounding up. The models have no estimated parameters. We compared pair order at $t+1$ among participants observed at all three dates. The two-year mean uses the same two share observations as the index. This is a retrospective check conditional on continued reporting. Attrition, few late observations and dependence rule out strong conclusions about generalization.

| Panel | Late targets | $\eta_t$ | Current share | Prior share | Two-year mean |
| --- | ---: | ---: | ---: | ---: | ---: |
| French car brands | 3 | 88.3% | 90.8% | 87.9% | 89.8% |
| Handsets | 6 | 86.9% | 89.4% | 83.1% | 87.3% |
| Smartphones | 3 | 88.9% | 94.4% | 88.9% | 88.9% |
| PCs | 9 | 95.9% | 97.8% | 95.9% | 95.9% |
| Aircraft pair | 17 | 82.4% | 88.2% | 76.5% | 82.4% |

Requiring 80% matched coverage in **each** year leaves all three late car windows, two PC windows, the 17 aircraft-pair windows and no mobile-device windows. The last two mobile results therefore cannot establish full-market coherence. Equal $G$ would make the index a strictly increasing function of share. Using an independent measure of capacity or barriers to entry is a stronger next test.

[Forward scores](results/forward.csv) · [Coverage thresholds](results/coverage_tests.csv) · [Accounting exclusions](results/audit.csv)

## Monopoly, duopoly and fragmented competition

The [calibration](results/calibration.csv) contains hypothetical examples, kept separate from observations. With $k>1$ equal participants and equal prior shares, every score equals $1/(k\ln k)$ and $N_\eta=k$. At monopoly $-\ln 1=0$ and a positive endowment gives a divergent individual score. We report the limit $N_\eta=1$ separately. At zero share the score tends to zero for bounded $G_r$.

A balanced pair and a three-firm distribution of $(2/3,1/6,1/6)$ both have HHI 0.5. With prior shares equal to current shares, $N_\eta$ is respectively 2.00 and 1.23. The difference reflects a nonlinear use of the share vector. It does not establish an additional source of information. With the same 85%–15% split, reversing prior strength from 85%–15% to 1%–99% can reverse the index leader.

**Decision.** Report the distribution of scores alongside coverage, concentration bounds and turnover ranks. Firm counts and the score alone cannot identify competitive conduct, imperfect competition or near-perfect competition. That requires evidence about prices, costs, entry, differentiation and substitution. The monopoly example supplies a mathematical boundary only.

## Reproduction

The analysis uses Python 3.12 and its standard library. From this folder supply the normalized private snapshot described in [DATA.md](DATA.md). The program makes no network requests. Results under the chosen output directory replace files with the same names.

```bash
python run.py --input /path/to/industry/observations.csv --output results
```

Alternatively set `NPP_HOME` to the directory containing `industry/observations.csv`. The [source register](sources.csv) identifies the release of every historical table. The audit retains missing closure checks as blanks where the publisher supplied no independent residual.
