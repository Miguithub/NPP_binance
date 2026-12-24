# Research guide

The Nested Proportionality Principle (NPP) represents each market participant as a path through a hierarchy of measured volumes. The experiments ask how much of the observed movement takes place among close peers, how resistance changes the ranking and whether the extra structure improves a forecast.

## How to read the evidence

For a path of strictly positive nested volumes $V_0,\ldots,V_p$, let $r_k=V_{k-1}/V_k$ and $s_k=-\ln r_k$. With consistent parent totals,

$$
\prod_{k=1}^{p} r_k=V_0/V_p,\qquad \sum_{k=1}^{p} s_k=-\ln(V_0/V_p).
$$

Both equalities hold for every admissible tree. The intermediate shares retain the location of a change. Summing their surprisals discards that location. A singleton parent has zero surprisal and requires separate handling.

In the later studies, node capacity combines $q$ positive factors through $C_i=\prod_{j=1}^{q}x_{ij}^{w_j}$. Dividing by the sum of sibling capacities yields $G_i$. For $0<r_i<1$, the original local index is $\eta_i=G_i/(-\ln r_i)$. Normalize these scores within their parent before treating them as a distribution. The early signed-flow index uses a different numerator. Its estimates should be read under that study's own definitions.

## Reading order

| Question | Study | Evidence |
| --- | --- | --- |
| How was the market denominator built? | [Three layers](../docs/three-layers.md) | [Data notebooks](../experiments/market_data/) |
| Can a forecast improve on the share baseline? | [First daily study](../docs/translations/daily-hierarchy.md) | [Six experiments](../experiments/multilayer_npp/) |
| Are the markets economic substitutes? | [Economic substitution](../docs/translations/economic-substitution.md) | [Seven experiments](../experiments/economic_substitution/) |
| Can we measure and rank competition? | [E1](../experiments/npp_e1/) | [Measurement, industry panels and follow-up](../docs/early.md) |
| Did the locked forecast pass its threshold? | [E2](../experiments/npp_e2/) | [Holdout results](../experiments/npp_e2/02_holdout/) |
| Which restrictions were proposed? | [Original December 23 study](../docs/original-layer-study.md) | Factor search, scaling, phases and free functional forms |
| Testing the NPP layer by layer | [E3](E3/) | [Report](E3/E3_Research_Report.pdf) · [Executed notebook](E3/E3_Run_All.ipynb) |
| Where turnover changes occur | [E4](E4/) | [Report](E4/E4_Research_Report.pdf) · [Executed notebook](E4/E4_Run_All.ipynb) |
| What the negentropy index changes | [E5](E5/) | [Report](E5/E5_Research_Report.pdf) · [Executed notebook](E5/E5_Run_All.ipynb) |
| Can one layer predict another? | [E6](E6/) | [Report](E6/E6_Research_Report.pdf) · [Executed notebook](E6/E6_Run_All.ipynb) |
| Resistance across layers and horizons | [E7](E7/) | [Report](E7/E7_Research_Report.pdf) · [Executed notebook](E7/E7_Run_All.ipynb) |
| Ten functional forms versus neural networks | [E8](E8/) | [Report](E8/E8_Research_Report.pdf) · [Executed notebook](E8/E8_Run_All.ipynb) |
| Can a fitted score replace share history? | [E8 follow-up](E8/E8_Formula_Only.ipynb) | [Score-only results](latest.md) |

## Compare results without mixing targets

- [Daily data through E2](../docs/early.md) distinguishes turnover, flows and holdings. The [one-page summary](../docs/NPP_One_Page.pdf) and [eight-page review](../docs/NPP_Research_Report.pdf) cover that earlier stage.
- [E3–E6](mid.md) separates restrictions on a tree from the location of change and predictive direction.
- [E7–E8](latest.md) distinguishes sensitivity to horizon from the ability to improve on share history.
- [Intraday evidence](../docs/history/) has a separate sampling frequency and forecasting task.

Training generally ends in December 2024 for the later daily studies. Validation spans January 2025 to June 2026. July through November 2026 was the original E2 holdout. Reusing that period in later work makes it a historical replay. Findings from that reuse need prospective confirmation. Each study documents any exceptions.

The crypto tree measures Binance spot turnover in the specified universe. The second tree measures trading in eleven US sector funds. The trees have separate denominators. Reported concentration, turnover and predictive associations cannot identify substitution by individual investors.
