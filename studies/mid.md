# E3–E6 | What does a market hierarchy tell us?

The studies separate three questions. Where do turnover shares change? How does resistance change the ranking? Does either observation improve forecasts beyond a market's own history?

| Study | Object measured | Main finding |
| --- | --- | --- |
| [E3 · Testing the proposed dynamics](./E3/) | Changes in local shares and one-step forecasts | The square-root scaling restriction failed at all three Binance layers. |
| [E4 · Locating turnover changes](./E4/) | Divergence between successive seven-observation windows | Most of the change occurred inside categories in both markets. |
| [E5 · Interpreting negentropy](./E5/) | Distance between observed shares and normalized index weights, plus changes in rank | Resistance mattered more over longer horizons in the Binance asset layer. |
| [E6 · Testing direction and prediction](./E6/) | Forecasts of the magnitude of turnover redistribution | No direction or weekly target beat every required benchmark across both evaluation windows. |

## Shared design

Binance uses a fixed formation cohort of 100 assets ranked by June–July 2023 turnover, grouped into seven categories and three blocks. The second tree contains eleven US sector ETFs in three groups. Each tree has its own denominator. A step is a UTC day for Binance and an observed US trading session for the funds. Neither tree measures the entire global market.

At each edge, $r$ is the child's share of its parent's turnover. Surprisal is $s=-\ln r$. The resistance score $G$ measures relative capacity among siblings under a specified set of proxies. For interior shares, the local negentropy index is $\eta=G/s$. Dividing each index by the sum across siblings produces weights suitable for comparing distributions. The choice of capacity and the normalization both affect interpretation.

Where models require fitting, training ends in 2024. The validation window spans January 2025 through June 2026. The July–November 2026 replay uses dates examined in prior research. Forecasts in this guide are historical comparisons. Descriptive estimates can use longer samples. The studies observe turnover and cannot establish that investors switched from one asset to another.

## [E3 · Testing the proposed dynamics](./E3/)

E3 screened all 2,047 nonempty combinations of eleven capacity proxies as an exploratory benchmark. The main tests covered phase relationships, distributional geometry, persistence across horizons and the economic grouping. Holm adjustment covered 37 primary comparisons. Four fee-change dates supplied descriptive event evidence, too few independent shocks for the intended inference.

The square-root proposal predicts an exponent of 0.5 when scaling the size of daily share changes by the preceding $r(1-r)$. Within-node estimates were **1.003 for assets, 1.008 for categories and 0.970 for blocks** on Binance. All three rejected 0.5 after adjustment. Including a term for trade counts preserved those rejections. The result concerns this model of daily fluctuations. The distance formula used to compare distributions remains valid.

On the one-step turnover forecast, the economic tree lowered Binance replay KL loss from 0.03900 to 0.03833 relative to the flat model. It ranked **54th of 201** against 200 size-matched random trees. The ETF tree ranked **189th of 201**. The Binance gain against one comparator provides little evidence that these particular labels are essential.

Evidence tables include **geometry_scaling.csv**, **dynamic_comparisons.csv** and **holm.csv**.

## [E4 · Locating turnover changes](./E4/)

E4 decomposed Jensen–Shannon divergence between adjacent seven-observation mean share distributions. Each parent contributes in proportion to its average mass in the two windows. Its conditional comparison uses the relative masses of that parent in the two windows. The components sum to the total divergence.

| Location of the change | Binance replay | ETF replay |
| --- | ---: | ---: |
| Within categories | 64.35% | 77.27% |
| Between categories within their parent | 25.02% | 22.73% |
| Between blocks | 10.63% | No block layer |

These percentages allocate a statistical distance. They cannot be read as dollars transferred. Adding the location of prior changes and resistance gaps to the aggregate forecast increased replay mean squared error by **16.15% on Binance** and **5.71% for ETFs**. In a separate Binance coverage check, the fixed cohort's median daily share of turnover in the broader panel was 78.66% during the replay.

Evidence tables include **decomposition.csv**, **forecast.csv** and **breadth_periods.csv**.

## [E5 · Interpreting negentropy](./E5/)

E5 asked where the normalized index differed from turnover **on the same date**. The chain rule for KL divergence attributed **72.09%** of the Binance gap and **89.19%** of the ETF gap to differences within categories. E4 instead compares turnover on two successive windows. The percentages answer different questions.

For changes through time, E5 decomposed the symmetric KL distance between normalized index distributions into signed contributions from resistance and surprisal. On Binance's asset layer, resistance accounted for **0.99%** of one-day movement and **10.94%** of movement over 28 days under the main specification. Contributions may offset one another and carry no causal interpretation.

The ranking offers a precise diagnostic. If $r_i>r_j$, the smaller participant overtakes the larger in the index exactly when $G_j/G_i>s_j/s_i$. Across 1,022 Binance category-days, the index displaced the current share leader 56 times. It identified the next leader in **21 of 198** actual leadership changes. None of the five ranking tests cleared all required comparisons.

Evidence tables include **chain_periods.csv**, **attribution.csv** and **rank_summary.csv**.

## [E6 · Testing direction and prediction](./E6/)

E6 tested whether changes in the index at one layer helped predict the next change in participation at an adjacent layer. It compared conditional forecast scores with controls for share and resistance histories and a delayed-index placebo. A separate exercise predicted the average magnitude of daily redistribution over the next seven observations. That outcome has no sign and cannot identify a future winner.

On Binance's asset layer the model using index changes across all layers reduced replay mean squared error by **25.05%** relative to a model using share and resistance summaries from every layer. Against the target layer's own share history, the same model increased error by **22.27%**. Across markets, **zero of six directions and zero of five weekly targets** passed every required comparison in both windows.

Evidence tables include **direction_decisions.csv**, **forecast_comparisons.csv** and **forecast_tests.csv**.

## Implication for later experiments

The decomposition and ranking rules make the hierarchy useful for describing competition under an explicit grouping. Any claim of additional forecast information depends on the benchmark. E5 motivates varying the factors and horizons by layer. E6 motivates retaining a strong share-history benchmark in every subsequent forecast contest.
