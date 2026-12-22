# E2 · Specification locked before test scoring

On 22 December 2026 the team selected **NPP(3,3) with C, B and A** by minimum validation M2 mean squared error. The 20 validation results are in [validation.csv](results/validation.csv). Public candle collection and checks of data availability had started. No July–November loss or ranking comparison had been calculated at the time of selection.

- Keep the original 2023 top 100, nested tree and single placebo permutation with NumPy seed 20261222. Train through the 24 December 2024 origin. No refitting on validation or on the test.
- Test only this specification from 1 July through 23 November 2026 inclusive. The last target ends on 30 November. Retain equal weights across UTC dates and across eligible assets within each date. A complete calendar has 146 origins. Report coverage losses, including exits with no positive next-week mean.
- For a pass, M2 must reduce daily mean squared error by **at least 1% relative to M0** and beat the randomized-tree M2. No additional statistical significance requirement. Report seven nonoverlapping weekday sequences and a paired 14-day moving-block interval as diagnostics. The weekday sequences overlap each other.
- Keep M1, M3 and the untrained rank-gap comparison diagnostic. The neural network and time-series system are separate validation studies. The descriptive pool never enters model selection.
- June is the last original panel month. Append spot candles using the same single-pair priority per base. Audit the extension independently. Positive monthly pair presence suffices after June because Q is only an eligibility flag in the selected model. Do not use this restricted catalog to rerank the Q candidates.
- A replication may recompute the same locked result. Further candidate searches require a new test period. This retrospective lock records the decision before scoring. It does not constitute independent prospective preregistration.
