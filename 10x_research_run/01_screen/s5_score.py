"""Step 5: archetype-weighted 100-pt scoring + size/alignment bonuses + penalties. Insider open-market buying
(yfinance Form-4 feed) fetched for the top ~120. UNVERIFIED (missing) metrics score 0 - never imputed.
Outputs: data/scored.csv, data/triage_candidates.csv"""
import json, time, math, datetime as dt
import numpy as np, pandas as pd
from common import *

W = {  # growth, margin, valuation, backlog, discipline, balance
    "A": dict(g=30, m=25, v=15, b=5, d=15, bs=10),
    "B": dict(g=10, m=20, v=35, b=5, d=10, bs=20),
    "C": dict(g=20, m=20, v=15, b=20, d=15, bs=10),
}
def lin(x, x0, x1):
    if x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x))): return 0.0
    if x1 == x0: return 0.0
    return float(min(1.0, max(0.0, (x - x0) / (x1 - x0))))
nz = lambda x: None if x is None or (isinstance(x, float) and math.isnan(x)) else x

def components(r, a):
    g_best, accel, yoy0 = nz(r.get("growth_best")), nz(r.get("rev_accel")), nz(r.get("rev_yoy_q0"))
    if a == "B":
        g = 0.6 * lin(yoy0, -0.10, 0.20) + 0.4 * lin(accel, -0.05, 0.15)
    else:
        g = 0.6 * lin(g_best, 0.10, 0.60) + 0.4 * lin(accel, -0.05, 0.20)
    m1 = lin(nz(r.get("gm_ttm")), *((0.25, 0.75) if a == "A" else (0.15, 0.45)))
    m2, m3, m4 = lin(nz(r.get("d_gm")), -0.02, 0.05), lin(nz(r.get("d_opm")), -0.02, 0.10), lin(nz(r.get("d_fcfm")), -0.05, 0.10)
    m = {"A": .3 * m1 + .2 * m2 + .3 * m3 + .2 * m4, "B": .3 * m2 + .4 * m3 + .3 * m4, "C": .2 * m1 + .3 * m2 + .3 * m3 + .2 * m4}[a]
    evs, eve = nz(r.get("ev_sales")), nz(r.get("ev_ebitda"))
    gadj = (evs / (max(g_best, 0.05) * 100)) if evs is not None and evs > 0 and g_best is not None else None
    v_ga = 1 - lin(gadj, 0.04, 0.40) if gadj is not None else 0.0
    if a == "A": v = v_ga
    elif a == "B":
        pct = nz(r.get("ps_pct_5y"))
        v = 0.5 * ((1 - pct) if pct is not None else 0) + 0.5 * ((1 - lin(eve, 3, 10)) if eve is not None else 0)
    else:
        v = 0.5 * v_ga + 0.5 * ((1 - lin(eve, 8, 40)) if eve is not None else 0)
    rpo_g, dr_g = nz(r.get("rpo_growth")), nz(r.get("defrev_growth"))
    b = 0.7 * max(lin(rpo_g, 0, 0.5), 0.5 * lin(dr_g, 0, 0.5)) + 0.3 * m2
    sc, sbc = nz(r.get("share_cagr")), nz(r.get("sbc_pct_rev"))
    d = 0.6 * ((1 - lin(sc, 0, 0.10)) if sc is not None else 0) + 0.4 * ((1 - lin(sbc, 0.03, 0.20)) if sbc is not None else 0)
    mc = r["mcap"]; nc = nz(r.get("net_cash"))
    rw = 1.0 if (nz(r.get("fcf_ttm")) or -1) >= 0 else lin(nz(r.get("runway_q")), 6, 16)
    bs = 0.6 * (lin(nc / mc, -0.5, 0.2) if nc is not None and mc else 0) + 0.4 * rw
    return dict(g=g, m=m, v=v, b=b, d=d, bs=bs)

def score_row(r, a, insider_buyers=0):
    c = components(r, a); w = W[a]
    base = sum(c[k] * w[k] for k in w)
    size = 8 * (1 - lin(math.log10(r["mcap"]), math.log10(150e6), math.log10(10e9)))
    align = (5 if r.get("INS10") else 0) + (5 if insider_buyers >= 2 else (2 if insider_buyers == 1 else 0))
    pen = 0; why = []
    if r.get("flag_dilution"): pen += 15; why.append("SEVERE_DILUTION(-15)")
    sbc = nz(r.get("sbc_pct_rev"))
    if sbc is not None and sbc > 0.20: pen += 10; why.append("SBC>20%(-10)")
    elif sbc is not None and sbc > 0.15: pen += 5; why.append("SBC>15%(-5)")
    if r.get("flag_atm"): pen += 5; why.append("ATM/SHELF>=2(-5)")
    if r.get("flag_auditor_401"): pen += 5; why.append("AUDITOR_CHANGE(-5)")
    if r.get("flag_refi") and a != "B": pen += 10; why.append("REFI_RISK(-10)")
    if r.get("flag_mna"): why.append("MNA_PROXY_FILED(check)")
    total = base + size + align - pen
    return total, {**{k: round(c[k] * w[k], 1) for k in w}, "size": round(size, 1), "align": align, "penalty": -pen}, why

