# 02 · One locked forecast test, July–November 2026

[PDF brief](02_holdout.pdf)

[Notebook](02_holdout.ipynb) · [Decision recorded before scoring](https://github.com/Miguithub/NPP_binance/commit/c39699a3ea21dfc739f69b0100a203c4c623b774) · [Study guide](../README.md)

**The locked model missed the 1% improvement requirement.** M2 lowered mean squared error by 0.925735% against the market-share model and by 0.821398% against the randomized tree. The first improvement fell 0.074265 percentage points short. The rule required both conditions. We retain the result as a failed predictive test of this specification. The nested identity and the descriptive ranking are separate claims.

## Test result

Fit once on 446 training dates ending at the 24 December 2024 origin. Validation selected NPP(3,3) with C, B and A. Keep the original coefficients and standardization. Evaluate the change in log mean share over two adjacent seven-day windows on 146 consecutive origins from 1 July to 23 November 2026. The final outcome uses 30 November. All five models use identical rows and equal day weights.

| Model | Test MSE | Role |
| --- | ---: | --- |
| M0 | 0.399399 | Flat share history |
| M1 | 0.400850 | M0 with separate log surprisals |
| **M2** | **0.395702** | M0 with local log negentropy |
| M3 | 0.396814 | M0 with free coefficients for log resistance and log surprisal |
| Placebo | 0.398979 | M2 on a single randomized tree |

The local ratios performed slightly better than the unrestricted components in this test. The data cannot separate a useful coefficient restriction from sampling variation. At a given parent, siblings inherit identical scores on shared higher edges. Forcing all surprises into one sum would recover only the flat share.

**Sampling uncertainty.** A paired circular block bootstrap resamples whole dates in 14-day blocks, using 4,999 draws and seed 20261222. The 95% percentile interval for the MSE improvement against M0 is −0.117% to +2.094%. Against the shuffled tree it is +0.007% to +1.707%. These intervals condition on the selected tree, the fitted parameters and one placebo draw. The 146 overlapping horizons contain roughly 21 weeks. Gains across weekday sequences range from 0.440% to 1.128%. The sequences share information with each other.

**Compact index.** The average daily rank correlation of the untrained gap with future share growth was 0.0344. Reversion to the 28-day average gave 0.3000. The gap is the percentile rank of the geometric mean of local scores minus the percentile rank of the current venue share. The reversion measure is the log ratio of the 28-day and seven-day share means, $\ln(\bar r_{28}/\bar r_7)$.

[Locked outcome](results/locked_result.csv) · [Daily losses](results/daily.csv) · [Block intervals](results/blocks.csv) · [Weekday sequences](results/weekday.csv)

## Market coverage and eligibility

The extension has 153 UTC dates, with 441 to 532 active base assets per date. The fixed top 100 represented a median 77.42% of measured activity across forecast origins. The full set of assets with the required history represented a median 99.14%. Both trees retained at least six eligible assets per category. Between 76 and 78 of the original 100 entered each daily forecast. The 11,245 evaluated rows exclude two full exits with undefined log growth. This survivor condition limits the interpretation of the rank comparison.

We used a fixed June catalog and a later public spot symbol register. Candidate routes include June listings, currently trading symbols and symbols absent from the older register. A previously inactive route that reopened and closed within the gap could escape this rule. Fetch the preferred route first and check alternatives when it covers fewer than 153 dates. Use the first usable pair under the historical USDT, USDC, FDUSD, BUSD, TUSD, BTC, ETH, BNB and alphabetical priority. All selected July–November observations used USDT. The denominator is a one-route-per-base activity proxy. Missing routes, ticker changes and unreported transactions may affect it.

The cache contains 654 candle responses. Of these, 573 returned observations, with 77,555 candles before route selection. Twenty-eight series have a shorter final UTC candle. Actual traded amounts enter unchanged. The notebook tests OHLC, nonnegative volumes, trading counts, unique UTC days and closing times. All thirty November BTC candles agree with the [monthly spot ZIP](https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1d/BTCUSDT-1d-2026-11.zip) and its [checksum](https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1d/BTCUSDT-1d-2026-11.zip.CHECKSUM). The extension establishes monthly market presence for eligibility. Only the pre-July archive provides the broader Q measure. No Q model was screened again.

[Daily calendar](results/calendar.csv) · [Membership checks](results/eligibility.csv) · [Response hashes](results/receipts.csv) · [Data collection](direct.py) · [Verification and scoring](test_protocol.py) · [Binance candle definitions](https://developers.binance.com/en/docs/catalog/core-trading-spot-trading/api/rest-api/market)
