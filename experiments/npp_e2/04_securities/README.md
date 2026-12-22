# Gold and tokenized US securities on Binance

[PDF brief](04_securities.pdf) · [Notebook](04_securities.ipynb) · [Study guide](../README.md)

**One listing changes the answer.** From 11 to 30 June 2026, bStock certificates accounted for **72.42%** of measured activity in the combined PAXG and bStock pool. Excluding the SpaceX certificate, SPCXB, takes that share to **42.35%**. SPCXB alone represented 72.02% of the certificate total. These figures describe the launch period. They cannot establish that an investor sold gold to buy a stock certificate.

## What the panel measures

Use one selected spot pair per base asset in the daily E1 archive. Activity $y$ equals base volume times closing price in USDT equivalents. For each day, $V$ sums observed, active, positive-activity rows with positive quote turnover across the covered venue panel. It includes crypto assets outside the comparison. The pool $P$ sums PAXG, the 13 individual-stock certificates and two ETF certificates, EWYB and QQQB, once listed. The group has six to sixteen active members. We matched explicit tickers to listing notices and kept the full original ticker set, including Unicode labels, in the venue denominator.

The pool measures 0.959% of aggregate panel activity over these dates. The panel omits additional quote routes and other venues. The trading proxy gives neither cash inflows nor holdings. The certificates provide exposure through the issuer and confer no direct ownership of the underlying shares. The ETF and stock labels describe the underlying instrument.

For the two-level descriptive path, each active instrument is a direct child of the pool, which sits inside the venue alongside the remaining activity. Gold is never treated as a one-member parent. On each UTC day,

$$
r_{i1}=\frac{y_i}{P},\qquad r_2=\frac{P}{V},\qquad
s_{ik}=-\ln r_{ik},\qquad r_{i1}r_2=\frac{y_i}{V}.
$$

The maximum absolute reconstruction discrepancy over 176 positive asset-days was $1.73\times10^{-18}$. The common outer edge gives every member the same second-layer surprisal on a given date. The descriptive pool is a separate candidate market and leaves the predictive classification unchanged.

## Sensitivity to membership

| Certificate roster paired with PAXG | Dates in June | Pooled certificate share | Median daily share | Days above PAXG |
| --- | --- | ---: | ---: | ---: |
| All certificates as listed | 11–30 | 72.42% | 71.83% | 17 of 20 |
| Without the two ETFs | 11–30 | 72.36% | 71.65% | 17 of 20 |
| Without SPCXB | 11–30 | 42.35% | 41.90% | 7 of 20 |
| First six certificates, fixed roster | 13–30 | 74.27% | 71.28% | 16 of 18 |
| First five, fixed roster excluding SPCXB | 13–30 | 42.37% | 42.40% | 6 of 18 |

Each pooled share divides total certificate activity by that activity plus PAXG over the same window. The first row covers 722.53 million USDT equivalents in certificates and 275.17 million in PAXG. The fixed-roster comparisons start after the first six certificates have had their partial launch days. The first five are CRCLB, MUB, NVDAB, SNDKB and TSLAB. Dropping one instrument changes the denominator, so this comparison measures sensitivity to composition.

## Why there is no June resistance ranking

For candidate NPP$(2,2)$, let $C$ sum the prior 28 days of trades, $B=2\min(U,D)/(U+D)$ with $U,D$ the prior 28 days of buyer- and seller-initiated quote activity, and $G_i=\sqrt{C_iB_i}/\sum_j\sqrt{C_jB_j}$ within each sibling set. No certificate had 28 prior observed days by 30 June. PAXG had valid inputs on all 20 dates. Its median prior trade count was 1,220,955 and its median balance was 0.9766. Normalizing the single mature member would assign it all resistance. We therefore report the observed shares, surprisal and raw PAXG inputs and leave the joint $G$ and $\eta=G/s$ ranking unestimated.

All June certificate observations fell under a zero-maker-fee promotion. A separate trading competition ran from 12 June at 06:00 UTC to 18 June at 12:00 UTC. Among the first six certificates, the pooled share was 71.52% on the five full contest days and 74.55% on 19–30 June. Launch age, rewards and calendar effects overlap. There is no untreated certificate period in this sample from which to identify the fee effect.

## The same cohort from July through November

Keep the 15 June certificates and PAXG in the comparison pool. Later listings contribute to the rest of the covered venue. The certificate share of this pool rose to **89.33%** over the 153-day extension. Removing SPCXB reduces it to 87.17%. The difference from June describes distinct launch and post-launch windows. It cannot isolate a fee effect or a transfer of wealth.

The first day with five mature pool members was 9 July. On 145 qualifying dates the NPP(2,2) path used pooled C and B at each child, with resistance normalized among eligible siblings and shares based on all measured activity. All 16 members qualified on 126 days. There were 2,176 scored asset-days. The shared outer edge leaves the within-pool ranking unchanged.

**The activity leader differed from the index leader on 37 of 145 scored dates** when comparing eligible names. SNDKB led the daily share ranking 58 times and the index ranking 77 times. PAXG led 12 times by share and once by the index. The comparison illustrates how recent trade intensity and balance change a current ranking. Neither leaderboard establishes substitution or market power.

[Extension code](extension.py) · [Coverage](results/extension_daily.csv) · [Upper nodes](results/extension_nodes.csv) · [Instrument paths](results/extension_paths.csv)

## Reproduction and sources

The [analysis function](descriptive.py) takes the E2 daily panel and writes [daily exposures](results/daily.csv), [instrument coverage](results/instruments.csv), [conditional paths](results/paths.csv) and [membership comparisons](results/comparisons.csv). Running it uses only the local E1 measurements. The dated notices below supply instrument labels and promotional context.

- [Paxos gold backing](https://www.paxos.com/assets/paxg)
- [Binance, 11 June, first five stock certificates](https://www.binance.com/en/support/announcement/detail/5646e3f9ea6b4c989cb76aa18bd99245)
- [Binance, 12 June, SPCXB](https://www.binance.com/en/support/announcement/detail/191cb96109f24c5c85362631a55a45d3)
- [Binance, 23 June, four more instruments including EWYB](https://www.binance.com/en/support/announcement/detail/d1343e10bc2648cd8302c83a5b1223a9)
- [Binance, 30 June, five more instruments including QQQB](https://www.binance.com/en/support/announcement/detail/03b264b679a646119d1a2415b9097bd6)
- [Binance, June trading competition](https://www.binance.com/en/support/announcement/detail/aeac1e4214324ba886e698a422e02179)
- [Binance, December extension of zero maker fees through 31 December 2026](https://www.binance.com/en/square/post/393847652421445)