def insider_buys(t):
    import yfinance as yf
    for a in range(4):
        try:
            it = yf.Ticker(t).insider_transactions
            break
        except Exception: time.sleep(5 * (a + 1))
    else: return None, None
    if it is None or it.empty: return 0, 0.0
    it = it.copy(); it["Start Date"] = pd.to_datetime(it["Start Date"], errors="coerce")
    rec = it[it["Start Date"] >= pd.Timestamp(dt.date.today() - dt.timedelta(days=183))]
    buys = rec[rec["Text"].fillna("").str.contains("Purchase", case=False)]
    return int(buys["Insider"].nunique()), float(buys["Value"].fillna(0).sum())

def yf_crosscheck(t):
    """Yahoo cross-checks for top names: total debt (quarterly BS) and 3y shares-outstanding CAGR."""
    import yfinance as yf
    tk = yf.Ticker(t); out = {}
    try:
        bs = tk.quarterly_balance_sheet
        if bs is not None and "Total Debt" in bs.index:
            col = bs.loc["Total Debt"].dropna().sort_index().index[-1]
            td = float(bs.at["Total Debt", col])
            lease = float(bs.at["Capital Lease Obligations", col]) if "Capital Lease Obligations" in bs.index and not pd.isna(bs.at["Capital Lease Obligations", col]) else 0.0
            out["debt_yf"] = td; out["debt_yf_exlease"] = max(td - lease, 0.0); out["debt_yf_date"] = str(col.date())
    except Exception: pass
    try:
        start = dt.date.today() - dt.timedelta(days=3 * 365 + 40)
        sh = tk.get_shares_full(start=start.isoformat())
        if sh is not None and len(sh) > 10:
            sh = sh[~sh.index.duplicated()].sort_index().astype(float)
            sp = tk.splits  # Yahoo share history is NOT split-adjusted: restate pre-split counts
            if sp is not None and len(sp):
                sp.index = sp.index.tz_localize(None) if sp.index.tz is not None else sp.index
                shi = sh.index.tz_localize(None) if sh.index.tz is not None else sh.index
                sh.index = shi
                for d_, ratio in sp.items():
                    if d_ >= pd.Timestamp(start): sh[sh.index < d_] *= ratio; out["split_in_window"] = out.get("split_in_window", []) + [(str(d_.date()), float(ratio))]
            a, b = float(sh.iloc[:5].median()), float(sh.iloc[-5:].median())
            yrs = (sh.index[-1] - sh.index[0]).days / 365.25
            if a > 0 and yrs > 1.5: out["share_cagr_yf"] = (b / a) ** (1 / yrs) - 1; out["share_cagr_yf_years"] = round(yrs, 1)
    except Exception: pass
    return out

HEADROOM = {  # generous bull assumptions per archetype: growth decay, growth cap, exit EV/EBIT
    "A": dict(decay=0.7, gmin=0.05, gmax=0.40, mult=25), "B": dict(decay=1.0, gmin=0.02, gmax=0.10, mult=12),
    "C": dict(decay=0.6, gmin=0.05, gmax=0.30, mult=18)}
def bull_ceiling(r):
    """Generous 5-year bull-case return multiple. If even this is < 5x, a 10x is not arithmetically credible."""
    a = r["arch"]; h = HEADROOM[a]
    rec = json.loads((DATA / "enriched" / f"{r['symbol']}.json").read_text())
    an = rec.get("annual", {}); ar, ao = an.get("rev", {}), an.get("opinc", {})
    peak = max([ao[k] / ar[k] for k in ao if k in ar and ar[k] and ar[k] > 0] or [float("nan")])
    rev, g, opm, gm = r["rev_ttm"], nz(r.get("growth_best")), nz(r.get("opm_ttm")), nz(r.get("gm_ttm"))
    if not rev or rev <= 0: return None, {}
    gg = min(max((g or 0) * h["decay"], h["gmin"]), h["gmax"])
    cap_gm = 0.6 * gm if gm else 0.30
    if a == "A": tm = min(max(opm or 0, 0.25), cap_gm)
    elif a == "B": tm = max(opm or 0, peak if not math.isnan(peak) else 0.0)
    else: tm = min(max(opm or 0, peak if not math.isnan(peak) else 0, 0.12), max(cap_gm, opm or 0))
    tm = min(tm, 0.45)
    rev5 = rev * (1 + gg) ** 5
    dil = (1 + max(nz(r.get("share_cagr")) or 0.0, 0.0)) ** 5
    eq = rev5 * tm * h["mult"] + (nz(r.get("net_cash")) or 0)
    mult = eq / r["mcap"] / dil
    return mult, {"g_used": round(gg, 3), "target_opm": round(tm, 3), "own_peak_annual_opm": None if math.isnan(peak) else round(peak, 3),
                  "rev_y5": rev5, "exit_ev_ebit": h["mult"], "dilution_5y": round(dil, 3)}

