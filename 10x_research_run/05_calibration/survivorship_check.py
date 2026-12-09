"""Is the in-sample >50% 5x-touch cell from conditional_rates.py real, or a survivorship artifact?

The sample universe is names listed TODAY at $150M-$10B (01_screen universe_raw.csv). For a name that started at
$150-300M, being in today's universe requires today's price >= ~(150M / start_cap) x start price, i.e. it cannot have
lost more than ~0-50% by 2026-11. That is selection on the outcome. Test: a NULL model with zero skill (each
observation follows a driftless-in-expectation GBM, sigma = its own trailing-12m realised vol, monthly steps from its
start to the last month of the price panel), apply the SAME selection rule (today's implied cap >= $150M and <= $10B),
and measure P(touch >= 5x within 60 months | selected). If the null reproduces the observed rate, the cell has no
ex-ante edge: its hit rate is created by the sample construction.
Also reports the cell's dependence on the March-2020 crash start dates.
"""
import json, pathlib
import numpy as np, pandas as pd

ROOT = pathlib.Path(__file__).resolve().parent
df = pd.read_pickle(ROOT / "cond_obs.pkl")
px = pd.read_pickle(ROOT / "px_monthly.pkl")
last_period = px.index.to_period("M")[-1]
rng = np.random.default_rng(20261209)
NSIM = 4000


def null_rate(sub, nsim=NSIM, mu_annual=0.0):
    """Monte Carlo P(touch5 | selected) under GBM with E[return]=mu_annual, sigma=trailing vol, same selection rule."""
    hits = sel = 0.0
    hits_unsel = 0.0
    for _, r in sub.iterrows():
        sig = float(np.clip(r.vol12, 0.05, 3.0)) / np.sqrt(12)
        m = (last_period - pd.Period(r.start, "M")).n
        drift = mu_annual / 12 - 0.5 * sig ** 2
        z = rng.standard_normal((nsim, m))
        path = np.cumsum(drift + sig * z, axis=1)          # log(P_t / P_0)
        touch = (path[:, :60].max(axis=1) >= np.log(5))
        final = np.exp(path[:, -1])
        ok = (final * r.mc0 >= 150e6) & (final * r.mc0 <= 10e9)
        hits += (touch & ok).sum(); sel += ok.sum(); hits_unsel += touch.sum()
    return {"p_touch5_null_selected": round(hits / max(sel, 1), 4),
            "p_touch5_null_unselected": round(hits_unsel / (len(sub) * nsim), 4),
            "selection_survival_rate_null": round(sel / (len(sub) * nsim), 4)}


cell = df[(df.cap == "150-300M") & (df.dd == "dd>80%") & (df.px == "<$5")]
by_start = cell.groupby("start").agg(n=("hit5", "size"), hits=("hit5", "sum")).reset_index()
crash = cell.start.isin(["2020-03", "2020-06"])
out = {
    "method": __doc__.strip(),
    "cell": "start cap $150-300M & >80% below 36m high & price < $5",
    "observed": {"n": int(len(cell)), "unique_tickers": int(cell.t.nunique()), "p_touch5": round(cell.hit5.mean(), 4),
                 "median_trailing_vol": round(float(cell.vol12.median()), 3),
                 "median_terminal_multiple": round(float(cell.term.median()), 3)},
    "share_of_hits_from_2020-03_and_2020-06_starts": round(float(cell[crash].hit5.sum() / max(cell.hit5.sum(), 1)), 4),
    "observed_excluding_2020_crash_starts": {"n": int((~crash).sum()), "p_touch5": round(cell[~crash].hit5.mean(), 4)},
    "null_mu0": null_rate(cell, mu_annual=0.0),
    "null_mu10pct": null_rate(cell, mu_annual=0.10),
    "by_start": by_start.to_dict("records"),
}
# Same null on a random 3,000-observation sample of the whole $150M-$5B population, as a calibration check of the null.
samp = df.sample(3000, random_state=7)
out["whole_population_check"] = {"observed_p_touch5_sample": round(samp.hit5.mean(), 4), "null_mu0": null_rate(samp, nsim=400),
                                 "null_mu10pct": null_rate(samp, nsim=400, mu_annual=0.10)}
# Point-in-time estimate for the cell: divide the observed (selected) rate by the null model's selection inflation
# factor (selected / unselected), at mu = 0 and mu = 10%. Crude: GBM ignores fat tails (pushes estimate up) and
# bankruptcy/dilution wipe-outs (pushes it down); the whole-population check shows the GBM null under-predicts touches.
infl = {k: out[k]["p_touch5_null_selected"] / out[k]["p_touch5_null_unselected"] for k in ("null_mu0", "null_mu10pct")}
out["point_in_time_estimate_for_cell"] = {
    "selection_inflation_factor": {k: round(v, 3) for k, v in infl.items()},
    "estimated_p_touch5_range": [round(out["observed"]["p_touch5"] / max(infl.values()), 4),
                                 round(out["observed"]["p_touch5"] / min(infl.values()), 4)],
    "null_share_of_cell_that_would_be_absent_from_todays_universe": [round(1 - out["null_mu10pct"]["selection_survival_rate_null"], 3),
                                                                     round(1 - out["null_mu0"]["selection_survival_rate_null"], 3)]}
(ROOT / "survivorship_check.json").write_text(json.dumps(out, indent=1, default=str))
print(json.dumps({k: v for k, v in out.items() if k not in ("method", "by_start")}, indent=1, default=str))
