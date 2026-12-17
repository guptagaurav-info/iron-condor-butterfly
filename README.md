# Do iron condors and iron butterflies still pay? Cboe CNDR and BFLY vs the S&P 500, 2016–2026

Iron condors and iron butterflies are the defined-risk way to sell S&P 500 options: collect premium on a short strangle or straddle and buy cheaper wings so the worst loss is capped. Cboe launched benchmarks for both in July 2015, the S&P 500 Iron Condor Index (CNDR) and Iron Butterfly Index (BFLY), with history back-calculated to June 1986, and a Cboe-commissioned study (Black and Szado, 2016) found that its options-selling indices had returns similar to the S&P 500 with less risk. This project tests what happened after launch and after that study, January 2016 to November 2026, against the back-calculated record. The tests were fixed in advance ([PREREGISTRATION.md](PREREGISTRATION.md)).

## Results

- **After launch, neither trade beat cash.** From January 2016 to November 2026 the iron condor index compounded at 0.6% a year and the iron butterfly lost 2.7% a year, against 2.4% for Treasury bills and 14.2% for SPY. $1 in the condor became $1.06, in the butterfly $0.74, in bills $1.29 and in SPY $4.28. Sharpe ratios were −0.26 and −0.41 against 0.81 for SPY.
- **The back-calculated history did not hold up.** From 1996 to 2015 the condor's back-calculated Sharpe ratio was 0.39, close to SPY's 0.42, and it compounded at 7.1% a year from 1986 to 2015. In the live period its Sharpe was −0.26.
- **The caps worked; the income did not.** The condor's worst month since 2016 was −5.0% against −12.5% for SPY, and in the 11 months SPY fell more than 5% the condor lost 1.6% on average against 7.8%. But in the 23 months SPY rose more than 5%, the condor lost 0.5% and the butterfly 1.8%. Both indices had almost no market exposure (beta 0.05 and −0.03).

Pre-registered hypotheses: **H1** CNDR Sharpe above SPY's, 2016–2026: **rejected** (−0.26 vs 0.81). **H2** BFLY Sharpe above SPY's: **rejected** (−0.41 vs 0.81). **H3** CNDR live Sharpe at least 75% of its 1996–2015 back-calculated Sharpe: **rejected** (−0.26 vs 0.39). **H4** CNDR worst month less than half as bad as SPY's: **holds** (−5.0% vs −12.5%).

For reference, the put-write index (PUT) compounded at 8.0% a year over the same window with a Sharpe ratio of 0.61: selling one at-the-money put and keeping the upside fared far better than selling both sides with wings.

![Growth of $1](reports/figures/growth.png)

![Sharpe ratio, back-calculated vs live](reports/figures/sharpe_back_vs_live.png)

![Drawdowns](reports/figures/drawdown.png)

| Jan 2016 – Nov 2026 | Return a year | Volatility | Sharpe | Worst fall | Worst month | Beta to SPY |
|---|---|---|---|---|---|---|
| S&P 500 (SPY) | 14.2% | 15.0% | 0.81 | −24% | −12.5% | 1.00 |
| Put-write (PUT) | 8.0% | 9.5% | 0.61 | −21% | −13.4% | 0.55 |
| Iron condor (CNDR) | 0.6% | 6.3% | −0.26 | −19% | −5.0% | 0.05 |
| Iron butterfly (BFLY) | −2.7% | 10.9% | −0.41 | −40% | −8.0% | −0.03 |
| Treasury bills (3-month) | 2.4% | | | | | |

## The commercial case

