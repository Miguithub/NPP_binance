# How the daily NPP studies developed

The early experiments ask three separate questions. Can we reconstruct an asset's share of a larger market? Do the proposed alternatives compete for the same investor budget? Does a score built from the hierarchy improve decisions about future market shares? Each requires a different test.

For a child with activity $V_{k-1}$ and parent total $V_k$, let $r_k=V_{k-1}/V_k$ and $s_k=-\ln r_k$. On a path with positive volumes,

$$
\prod_{k=1}^{p}r_k=\frac{V_0}{V_p},\qquad
\sum_{k=1}^{p}s_k=-\ln\frac{V_0}{V_p}.
$$

Both equalities hold for any consistent partition. The intermediate totals cancel. Retaining the individual edges shows where a change occurred. Whether the chosen branches represent substitutes remains an economic question. In NPP$(p,q)$, $p$ counts enclosing markets and $q$ counts the factors used to form resistance $G$. For $0<r<1$, the original local score is $\eta=G/s$.

## 1. Construct a measurable denominator

The [daily data pipeline](../experiments/market_data/) combines 38 Yahoo Finance and FRED series through 11 notebooks, Parquet files and SQL joins. The [basket comparison](../experiments/market_data/sensitivity.csv) uses the same 1,682 US sessions for three alternative crypto baskets. Expanding the basket from two assets to eight lowered Bitcoin's median share of the outer total from 41.76% to 31.50%. This difference comes from the denominator. It tells us nothing about an investor moving funds.

## 2. Test the proposed hierarchy

The [first daily study](../experiments/multilayer_npp/REPORT.md) separates directional tests of turnover from forecasts of a distribution. Its signed resistance uses taker imbalance. The later E1 and E2 scores use positive capacities normalized among siblings.

| Experiment | What the evidence supports |
| --- | --- |
| [01. Time-series diagnostics](../experiments/multilayer_npp/01_quality/) | Seven crypto series matched 2,289 US sessions. All three differenced log turnover ratios passed the joint stationarity checks. |
| [02. Cross-market displacement](../experiments/multilayer_npp/02_competition/) | All six estimated directions changed sign across periods. |
| [03. One-day forecasts](../experiments/multilayer_npp/results/03_paired.csv) | Across 546 forecasts, the model with signed negentropy cut KL loss by 20.82% against persistence. Loss rose 0.092% against the matched ingredients, with a confidence interval spanning zero. |
| [04. Within Binance](../experiments/multilayer_npp/04_veto/) | None of three pairs showed the required displacement in both directions. |
| [05. US spot BTC approval](../experiments/multilayer_npp/05_event/) | Over 20 sessions the BTC-to-altcoin ratio rose 6.28% even as activity fell in both groups. |
| [06. Alternative trees](../experiments/multilayer_npp/results/06_survival.csv) | None of 315 balanced trees passed the reciprocal displacement screen. This test cannot rule out switching by individual investors. |

## 3. Separate trading, accumulation and access

The [economic substitution study](../experiments/economic_substitution/REPORT.md) tests each proposed mechanism against measurements relevant to that decision.

| Experiment | Main finding |
| --- | --- |
| [01. Financial alternatives](../experiments/economic_substitution/01_markets/) | None of 26 instruments showed negative conditional comovement with crypto trading in both periods. |
| [02. Exchange holidays](../experiments/economic_substitution/02_access/) | On 45 closures, crypto activity averaged 14.82% below matched weekdays. Holidays can affect participation in both markets. |
| [03. Gold accumulation](../experiments/economic_substitution/03_accumulation/) | The association between crypto fund flows and physical gold holdings changed sign between subsamples. |
| [04. Fee waiver](../experiments/economic_substitution/04_routes/) | The USDC and USDT routes moved in three of the four predicted directions around entry and expiry. The joint test failed. |
| [05. Sector flows](../experiments/economic_substitution/05_sector_flows/) | No result survived correction across 175 tests. Real estate had five negative estimates, but the reference interval crossed zero. |
| [06. Wider Binance sample](../experiments/economic_substitution/06_breadth/) | Matching 364–448 active names per pair of dates from 593 series preserved the finding from the smaller crypto basket. |
| [07. Platform access](../experiments/economic_substitution/07_access_sectors/) | After Vanguard expanded access, trading declined in the crypto funds and all 11 sector ETFs. |

## 4. E1 examined measurement and ranking

| Experiment | Main finding |
| --- | --- |
| [01. October 2024](../experiments/npp_e1/01_october/) | The study recovered 41 Binance pairs. Across 31 masked months, the median of the monthly mean absolute errors in BTC share fell from 24.80 percentage points for eight assets to 1.05 with an observed core plus an estimated remainder. |
| [02. Bitcoin's neighboring markets](../experiments/npp_e1/02_assembly/) | Keep trading turnover, investment flows, payment values and yields separate. The [channel study](../experiments/npp_e1/02_assembly/channels/) examines remittances and lending. |
| [03. Resistance](../experiments/npp_e1/03_factors/) | Relative trade count passed the one-level screens in both periods. The selected two-level alternative missed its later criteria. All path identities held. |
| [04. Industry structure](../experiments/npp_e1/04_industries/results/summary.csv) | Across cars, mobile devices, PCs and aircraft, the score tracked the direction of 88 of 110 concentration changes. Current share ranked the following year better in each of five late samples. Aircraft coverage is restricted to Airbus and Boeing. |

## 5. E2 set a prediction threshold in advance

[Validation](../experiments/npp_e2/01_screen/) selected one of 20 candidates. Three levels combined trade count, bilateral balance and observed archive age with equal geometric weights. The [formation ranking](../experiments/npp_e2/taxonomy.csv) lists 371 assets. The first 100 represented 90.91% of measured formation activity.

The [locked decision](../experiments/npp_e2/01_screen/LOCK.md) required a 1% reduction in mean squared error relative to the share benchmark and a win against a randomized tree. Over [146 forecast dates](../experiments/npp_e2/02_holdout/results/locked_result.csv) in July–November 2026 the model gained 0.926% against the benchmark and 0.821% against the random tree. It missed the first threshold. Subsequent reuse of those dates counts as retrospective analysis.

In a [separate BTC test](../experiments/npp_e2/03_beta/results/metrics.csv), the neural network using two estimated slopes had 4.29% higher error than the share benchmark. In a [pool of tokenized securities and gold](../experiments/npp_e2/04_securities/), the index and volume leaders differed on 37 of 145 eligible dates. A change of leader establishes a different descriptive ordering. It does not establish where investor funds came from.

## Check the evidence

Run the following commands from the repository root to audit published results without downloading original market observations.

~~~bash
python experiments/verify.py
python experiments/npp_e1/verify.py
python experiments/npp_e2/verify.py
~~~

The [intraday study](intraday.md) concerns ten-minute distributions. The daily experiments above use different targets, time windows and benchmarks. Compare improvements within each experiment. Rebuilding the exact historical estimates requires the corresponding source vintages, including the private exchange archives described in each study.
