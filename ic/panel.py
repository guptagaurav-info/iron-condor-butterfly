"""Monthly returns: CNDR, BFLY, PUT (Cboe), SPY total return, 3-month bills, VIX at month-end."""
import duckdb, pandas as pd
RAW = "data/raw/"
END = "2026-11-30"


def cboe(sym, col=None):
    d = pd.read_csv(RAW + f"{sym}.csv"); d["DATE"] = pd.to_datetime(d["DATE"], format="%m/%d/%Y")
    s = d.set_index("DATE")[col or sym].astype(float)
    return s[s.index <= END]


def monthly():
    c = duckdb.connect()
    px = c.sql(f"select cast(report_date as date) d, cast(close as double) p from '{RAW}stock_prices.parquet' where symbol='SPY' and report_date<='{END}' order by 1").df()
    dv = c.sql(f"select cast(report_date as date) d, cast(amount as double) a from '{RAW}stock_dividend_events.parquet' where symbol='SPY'").df()
    px["d"] = pd.to_datetime(px["d"]); dv["d"] = pd.to_datetime(dv["d"])
    s = px.set_index("d")["p"]; a = dv.groupby("d")["a"].sum().reindex(s.index).fillna(0.0)
    spy = ((s + a) / s.shift(1)).fillna(1.0).cumprod()
    lv = pd.DataFrame({"CNDR": cboe("CNDR"), "BFLY": cboe("BFLY"), "PUT": cboe("PUT"), "SPY": spy})
    m = lv.resample("ME").last()
    r = m.pct_change(fill_method=None)
    b = c.sql(f"select cast(report_date as date) d, cast(bc_3month as double) y from '{RAW}daily_treasury_yield.parquet' order by 1").df()
    b["d"] = pd.to_datetime(b["d"]); y = b.set_index("d")["y"].resample("ME").last().ffill()
    r["RF"] = (y.shift(1) / 12.0).reindex(r.index)           # yield known at the start of the month (decimal)
    vix = cboe("VIX", "CLOSE").resample("ME").last()
    r["VIX_start"] = vix.shift(1).reindex(r.index)            # VIX at the previous month-end
    return r.iloc[1:]