| Element | What it is |
|---|---|
| Who pays | Wealth platforms, RIAs and family offices offering defined-risk option-income products; OCIOs reviewing "absolute return" option sleeves; product teams at structured-note and buffered-ETF issuers |
| The problem | Iron condor and butterfly products are sold on back-tested steady income; since launch the benchmarks earned less than bills. On a $100m sleeve, the condor's shortfall against bills was about $1.8m a year, and against PUT about $7m |
| The product | A defined-risk options strategy review: each product against its Cboe benchmark, bills, PUT and a same-risk index mix, with the live record separated from back-tested history |
| Proof | 11 years of live Cboe benchmark data after launch, compared with the back-calculated record; design fixed in advance; checksum-pinned data |
| Build vs buy | This repository plus the client's product list; two to three weeks per platform |
| Pricing logic | Illustrative: $20–40k per platform review, a small share of the $1–7m a year at stake per $100m |
| Adoption risk | Products are marketed on low volatility and capped losses, which did hold; the case must be made on return per unit of risk |
| KPI | No defined-risk option sleeve kept unless its live record beats bills and a same-risk index alternative |

## Method

1. Data: Cboe daily index levels for CNDR, BFLY, PUT and VIX (cdn.cboe.com, snapshot 14 Dec 2026, sha256 pinned); SPY prices and dividends and 3-month bill yields from the defeatbeta mirror (`make ingest`).
2. Index construction (Cboe): BFLY sells one-month at-the-money SPX puts and calls and buys puts and calls about 5% out of the money; CNDR sells one-month out-of-the-money SPX puts and calls and buys further out-of-the-money wings (Cboe's descriptions give short-leg deltas of about 0.15–0.20 and wing deltas of about 0.05). Both hold Treasury bills as collateral, roll monthly at the standard expiration and are total return, with no trading costs or fees.
3. Monthly returns from month-end levels. Sharpe ratio over 3-month bills, annualised. Drawdowns from month-end levels. Beta from a regression of monthly returns on SPY.
4. Windows: live, January 2016 – November 2026 (131 months, after the study's sample, which ended in 2015, and after the August 2015 launch); back-calculated comparison, February 1996 – December 2015 (from SPY's start in the mirror; it includes five live months, August–December 2015).

No deviations from the pre-registration.

```mermaid
flowchart LR
  A["Cboe CNDR, BFLY, PUT, VIX; SPY and bills (sha256 pinned)"] --> B["Month-end levels to monthly returns"]
  B --> C["Back-calculated history: 1996–2015"]
  B --> D["Live record after launch and study: 2016–2026"]
  C --> E["Sharpe, drawdown, worst month vs SPY"]
  D --> E
  D --> F["Up and down months, VIX level at month start"]
  E --> G["Verdict: four tests fixed in advance"]
  F --> G
```

## Run it

```
pip install -r requirements.txt
make ingest
make run     # under a minute
make test
```

## Limits

- Index returns exclude trading costs, bid-ask spreads and fees; real products trail them, and the four-leg trades are costlier to run than one-leg PUT.
- One construction each: monthly, fixed strikes or deltas, held to expiry. Managed versions (earlier exits, different deltas, shorter tenors) can behave differently.
- The live window had a strong, mostly rising market, which hurts both-sided option selling; the result is one 11-year period.
- Monthly data hide moves within the month.

## Sources

Data
- Cboe S&P 500 Iron Condor Index (CNDR), Iron Butterfly Index (BFLY), PutWrite Index (PUT) and VIX daily histories: cboe.com/us/indices/benchmark_indices, via cdn.cboe.com. Index methodology: Cboe, *BFLY Methodology* (base date 20 June 1986; launch 3 August 2015; earlier values back-calculated).
- SPY, dividends and Treasury yields: defeatbeta Yahoo Finance mirror on Hugging Face, ODC-BY.

Research referenced
- Black, K. and Szado, E. (2016). *Performance Analysis of Cboe S&P 500 Options-Selling Indices.* Commissioned by Cboe; sample mid-1986 to 2015.
- Cboe (2015). "CBOE Introduces 10 Options-Based Strategy Performance Benchmark Indexes." Press release, 29 July 2015.

Independent research on public data, not investment advice. Code, analysis, charts and text were produced with AI assistance (Claude, by Anthropic) and reviewed by Gaurav Gupta.
