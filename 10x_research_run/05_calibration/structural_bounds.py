"""What does a >50% probability of touching 5x within 5 years require? Two model-based bounds.

1) Model-free bound under the market's own pricing (risk-neutral measure Q). With no dividends, the discounted price
   e^{-rt} S_t is a non-negative Q-martingale, so by Doob's maximal inequality
       Q( max_{t<=T} e^{-rt} S_t >= c S_0 ) <= 1/c.
   A nominal 5x touch implies a discounted touch of at least 5 e^{-rT}, hence Q(touch 5x within T) <= e^{rT} / 5.
   This holds for EVERY stock regardless of volatility, jumps or skew. The real-world probability exceeds it only by
   the stock's risk premium. So a >50% real-world estimate means claiming the market is badly mispricing the name.
2) GBM first-passage (real-world drift mu, volatility sigma):
       P(max S >= 5 S0 within T) = N((-b + nu T)/(sigma sqrt T)) + exp(2 nu b / sigma^2) N((-b - nu T)/(sigma sqrt T)),
   with b = ln 5 and nu = mu - sigma^2/2. Tabulated, then solved for the drift mu* that gives exactly 50%.
r = 5-year US Treasury yield fetched live from Yahoo (^FVX), logged with its date.
"""
import json, math, pathlib
import numpy as np
import yfinance as yf

ROOT = pathlib.Path(__file__).resolve().parent
T, b = 5.0, math.log(5)
fvx = yf.Ticker("^FVX").history(period="10d")["Close"].dropna()
r = float(fvx.iloc[-1]) / 100
r_date = str(fvx.index[-1].date())


class norm:  # standard normal CDF without scipy
    @staticmethod
    def cdf(x):
        return 0.5 * math.erfc(-x / math.sqrt(2))


def brentq(f, lo, hi, tol=1e-8):  # bisection root finder (f(lo), f(hi) must differ in sign)
    flo, fhi = f(lo), f(hi)
    if flo * fhi > 0:
        raise ValueError("no sign change")
    for _ in range(200):
        mid = (lo + hi) / 2
        fm = f(mid)
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
        if hi - lo < tol:
            break
    return (lo + hi) / 2


def p_touch(mu, sig, T=T, B=b):
    nu = mu - sig ** 2 / 2
    s = sig * math.sqrt(T)
    return float(norm.cdf((-B + nu * T) / s) + math.exp(2 * nu * B / sig ** 2) * norm.cdf((-B - nu * T) / s))


sigmas = [0.3, 0.5, 0.7, 1.0, 1.5]
mus = [0.08, 0.15, 0.30]
table = {f"sigma={s}": {f"mu={m}": round(p_touch(m, s), 4) for m in mus} for s in sigmas}
need = {}
for s in sigmas:
    try:
        need[f"sigma={s}"] = round(brentq(lambda m: p_touch(m, s) - 0.5, -0.5, 2.0), 4)
    except ValueError:
        need[f"sigma={s}"] = None
out = {
    "method": __doc__.strip(),
    "risk_free_5y": {"value": round(r, 5), "source": "Yahoo Finance ^FVX (CBOE 5-Year Treasury yield index /100)", "date": r_date},
    "doob_bound_Q_touch5_within_5y": round(math.exp(r * T) / 5, 4),
    "doob_bound_Q_touch10_within_5y": round(math.exp(r * T) / 10, 4),
    "gbm_touch5_5y_table": table,
    "drift_needed_for_50pct_touch5_5y": need,
    "for_reference_terminal_5x_requires_cagr": round(5 ** (1 / 5) - 1, 4),
}
(ROOT / "structural_bounds.json").write_text(json.dumps(out, indent=1))
print(json.dumps({k: v for k, v in out.items() if k != "method"}, indent=1))
