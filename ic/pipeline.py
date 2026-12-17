"""Pre-registered tests and descriptive tables; writes reports/metrics.json and figures."""
import json, pathlib
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .panel import monthly

LIVE = ("2016-01-01", "2026-11-30"); BACK = ("1996-02-01", "2015-12-31"); FULL = ("1990-01-01", "2026-11-30")
SER = ["CNDR", "BFLY", "SPY", "PUT"]


def stats(r, rf):
    d = pd.concat([r, rf], axis=1).dropna(); x = d.iloc[:, 0]; ex = x - d.iloc[:, 1]; n = len(x)
    eq = (1 + x).cumprod(); dd = (eq / eq.cummax() - 1).min()
    return {"months": n, "cagr": round(float(eq.iloc[-1] ** (12 / n) - 1), 4), "vol": round(float(x.std() * np.sqrt(12)), 4),
            "sharpe": round(float(ex.mean() / ex.std() * np.sqrt(12)), 3), "max_dd": round(float(dd), 4),
            "worst_month": round(float(x.min()), 4), "best_month": round(float(x.max()), 4)}


def win(r, a, b):
    return r[(r.index >= a) & (r.index <= b)]


def main():
    r = monthly(); out = {}
    for name, (a, b) in {"live_2016_2026": LIVE, "back_1996_2015": BACK, "full_1990_2026": FULL}.items():
        w = win(r, a, b); out[name] = {s: stats(w[s], w["RF"]) for s in SER if w[s].notna().sum() > 24}
    L = win(r, *LIVE)
    for s in ["CNDR", "BFLY", "PUT"]:
        d = L[[s, "SPY"]].dropna(); b = np.polyfit(d["SPY"], d[s], 1)[0]
        out["live_2016_2026"][s]["beta_spy"] = round(float(b), 3); out["live_2016_2026"][s]["corr_spy"] = round(float(d.corr().iloc[0, 1]), 3)
    bins = [0, 15, 20, 30, 100]; lab = ["<15", "15-20", "20-30", ">30"]
    F = win(r, *FULL).copy(); F["vb"] = pd.cut(F["VIX_start"], bins, labels=lab)
    out["by_vix_1990_2026"] = {str(k): {"months": int(len(g)), **{s: round(float(g[s].mean()), 4) for s in ["CNDR", "BFLY", "SPY"] if g[s].notna().any()}} for k, g in F.groupby("vb", observed=True)}
    # months where SPY fell more than 5%, live window
    bad = L[L["SPY"] < -0.05]; out["live_spy_down5"] = {"months": int(len(bad)), **{s: round(float(bad[s].mean()), 4) for s in ["CNDR", "BFLY", "SPY"]}}
    good = L[L["SPY"] > 0.05]; out["live_spy_up5"] = {"months": int(len(good)), **{s: round(float(good[s].mean()), 4) for s in ["CNDR", "BFLY", "SPY"]}}
    lv, bk = out["live_2016_2026"], out["back_1996_2015"]
    out["hypotheses"] = {
        "H1_cndr_sharpe_gt_spy": bool(lv["CNDR"]["sharpe"] > lv["SPY"]["sharpe"]),
        "H2_bfly_sharpe_gt_spy": bool(lv["BFLY"]["sharpe"] > lv["SPY"]["sharpe"]),
        "H3_cndr_live_sharpe_ge_75pct_back": bool(lv["CNDR"]["sharpe"] >= 0.75 * bk["CNDR"]["sharpe"]),
        "H4_cndr_worst_month_lt_half_spy": bool(abs(lv["CNDR"]["worst_month"]) < 0.5 * abs(lv["SPY"]["worst_month"])),
    }
    pathlib.Path("reports/figures").mkdir(parents=True, exist_ok=True)
    json.dump(out, open("reports/metrics.json", "w"), indent=1)
    r.to_csv("reports/monthly_returns.csv")
    figures(r, out)
    print(json.dumps(out, indent=1))


COL = {"CNDR": "#B5483B", "BFLY": "#C9A227", "SPY": "#2E2E2E", "PUT": "#4A6FA5"}
NAME = {"CNDR": "Iron condor (CNDR)", "BFLY": "Iron butterfly (BFLY)", "SPY": "S&P 500 (SPY, total return)", "PUT": "Put-write (PUT)"}


def figures(r, out):
    L = win(r, *LIVE)
    fig, ax = plt.subplots(figsize=(10, 5.2))
    for s in ["SPY", "PUT", "CNDR", "BFLY"]:
        ax.plot(L.index, (1 + L[s]).cumprod(), label=NAME[s], color=COL[s], lw=2.2 if s in ("CNDR", "BFLY") else 1.5)
    ax.axhline(1, color="#999", lw=0.8)
    ax.xaxis.set_major_locator(matplotlib.dates.YearLocator(2)); ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%Y"))
    ax.set_title("Growth of $1 since the 2015 launch and study, Jan 2016 – Nov 2026"); ax.set_ylabel("Value of $1"); ax.legend(frameon=False, fontsize=9); ax.grid(alpha=0.25)
    fig.tight_layout(); fig.savefig("reports/figures/growth.png", dpi=160); plt.close(fig)
    fig, ax = plt.subplots(figsize=(10, 4.6))
    for s in ["SPY", "CNDR", "BFLY"]:
        eq = (1 + L[s]).cumprod(); ax.plot(L.index, (eq / eq.cummax() - 1) * 100, label=NAME[s], color=COL[s], lw=1.6)
    ax.xaxis.set_major_locator(matplotlib.dates.YearLocator(2)); ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%Y"))
    ax.set_title("Drawdown from peak, month-end (%), 2016–2026"); ax.set_ylabel("%"); ax.legend(frameon=False, fontsize=9); ax.grid(alpha=0.25)
    fig.tight_layout(); fig.savefig("reports/figures/drawdown.png", dpi=160); plt.close(fig)
    fig, ax = plt.subplots(figsize=(9, 4.6)); x = np.arange(3); w = 0.38
    bk = [out["back_1996_2015"][s]["sharpe"] for s in ["CNDR", "BFLY", "SPY"]]; lv = [out["live_2016_2026"][s]["sharpe"] for s in ["CNDR", "BFLY", "SPY"]]
    ax.bar(x - w / 2, bk, w, label="Back-calculated, 1996–2015", color="#BFB6A3"); ax.bar(x + w / 2, lv, w, label="Live, 2016–2026", color="#B5483B")
    for i, (a, b) in enumerate(zip(bk, lv)):
        ax.text(i - w / 2, a + 0.02, f"{a:.2f}", ha="center", fontsize=9); ax.text(i + w / 2, b + 0.02, f"{b:.2f}", ha="center", fontsize=9)
    ax.set_xticks(x, ["Iron condor", "Iron butterfly", "S&P 500"]); ax.axhline(0, color="#999", lw=0.8)
    ax.set_title("Sharpe ratio: back-calculated history vs the live record"); ax.set_ylabel("Sharpe ratio (over bills)"); ax.legend(frameon=False, fontsize=9)
    fig.tight_layout(); fig.savefig("reports/figures/sharpe_back_vs_live.png", dpi=160); plt.close(fig)


if __name__ == "__main__":
    main()
