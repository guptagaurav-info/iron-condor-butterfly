import numpy as np, pandas as pd
from ic.panel import monthly
from ic.pipeline import stats


def test_monthly_returns_match_levels():
    r = monthly(); lv = pd.read_csv("data/raw/CNDR.csv"); lv["DATE"] = pd.to_datetime(lv["DATE"], format="%m/%d/%Y")
    m = lv.set_index("DATE")["CNDR"].resample("ME").last()
    assert np.isclose(r.loc["2020-03-31", "CNDR"], m.loc["2020-03-31"] / m.loc["2020-02-29"] - 1)


def test_rf_and_vix_are_known_at_month_start():
    r = monthly()
    assert r["RF"].between(-0.001, 0.01).all() or r["RF"].dropna().between(-0.001, 0.01).all()
    vix = pd.read_csv("data/raw/VIX.csv"); vix["DATE"] = pd.to_datetime(vix["DATE"], format="%m/%d/%Y")
    v = vix.set_index("DATE")["CLOSE"].resample("ME").last()
    assert np.isclose(r.loc["2020-03-31", "VIX_start"], v.loc["2020-02-29"])


def test_stats_basics():
    x = pd.Series([0.01, -0.02, 0.03, 0.0] * 12); rf = pd.Series([0.001] * 48)
    s = stats(x, rf)
    assert s["months"] == 48 and s["max_dd"] <= 0 and s["worst_month"] == -0.02
