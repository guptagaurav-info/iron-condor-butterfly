# Pre-registration: do iron condors and iron butterflies still pay?

Committed before any result was computed (daily build, 17 Dec 2026).

## Question
Defined-risk option selling on the S&P 500 (iron condors and iron butterflies) is widely sold as steady income with capped losses. In July 2015 Cboe launched two benchmarks for these trades, the S&P 500 Iron Condor Index (CNDR) and Iron Butterfly Index (BFLY), with history back-calculated to June 1986. A Cboe-commissioned study by Black and Szado (2016) covering mid-1986 to 2015 found that the options-selling indices had returns similar to the S&P 500 with lower volatility and smaller drawdowns. What happened after launch and after that study, and was the back-calculated record a good guide to the live one?

## Data (real, public, checksum-pinned)
- Cboe daily index levels from cdn.cboe.com (snapshot 14 Dec 2026, sha256 pinned): CNDR and BFLY (base date 20 Jun 1986; values before the 3 Aug 2015 launch are back-calculated by Cboe), PUT, VIX. Index levels are total return, T-bill collateralised, with no trading costs or fees.
- defeatbeta Yahoo Finance mirror on Hugging Face (ODC-BY): SPY prices and dividends (from 1996), 3-month Treasury bill yields (from 1990).

## Construction
- Monthly returns from month-end levels. Sharpe ratio over 3-month bills, monthly, annualised. Drawdowns from month-end levels.
- Main window: Jan 2016 – Nov 2026 (after the study's sample and after launch). Comparison window: Feb 1996 – Dec 2015 (back-calculated, overlapping SPY data).

## Hypotheses
- H1 (iron condor): Jan 2016 – Nov 2026, CNDR has a higher Sharpe ratio than SPY.
- H2 (iron butterfly): over the same window, BFLY has a higher Sharpe ratio than SPY.
- H3 (did the back-test hold up): CNDR's Sharpe ratio in Jan 2016 – Nov 2026 is at least 75% of its Sharpe ratio in Feb 1996 – Dec 2015.
- H4 (capped losses): over Jan 2016 – Nov 2026, CNDR's worst monthly return is less than half as bad as SPY's worst monthly return.

## Also reported (descriptive)
Compound returns, volatility, worst drawdowns, beta and correlation to SPY, returns by VIX level at the start of the month, the full 1986–2026 record of CNDR and BFLY, and PUT for reference.

## What would change the conclusion
If H1 and H2 fail, defined-risk option selling did not beat the index on a risk-adjusted basis after launch. If H3 fails, the back-calculated history overstated the live record. Any change after results will be listed in the README as a deviation.
