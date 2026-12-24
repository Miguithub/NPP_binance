# Three layers for studying crypto markets

*English edition of the NPP markets research note · Data through 19 December 2026*

[Data pipeline](../experiments/market_data/) · [Run all markets](../experiments/market_data/00_all.ipynb) · [Source catalog](../experiments/market_data/coverage.csv) · [Basket comparisons](../experiments/market_data/sensitivity.csv)

## 1. Research design

How much of observed trading activity belongs to Bitcoin? How much belongs to crypto? What changes when debt markets enter the calculation? Each question needs its own denominator.

| Volume | Components | Economic interpretation |
| --- | --- | --- |
| $V_1$ | BTC and LTC from 2014, with separate seven- and eight-asset baskets when longer histories become available | Sum daily reported USD volume across the selected crypto assets. Keep the original series intact. |
| $V_2$ | $V_1$ plus seven funds | SPY, EFA and EEM represent equities. GLD captures the store-of-value comparison. DBE, DBB and DBA cover energy, industrial metals and agriculture. These are candidate alternatives. |
| $V_3$ | $V_2$ plus five debt funds | BIL, IEF and TLT cover different Treasury maturities. LQD and HYG add corporate credit of different quality. This layer measures the preceding block's weight once debt trading is included. |

Let $V_0$ denote BTC activity. Each parent sums its components over the same window.

$$
q_1=\frac{V_0}{V_1},\qquad q_2=\frac{V_1}{V_2},\qquad q_3=\frac{V_2}{V_3},\qquad
V_0=V_3q_3q_2q_1.
$$

Crypto's share of the root is $q_2q_3$. For positive shares, cumulative surprisal in nats is

$$
-\ln(V_0/V_3)=-\ln q_1-\ln q_2-\ln q_3.
$$

The product recovers the observed amount by construction. To study substitution, examine relative changes using lagged information and test the responses of the two alternatives separately.

A branch's surprisal is $I=-\ln q$. A parent's entropy is $H=-\sum_i p_i\ln p_i$ across its immediate children. The manuscript defines the negentropy index as $\eta=g_r/I$. Yahoo Finance does not observe the relative capital gradient $g_r$. This first study therefore reports shares, surprisal and entropy, leaving the choice of a resistance measure open.

### Why keep macro liquidity outside the tree?

M2 and the Federal Reserve's balance sheet are stocks. Dividing daily trading activity by a stock gives a turnover rate that can exceed one. These series provide information on funding conditions.

## 2. Evidence and measurement

Across the same **1,682 US sessions**, expanding the basket from two to eight assets lowers the median BTC share **within crypto** by 41.40 percentage points. BTC activity is identical in both calculations.

| Fixed basket | BTC within crypto, $V_0/V_1$ | Crypto within the second layer, $V_1/V_2$ | Crypto within the root, $V_1/V_3$ |
| --- | ---: | ---: | ---: |
| 2 assets · BTC and LTC | 98.18% | 48.35% | 42.98% |
| 7 assets · add ETH, XRP, DOGE, BNB and ADA | 59.19% | 61.06% | 55.37% |
| 8 assets · add SOL | 56.78% | 61.91% | 56.61% |

Each column gives the median of daily ratios from 13 April 2020 through 18 December 2026. Every basket retains its constituents across the comparison. The estimates describe this selected sample. **BTC's share of the root** is a separate quantity. Its median fell from 41.76% to 31.50%, a decline of 10.26 percentage points. Compute products before taking medians.

### Building a continuous panel

- **Calendar.** The sample spans 6,197 calendar days from 1 January 2010. The funds traded on 4,267 sessions. On confirmed closures the panel flags the date and assigns zero traded value to funds. Prices remain unfilled.
- **Continuous crypto trading.** The first basket covers 4,477 days from 17 September 2014. The larger baskets begin on 9 November 2017 and 10 April 2020. Each row matches a UTC crypto date to the local New York session date. Their closing times differ.
- **Comparison.** Use shared sessions to compare individual trading days. For weekend coverage, sum seven complete calendar days before computing shares. Consecutive windows overlap.

### Which quantities can enter the totals?

Yahoo reports crypto volume in USD. A pair of selected assets can contribute to both totals, so the sum measures gross reported activity. For each fund, estimate the traded amount as the unadjusted close times shares traded. The actual average execution price can differ from the close.

USDT, USDC, IBIT and ETHA show secondary trading. They do not measure net issuance or fund flows. UUP and EUR/USD supply currency context. Keep ES and NQ futures contract counts separate. Nineteen records lack a reported quantity. The ten FRED series retain their original frequencies.

The time field is a unique date within each series file. The English pipeline uses the field *weekday* for the day of the week. Historical forecasts must respect closing times and publication delays. The macro series reflect the vintage available at collection and can include revisions.

## Sources

M. A. Arnold Barroso, *Negentropy Index and Nested Proportionality Principle*, supplied manuscript, pp. 12, 15, 18 and 20–22, equations 2–4, 7–8 and 10–16. This note adapts those definitions to listed instruments. Calculations use the archived data vintage. The catalog records the source and observation dates for each series.

[Yahoo Finance](https://finance.yahoo.com/quote/BTC-USD/history/) · [CoinMarketCap methodology](https://support.coinmarketcap.com/hc/en-us/articles/360034116491-Market-Data) · [NYSE calendar](https://www.nyse.com/markets/hours-calendars) · [Federal Reserve H.4.1](https://www.federalreserve.gov/releases/h41/) · [Chicago Fed NFCI](https://fred.stlouisfed.org/series/NFCI) · [Cboe VIX via FRED](https://fred.stlouisfed.org/series/VIXCLS)
