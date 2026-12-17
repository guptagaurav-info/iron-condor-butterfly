# Architecture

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

- `ic/ingest.py` downloads the Cboe index histories and the mirror files and checks their sha256.
- `ic/panel.py` builds monthly returns for CNDR, BFLY, PUT and SPY (total return), 3-month bills and the VIX known at the start of each month.
- `ic/pipeline.py` runs the pre-registered tests and descriptive tables and writes `reports/metrics.json`, `reports/monthly_returns.csv` and the figures.
- `tests/test_ic.py` checks the monthly returns against the index levels, the timing of bills and VIX, and the statistics.
