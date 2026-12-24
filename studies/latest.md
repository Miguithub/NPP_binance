# When does resistance matter?

[E7 · Layers and horizons](./E7/) measures how the negentropy index changes within a group of competitors. [E8 · Forecasting](./E8/) tests whether that information helps predict changes in turnover share. The distinction matters. A factor can reorder competitors today even if it adds little to a forecast of next week's shares.

## Shared definitions and data

At each edge, let $r$ denote a child's share of its parent's observed turnover. Its surprisal is $s=-\ln r$. A leaf's capacity combines four factors measured over the previous 28 observations.

$$
A=Q^{0.30}P^{0.06}M^{0.47}D^{0.17}
$$

$Q$ measures the breadth of active dollar quote routes. $P$ is inverse return volatility with a small denominator adjustment. $M$ measures gross price momentum. $D=1/\sqrt{1.05-\rho^2}$ measures coupling to BTC or SPY returns. Sector funds omit $Q$ and divide the remaining exponents by 0.70. Each higher node uses the mean capacity of its eligible descendant leaves. Normalizing capacities among siblings gives $G_i=A_i/\sum_j A_j$.

The Binance tree starts with the 100 assets selected by June–July 2023 turnover, grouped into seven categories under three blocks. The second tree contains 11 US sector ETFs under three groups. A step is one UTC day on Binance and one trading session for funds. Each tree has its own denominator. These are observed trading universes with coverage and classification limits.

## E7 · Does the contribution of G depend on the layer or horizon?

The original negentropy score is $\eta_i=G_i/s_i$. Convert it to weights $\pi_i=\eta_i/\sum_j\eta_j$ within each parent. Between two dates the following identity splits the Jeffreys divergence of those weights into signed contributions from resistance and surprisal.

$$
J=\sum_i\Delta\pi_i\,\Delta\ln\pi_i
=\underbrace{\sum_i\Delta\pi_i\,\Delta\ln A_i}_{C_G}
+\underbrace{\sum_i\Delta\pi_i\,\Delta\ln(1/s_i)}_{C_s}
$$

For each comparison, at least two children must be active at both endpoints and jointly represent at least 90% of parent turnover at each endpoint. The results below divide total $C_G$ by total $J$ across eligible comparisons. Contributions can offset each other. These percentages describe index movement. They cannot establish how much money changed hands or how well the index forecasts future shares.

| Children compared within each parent | 28-step resistance contribution |
| --- | ---: |
| Binance assets within categories | 13.60% |
| Binance categories within blocks | 1.50% |
| Binance blocks within Binance | 4.39% |
| Sector funds within groups | 4.34% |
| Sector groups within the ETF panel | 3.32% |

Momentum alone contributed 15.65% of the pooled 28-day movement at the Binance asset layer. Other terms partially offset it. A factor's measured contribution also reflects its assigned exponent.

**A change in the index can leave the leader in place.** With final turnover shares held fixed, updating $G$ over 28 days changed the top-ranked asset in 12 of 1,190 base-network comparisons and 195 of 1,176 games, media and consumer-tool comparisons. The first group had a larger resistance contribution overall. Its leader typically had a wider margin.

**The measurement window matters.** Resistance contributed more at 28 steps than at one step in all five layer comparisons after Holm adjustment. In a separate sensitivity analysis, estimated contributions at the asset layer peaked at a gap matching the rolling window for each of 7, 14, 28, 56 and 84 steps in both markets. The evidence gives little reason to treat 28 days as a fixed economic cycle.

Read the [E7 study](./E7/) alongside the tables named **attribution_layers.csv**, **vee_profiles.csv**, **horizon_tests.csv** and **memory_grid.csv**. The pooled estimates and the sensitivity grid use different eligibility rules.

## E8 · Can an NPP formula improve a seven-step share forecast?

For each asset, the target is the log change from its trailing seven-step mean share of the entire tree to its next seven-step mean share. Each mean has a floor of $10^{-8}$. The target measures participation in trading activity. It gives no estimate of investment returns.

Each market has 21 specifications. A ridge model receives 28 observations of root-share features, local shares and one of ten transformations at every layer. Controls include a ridge model using root-share history alone. A dense network and an LSTM can each learn from shares alone, shares with $G$, or shares with the separate factors. The networks impose no NPP formula. Each of the 12 network configurations averages three randomly initialized fits.

| ID | Local transformation | ID | Local transformation |
| --- | --- | --- | --- |
| F01 | $s^G$ | F06 | $\exp(-Gs)$ |
| F02 | $s^{-G}$ | F07 | $r/(1+Gs)$ |
| F03 | $G/s$ | F08 | $rG$ |
| F04 | $G/(1+s)$ | F09 | $Gs$ |
| F05 | $G/(G+s)$ | F10 | $\exp[-\tfrac12\ln^2(G/r)]$ |

Training ends in 2024. Validation from January 2025 through June 2026 selects the specification within each family. The July–November 2026 replay includes 11,247 Binance forecasts on 146 dates and 1,089 fund forecasts on 99 dates. Lower mean squared error is better. Each date has equal weight.

| Validation-selected family member | Binance replay | US sector ETF replay |
| --- | ---: | ---: |
| Root-share history | **0.314756** | 0.020141 |
| Formula with share controls | F10 · 0.317249 | **F09 · 0.020090** |
| Dense network | 0.340797 | 0.021082 |
| LSTM | 0.354085 | 0.021676 |

On Binance the selected F10 model reduced error by 6.91% against the dense network and 10.40% against the LSTM. Holm-adjusted p-values were 0.0025 and 0.0175. Its error was 0.79% higher than that of root-share history alone. On sector funds F09's 0.25% advantage over root-share history was uncertain, as were both comparisons against the networks after adjustment. The LSTM using separate factors had the lowest ETF error in hindsight. Validation had chosen a different LSTM.

**What did the formulas contribute on their own?** In the exploratory follow-up, each model received only the history of one score at every layer. All ten trailed root-share history in both markets. F01 reduced error relative to F02 by 2.99% on Binance and 4.45% on ETFs, with the ETF interval spanning zero. The two powers produce opposite rankings. Taking logs makes their features exact negatives, so an unrestricted ridge model gives identical forecasts on either log representation.

Read the [E8 study](./E8/) alongside the market-specific **selection**, **scores** and **comparisons** tables and the separate **formula_contrasts.csv**. The replay period had appeared in earlier studies. A previously unseen period would be needed to test generalization prospectively. Neither study identifies individual substitution decisions or a causal mechanism.