def yf_retry_info(t):
    import yfinance as yf
    for a in range(4):
        try:
            i = yf.Ticker(t).info
            return {k: i.get(k) for k in ("country", "city", "longBusinessSummary", "fullTimeEmployees", "companyOfficers", "heldPercentInsiders")}
        except Exception: time.sleep(5 * (a + 1))
    return None

def main():
    s = pd.read_csv(DATA / "survivors.csv")
    rows = []
    for _, r in s.iterrows():
        r = r.to_dict()
        best = None
        for a in "ABC":
            if r.get(f"{a}_ok"):
                tot, br, why = score_row(r, a)
                if best is None or tot > best[1]: best = (a, tot, br, why)
        r.update(arch=best[0], score_pre=best[1], breakdown=json.dumps(best[2]), penalties=";".join(best[3]))
        rows.append(r)
    df = pd.DataFrame(rows).sort_values("score_pre", ascending=False)
    # insider buying for the top 120 (by archetype-balanced rank)
    df["rank_in_arch"] = df.groupby("arch")["score_pre"].rank(ascending=False)
    top = df[(df["rank_in_arch"] <= 45)].head(120)
    df["insider_buyers_6m"] = np.nan; df["insider_buy_usd_6m"] = np.nan
    df["debt_yf"] = np.nan; df["share_cagr_yf"] = np.nan; df["share_cagr_src"] = np.where(df["share_cagr"].notna(), "SEC XBRL diluted WASO", "UNVERIFIED")
    for i, r in top.iterrows():
        n, v = yf_cached("ins:" + r["symbol"], lambda: insider_buys(r["symbol"])) or (None, None)
        df.at[i, "insider_buyers_6m"], df.at[i, "insider_buy_usd_6m"] = n, v
        x = yf_cached("xchk2:" + r["symbol"], lambda: yf_crosscheck(r["symbol"]))
        if "debt_yf_exlease" in x:
            df.at[i, "debt_yf"] = x["debt_yf_exlease"]
            sec_d = 0 if pd.isna(r["debt"]) else r["debt"]
            if x["debt_yf_exlease"] > 1.2 * sec_d + 0.02 * r["mcap"]:   # SEC tags under-captured debt -> conservative max
                df.at[i, "debt"] = x["debt_yf_exlease"]
                df.at[i, "ev"] = r["mcap"] + x["debt_yf_exlease"] - (0 if pd.isna(r["cash"]) else r["cash"]) - (0 if pd.isna(r["sti"]) else r["sti"])
                df.at[i, "net_cash"] = r["mcap"] - df.at[i, "ev"]
                df.at[i, "ev_sales"] = df.at[i, "ev"] / r["rev_ttm"]
                df.at[i, "ev_ebitda"] = df.at[i, "ev"] / r["ebitda_ttm"] if r["ebitda_ttm"] and r["ebitda_ttm"] > 0 else np.nan
                df.at[i, "flags"] = str(r["flags"]) + ";DEBT_FROM_YF"
        if "share_cagr_yf" in x:
            df.at[i, "share_cagr_yf"] = x["share_cagr_yf"]
            if x.get("split_in_window") and (pd.isna(r["share_cagr"]) or abs(x["share_cagr_yf"] - r["share_cagr"]) > 0.05):
                df.at[i, "share_cagr"] = x["share_cagr_yf"]; df.at[i, "flags"] = str(df.at[i, "flags"]) + f";SHARE_CAGR_YF_SPLIT_ADJ{x['split_in_window']}"
                df.at[i, "share_cagr_src"] = f"yfinance shares history, split-adjusted ({x['share_cagr_yf_years']}y)"
                df.at[i, "flag_dilution"] = x["share_cagr_yf"] > 0.10
            elif pd.isna(r["share_cagr"]):
                df.at[i, "share_cagr"] = x["share_cagr_yf"]; df.at[i, "share_cagr_src"] = f"yfinance shares-outstanding history ({x['share_cagr_yf_years']}y)"
                df.at[i, "flag_dilution"] = x["share_cagr_yf"] > 0.10
    finals = []
    for i, r in df.iterrows():
        rr = r.to_dict(); nb = int(rr["insider_buyers_6m"]) if not pd.isna(rr["insider_buyers_6m"]) else 0
        tot, br, why = score_row(rr, rr["arch"], nb)
        finals.append((tot, json.dumps(br), ";".join(why)))
    df["score"], df["breakdown"], df["penalties"] = zip(*finals)
    df = df.sort_values("score", ascending=False); df["scored_utc"] = now()
    hc = [bull_ceiling(r) for _, r in df.iterrows()]
    df["bull_ceiling_5y"] = [x[0] for x in hc]; df["bull_ceiling_detail"] = [json.dumps(x[1], default=float) for x in hc]
    late_x = df["share_cagr"] > 0.25   # Yahoo-derived dilution can newly breach the hard gate
    df.loc[late_x, "penalties"] = df.loc[late_x, "penalties"] + ";EXCLUDED_SHARE_CAGR>25%(yf)"
    df.to_csv(DATA / "scored.csv", index=False)
    # triage list: top 35 overall, max 5 per industry, at least 6 per archetype where available
    picked, per_ind = [], {}
    # China/HK/Macau second check: offshore-incorporated or address-less filers -> Yahoo company country
    import yfinance as yf
    df["yf_country"] = ""
    for i, r in df.iterrows():
        rec = json.loads((DATA / "enriched" / f"{r['symbol']}.json").read_text())
        si = str(rec.get("state_inc") or ""); bc = rec.get("biz_country")
        if bc is None or any(k in si for k in ("Cayman", "Virgin", "Bermuda")):
            info = yf_cached("info:" + r["symbol"], lambda: yf_retry_info(r["symbol"]))
            df.at[i, "yf_country"] = (info or {}).get("country", "UNKNOWN")
    china = df["yf_country"].isin(["China", "Hong Kong", "Macau", "Macao"])
    df.loc[china, "penalties"] = df.loc[china, "penalties"].fillna("") + ";EXCLUDED_CHINA_VIE(yahoo country)"
    lender = df["industry"].isin(["Credit Services"])   # lender economics not modelable by revenue/EBIT/EV headroom
    df.loc[lender, "penalties"] = df.loc[lender, "penalties"].fillna("") + ";NOT_TRIAGED_LENDER(EV/EBIT framework n/a)"
    df["triage_priority"] = df["score"] * np.sqrt(np.minimum(df["bull_ceiling_5y"].fillna(0), 15) / 10)
    df.to_csv(DATA / "scored.csv", index=False)
    elig = df[~late_x & ~china & ~lender & (df["bull_ceiling_5y"] >= 5)].sort_values("triage_priority", ascending=False)
    for a in "ABC":
        for _, r in elig[elig["arch"] == a].head(6).iterrows():
            if per_ind.get(r["industry"], 0) < 4: picked.append(r["symbol"]); per_ind[r["industry"]] = per_ind.get(r["industry"], 0) + 1
    for _, r in elig.iterrows():
        if len(picked) >= 35: break
        if r["symbol"] in picked or per_ind.get(r["industry"], 0) >= 4: continue
        picked.append(r["symbol"]); per_ind[r["industry"]] = per_ind.get(r["industry"], 0) + 1
    tri = df[df["symbol"].isin(picked)].sort_values("triage_priority", ascending=False)
    tri.to_csv(DATA / "triage_candidates.csv", index=False)
    funnel("s5_score", china_via_yahoo=df.loc[china, "symbol"].tolist(), headroom_fail_lt5x=int((df["bull_ceiling_5y"] < 5).sum()), headroom_assumptions=HEADROOM, scored=len(df), by_arch=df["arch"].value_counts().to_dict(), insider_checked=int(df["insider_buyers_6m"].notna().sum()),
           triage=len(tri), triage_by_arch=tri["arch"].value_counts().to_dict(), weights=W)
    cols = ["symbol", "longName", "arch", "industry", "mcap", "score", "bull_ceiling_5y", "triage_priority", "growth_best", "gm_ttm", "opm_ttm", "fcf_margin", "ev_sales", "ev_ebitda", "share_cagr", "penalties"]
    with pd.option_context("display.width", 250, "display.max_columns", 30, "display.max_colwidth", 28):
        print(tri[cols].to_string(index=False, float_format=lambda x: f"{x:,.3g}"))

if __name__ == "__main__":
    main()
