# E2 · Formation sample and sibling groups

The hierarchy is a research classification. It assigns each ticker a single primary use to keep children disjoint. A shared label represents a proposed comparison set. It does not establish economic substitution.

## Formation

Use 1 June through 31 July 2023 UTC and exclude the USDT self-reference. For each symbol, sum the panel's positive `y` over days marked observed and actively traded with finite positive quote turnover. Sort by descending sum and break ties alphabetically. All 371 symbols with positive mass appear in taxonomy.csv (private archive). The top 100 held 90.9059% of measured activity in those 61 days. Three of the 100 had shorter histories, so a full lag requirement can delay their first usable observation. Start modeling on 1 August 2023 or later.

The assignment was designed retrospectively from formation tickers and their economic roles. Category membership was fixed before checking subsequent membership counts. This is a historical simulation. There is no independent archive of classifications made in 2023. The code uses [ticker strings](taxonomy.py), so token migrations, ticker reuse and changes of economic function can weaken this design.

## Classification choices

| Block | Category | Names at formation | Interpretation |
| --- | --- | ---: | --- |
| Money | Transferable coins | 9 | Store-of-value, peer-to-peer and community coins, including speculative tokens with weak payment usage. |
| Money | Settlement and payment rails | 11 | Fiat, current or former pegged units and settlement or payments projects. USTC is a former peg. |
| Infrastructure | Base networks | 23 | Native network and execution assets. BNB follows its chain role. |
| Infrastructure | Scaling and interoperability | 8 | Scaling networks and multi-chain ecosystems. |
| Infrastructure | Data, computation and identity | 15 | Storage, compute, oracles, indexing and identity tools. |
| Applications | Financial services | 18 | Trading, borrowing, staking, derivatives and exchange tokens. A legacy token such as FTT does not establish an operating service. |
| Applications | Games, media and consumer tools | 16 | Game economies, community and content, education and user-facing tools. |
| Other | Other 101–200 | 100 | Next hundred by prior activity, retained for accounting. |
| Other | Other remainder | 171 | All other names, including future arrivals upon eligibility. |

An asset belongs to one category and one block. The two-level path is asset → category → covered Binance venue. The three-level path inserts the block between the category and the venue. Two residual categories keep the parent of unclassified assets from having a single child at depth three. Their split has no economic interpretation. All eligible residual assets contribute to the denominator. The forecast comparison should focus on the frozen 100. PAXG ranks 176 and can be followed separately in the descriptive analysis.

## Support and placebo

Audit every date before using an outcome. Require at least five eligible assets per category and at least two positive children per internal split, including the root. If a date fails, exclude it from every compared specification, report the loss and leave the taxonomy intact. Never use future availability to change a classification. Keep the same asset-date support for each model comparison. A useful placebo freezes a single seeded shuffle of the 100 category labels and retains the original nesting and residual membership. Recheck the minimum sibling count after applying the date's eligibility filter.

`validate_taxonomy(panel_path)` reproduces the formation table and raises an error if the top hundred or the next hundred change. `taxonomy(assets)` returns the four columns `asset`, `category`, `block` and `top100` in the supplied order. For a daily panel, sort UTC dates before computing any lags.
