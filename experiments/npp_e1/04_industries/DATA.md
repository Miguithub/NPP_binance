# Source reconstruction and measurement limits

[Study](README.md) · [Pinned source register](sources.csv) · [Accounting checks](results/audit.csv)

The analysis starts from a compact private CSV of numeric facts transcribed from public annual tables. It works offline. The [source register](sources.csv) pins 16 individual table pages, including 13 French annual releases. Those tables are secondary compilations. The endpoint cross-checks below cover a small subset of the numbers.

## File contract

The default location is `NPP_HOME/industry/observations.csv`. A command-line `--input` path overrides it. Use UTF-8, a comma separator, decimal points, no thousands separators, and the following header.

```csv
market,year,label,value,total,reported_other
```

A row represents one named participant in one calendar year. The market-year-label key must be unique after alias normalization. Repeat the full reported denominator and any source-published residual on every row of that market-year. Keep the residual blank for cars and the aircraft pair, which have no independent residual in this extraction. Use the same units across the last three fields.

| Market key | Reported numerator | Denominator | Rows before audit |
| --- | --- | --- | ---: |
| `aircraft` | Deliveries per producer | Deliveries of the two producers together | 104 |
| `cars` | New passenger cars by brand | Total new passenger cars in France | 260 |
| `handsets` | Worldwide phones by vendor | Worldwide phone units in the annual list | 124 |
| `smartphones` | Worldwide smartphones by vendor | Worldwide smartphone units in the annual list | 55 |
| `pc` | Worldwide unit share in percent | 100 | 160 |

The reference input contains 703 records. SHA-256 for the exact CSV bytes is `ddc049efa880286bb8cce892760a8bf315f1dc9aee5608630b7b11f182a03138`. Row order or a different newline convention changes the hash. Check the audit counts as well.

## How to rebuild the input manually

1. **Aircraft.** In [Competition between Airbus and Boeing](https://en.wikipedia.org/w/index.php?title=Competition_between_Airbus_and_Boeing&oldid=1390601010), use the annual table under orders and deliveries. Read the total deliveries columns on each side of the year for 1974–2025. Exclude orders, model-level subtotals and the incomplete 2026 period. Label rows Boeing and Airbus. The source incorporates legacy programs around changes of ownership. The two-firm denominator excludes other producers. The 2025 values agree with the manufacturers' releases of [793 Airbus aircraft](https://www.airbus.com/sites/default/files/2026-01/airbus-reports-793-commercial-aircraft-deliveries-in-2025-12012026.pdf) and [600 Boeing aircraft](https://investors.boeing.com/investors/news/press-release-details/2026/Boeing-Announces-Fourth-Quarter-Deliveries/default.aspx).
2. **Cars.** Open the French annual entries in [sources.csv](sources.csv). For 2004–09 and 2018–23 use the current-year brand sales column. For 2017 take the previous-year column of the 2018 table, which reports more brands than the short 2017 table. Use the market total from the 2017 page for that year. For each year sort the available individual brands by vehicles sold, keep the largest 20 and use the national new passenger-car total in the article or its monthly table. Exclude totals, groups, other categories and model rankings. Recompute shares from counts. The 2023 Renault count agrees with the [CCFA registration table](https://ccfa.fr/wp-content/uploads/2024/07/CCFA-2024-FR-90.pdf). The roster for 2017 is conditional on disclosure in 2018. Missing 2010–16 observations stay missing.
3. **Phones.** In [List of best-selling mobile phones](https://en.wikipedia.org/w/index.php?title=List_of_best-selling_mobile_phones&oldid=1389894972), select the detailed year-by-year lists under annual sales by manufacturer. Retain every named line before the source's Others and Total entries. Convert millions or billions to units rounded to the nearest integer. Use `handsets` through 2014 and `smartphones` from 2015. Do not join these panels across the definition change. For the malformed 2017 Huawei, 2018 Oppo and 2018 total entries, use the same article's manufacturer overview cells of 150,534,300, 118,837,500 and 1,555,267,000 units. Vendor-level sales and shipments can reflect different reporting conventions across releases.
4. **PCs.** Use [Market share of personal computer vendors](https://en.wikipedia.org/w/index.php?title=Market_share_of_personal_computer_vendors&oldid=1375411339). Transcribe ranked **unit share** percentages and Others by year for 1994–2024. Exclude revenue shares, incomplete 1993 breakdowns and narrative corrections. Named shares are reported for five vendors through 2019 and six from 2020. Retain the 2020 row in the input so that the audit exposes its 105.1% accounting total.

Combine the rows in the order shown in the table above except that the supplied file places PCs before phones. Preserve published labels. The code harmonizes spelling variants of Skoda, Mercedes, DS, Oppo, Huawei and Sony Mobile. It leaves legal mergers, brand combinations and changes in ownership in the data. No corporate family consolidation is attempted.

## Reconciliation rules

For handsets the raw named lines plus Others exceed Total by almost exactly the separately listed Apple volume in 2007–09 and the Sony Mobile volume in 2012. We place those labels inside the unresolved residual for those years. This rule reflects a possible overlap and cannot establish how the publisher compiled its aggregate. The raw and revised gaps appear separately in [audit.csv](results/audit.csv). Exclude any remaining discrepancy larger than 0.5 percentage points. This excludes PCs in 2020. No windows cross excluded or absent years.

For each accepted panel, let $u=1-\sum_i r_i$ and $h=\sum_i r_i^2$ over the named sellers. The reported-market HHI lies between $h$ and $h+u^2$ when the residual consists of additional sellers. The lower endpoint is an infimum under unlimited fragmentation. The Shannon entropy floor pools the residual. Without a bound on the number of unseen sellers we cannot give a finite maximum entropy for positive missing mass.

If a fraction $a$ of all activity escapes the reported universe, reported shares scale by $s=1-a$. Hidden sales can be dispersed across additional sellers or accrued to the largest participant, including a possible consolidated residual. We report conservative bounds

$$
s^2 h \le HHI_{true} \le s^2(h+u^2)+2sa\max\{u,\max_i r_i\}+a^2.
$$

These are conditional on correctly measured reported transactions and no double counting. Rounding, correlated reporting errors and ownership links are outside the bounds. For aircraft, unobserved producers outside the pair are also outside the stated denominator. No missing-mass percentage is a measured estimate of the shadow economy.

## Attribution

Historical numeric facts were selected, normalized, reconciled and transformed from the linked English and French Wikipedia revisions by their respective contributors. The encyclopedia text is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). See each linked page history and its citations for contributor and underlying provider details. This repository reports calculated measures. Original vendor records and full source tables are excluded.
