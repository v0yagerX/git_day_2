"""Step 4: hard exclusions, survival/alignment gates, strict archetype confirmation on SEC as-reported data,
plus market-data layers (EV, P/S 5y percentile for Archetype B, yfinance refresh for stale foreign filers).
Output: data/survivors.csv, data/excluded.csv, high_risk_biotech.json"""
import json, time, math, datetime as dt
import numpy as np, pandas as pd
from common import *

TODAY = dt.date.today()
ENR = DATA / "enriched"
C_SET = set(__import__("s2_prefilter").C_INDUSTRIES)
BIOTECH = {"Biotechnology", "Drug Manufacturers—Specialty & Generic"}
# commodity-price-driven producers: growth/margins reflect prices, not compounding -> never Archetype A
COMMODITY = {"Gold", "Silver", "Copper", "Other Precious Metals & Mining", "Other Industrial Metals & Mining", "Aluminum", "Steel",
             "Coking Coal", "Thermal Coal", "Uranium", "Oil & Gas E&P", "Oil & Gas Integrated", "Oil & Gas Midstream", "Oil & Gas Drilling",
             "Oil & Gas Refining & Marketing", "Marine Shipping", "Agricultural Inputs", "Chemicals", "Lumber & Wood Production", "Farm Products"}

def jl(t):
    p = ENR / f"{t}.json"
    return json.loads(p.read_text()) if p.exists() else None

def yf_retry(fn, tries=5):
    for a in range(tries):
        try: return fn()
        except Exception as e:
            time.sleep([3, 10, 20, 40, 60][a])
    return None

# ---------------- yfinance refresh for stale / annual-only filers ----------------
def yf_quarterly_refresh(t):
    import yfinance as yf
    tk = yf.Ticker(t)
    inc = yf_retry(lambda: tk.quarterly_income_stmt); cfs = yf_retry(lambda: tk.quarterly_cashflow)
    time.sleep(0.6)
    if inc is None or inc.empty: return None
    rlab = next((x for x in ("Total Revenue", "Operating Revenue") if x in inc.index), None)
    if rlab is None: return None
    rev = inc.loc[rlab].dropna().sort_index()
    if len(rev) < 4: return None
    g = lambda df, row: df.loc[row].dropna().sort_index() if df is not None and row in df.index else pd.Series(dtype=float)
    gp = g(inc, "Gross Profit")
    op = g(inc, "Operating Income") if "Operating Income" in inc.index else g(inc, "Total Operating Income As Reported")
    ocf, capex = g(cfs, "Operating Cash Flow"), g(cfs, "Capital Expenditure")
    last4 = rev.index[-4:]
    r_ttm = rev[last4].sum()
    ann_g = None
    try:
        ai = yf_retry(lambda: tk.income_stmt)
        al = next((x for x in ("Total Revenue", "Operating Revenue") if ai is not None and x in ai.index), None)
        if al:
            ar = ai.loc[al].dropna().sort_index()
            if len(ar) >= 2 and ar.iloc[-2] > 0: ann_g = ar.iloc[-1] / ar.iloc[-2] - 1
    except Exception: pass
    out = {"rev_ttm": r_ttm, "rev_yoy_q0": (rev.iloc[-1] / rev.iloc[-5] - 1) if len(rev) >= 5 and rev.iloc[-5] > 0 else None,
           "rev_growth_ttm_yf": (r_ttm / rev.iloc[-8:-4].sum() - 1) if len(rev) >= 8 and rev.iloc[-8:-4].sum() > 0 else ann_g,
           "q0_end": str(rev.index[-1].date()), "src": "yfinance quarterly (Yahoo) - SEC XBRL stale/annual-only for this filer"}
    if set(last4) <= set(gp.index): out["gm_ttm"] = gp[last4].sum() / r_ttm
    if set(last4) <= set(op.index): out["opm_ttm"] = op[last4].sum() / r_ttm
    if set(last4) <= set(ocf.index):
        cx = capex[last4].sum() if set(last4) <= set(capex.index) else 0
        out["fcf_ttm"] = ocf[last4].sum() + cx  # Yahoo capex is negative
        out["fcf_margin"] = out["fcf_ttm"] / r_ttm
    return out

# ---------------- P/S 5-year percentile (Archetype B trough test) ----------------
def ps_percentile(rec, px_monthly, mcap_now):
    s = rec.get("series", {}); a = rec.get("annual", {})
    rev_q = {k: v for k, v in (s.get("rev") or {}).items()}
    sh_q = s.get("dil_sh") or {}
    pts = []
    ks = sorted(rev_q)
    for i in range(3, len(ks)):
        tail = ks[i - 3:i + 1]
        if any(not 80 <= (dt.date.fromisoformat(b) - dt.date.fromisoformat(a_)).days <= 100 for a_, b in zip(tail, tail[1:])): continue
        ttm = sum(rev_q[k] for k in tail); e = ks[i]
        if e in sh_q and ttm > 0:
            p = px_monthly[:pd.Timestamp(e) + pd.Timedelta(days=3)]
            if len(p): pts.append((e, p.iloc[-1] * sh_q[e] / ttm))
    ar, ash = a.get("rev") or {}, {}
    # annual points for older history (diluted shares annual not stored -> use nearest quarterly share count)
    for e, v in ar.items():
        if any(abs((dt.date.fromisoformat(e) - dt.date.fromisoformat(x)).days) < 40 for x, _ in pts): continue
        near = [k for k in sh_q if abs((dt.date.fromisoformat(k) - dt.date.fromisoformat(e)).days) < 40]
        if near and v > 0:
            p = px_monthly[:pd.Timestamp(e) + pd.Timedelta(days=3)]
            if len(p): pts.append((e, p.iloc[-1] * sh_q[near[0]] / v))
    pts = [(e, x) for e, x in pts if dt.date.fromisoformat(e) >= TODAY - dt.timedelta(days=5 * 365 + 60)]
    if len(pts) < 6: return None, len(pts), None
    rt = (rec["metrics"].get("rev_ttm") or {}).get("value")
    cur = mcap_now / rt if rt else None
    if cur is None: return None, len(pts), None
    hist = np.array([x for _, x in pts])
    return float((hist < cur).mean()), len(pts), {"current_ps": cur, "hist_min": float(hist.min()), "hist_median": float(np.median(hist)), "hist_max": float(hist.max())}

def main():
    df = pd.read_csv(DATA / "enriched.csv")
    df["excl"] = ""
    def X(mask, why):
        m = mask & (df["excl"] == "")
        df.loc[m, "excl"] = why
        return int(m.sum())
    counts = {}
    fl = df["flags"].fillna("")
    # --- refresh stale / annual-only filers from Yahoo (documented source switch) ---
    stale = df[fl.str.contains("STALE_FINANCIALS|ANNUAL_ONLY|NO_XBRL|NO_REVENUE") | df["rev_ttm"].isna()]
    refreshed = 0
    for i, r in stale.iterrows():
        out = yf_cached("refresh:" + r["symbol"], lambda: yf_quarterly_refresh(r["symbol"]))
        if out:
            for k in ("rev_ttm", "rev_yoy_q0", "gm_ttm", "opm_ttm", "fcf_ttm", "fcf_margin"):
                if out.get(k) is not None: df.at[i, k] = out[k]
            if out.get("rev_growth_ttm_yf") is not None and pd.isna(r.get("rev_growth_ttm")):
                df.at[i, "rev_growth_ttm"] = out["rev_growth_ttm_yf"]
            df.at[i, "q0_end"] = out["q0_end"]; df.at[i, "flags"] = (r["flags"] if isinstance(r["flags"], str) else "") + ";YF_REFRESHED"
            refreshed += 1
    # --- data sanity repairs (documented) ---
    bad_gm = (df["gm_ttm"] > 0.98) | (df["gm_ttm"] < -1.0)
    df.loc[bad_gm, ["gm_ttm", "gm_ttm_prior"]] = np.nan
    df.loc[bad_gm, "flags"] = df.loc[bad_gm, "flags"].fillna("") + ";GM_IMPLAUSIBLE_UNVERIFIED"
    restored = 0
    for i, r in df[df["flags"].fillna("").str.contains("SHARE_DATA_SUSPECT")].iterrows():
        rec = jl(r["symbol"])
        if not rec: continue
        mm = rec["metrics"]; raw = (mm.get("share_cagr") or {}).get("value_raw")
        ds, cs_ = (mm.get("dil_shares_q0") or {}).get("value"), (mm.get("cover_shares") or {}).get("value")
        if raw is not None and -0.4 <= raw <= 0.6 and ds and cs_ and 0.2 <= ds / cs_ <= 5:
            df.at[i, "share_cagr"] = raw; df.at[i, "flags"] = r["flags"] + ";SHARE_CAGR_RESTORED_MULTICLASS?"; restored += 1
    fl = df["flags"].fillna("")
    q0 = pd.to_datetime(df["q0_end"], errors="coerce")
    lastp = pd.to_datetime(df["last_periodic"], errors="coerce")
    age = (pd.Timestamp(TODAY) - lastp).dt.days
    country = df["biz_country"].fillna("").str.upper()
    counts["unverifiable_financials"] = X((fl.str.contains("NO_XBRL|NO_REVENUE") & ~fl.str.contains("YF_REFRESHED")) | df["rev_ttm"].isna(), "unverifiable_financials")
    counts["china_hk_macau"] = X(country.str.contains("CHINA|HONG KONG|MACAU|MACAO"), "china_hk_macau_domicile")
    counts["restatement_402"] = X(df["n_k8_402"].fillna(0) > 0, "restatement_8k_4.02")
    counts["delinquent"] = X(((~df["is_fpi"].fillna(False)) & (age > 150)) | (df["is_fpi"].fillna(False) & (age > 400)) | lastp.isna(), "delinquent_or_no_periodic")
    counts["stale_unrefreshed"] = X(fl.str.contains("STALE_FINANCIALS") & ~fl.str.contains("YF_REFRESHED"), "stale_financials_unrefreshed")
    bio = df["industry"].isin(BIOTECH) & (df["rev_ttm"] < 50e6) & (df["excl"] == "")
    df.loc[bio, "excl"] = "high_risk_biotech_bucket"; counts["biotech_bucket"] = int(bio.sum())
    counts["rev_lt_20m"] = X(df["rev_ttm"] < 20e6, "revenue_lt_20m")
    mna = df["mna_9m"].fillna("")
    counts["mna_target"] = X(mna.str.contains("SC 14D9|SC TO-T|SC 13E3"), "pending_mna_target")
    df["flag_mna"] = mna.str.contains("PREM14A|DEFM14A")

    # --- FX: convert absolute amounts of non-USD reporters to USD (ratios are currency-neutral) ---
    import yfinance as yf
    ABS = ["rev_ttm", "rev_ttm_prior", "opinc_ttm", "ocf_ttm", "capex_ttm", "fcf_ttm", "sbc_ttm", "ebitda_ttm", "interest_ttm", "cash", "sti",
           "equity", "debt", "rpo", "rpo_prior", "defrev", "defrev_prior", "ar", "ar_prior", "inv", "inv_prior", "due12", "due24", "net_debt_prior"]
    df["fx_to_usd"] = 1.0; fxlog = {}
    for cur in sorted(set(df["financialCurrency"].dropna()) - {"USD"}):
        rate = yf_cached(f"fx:{cur}", lambda: yf_retry(lambda: float(yf.Ticker(f"{cur}USD=X").fast_info["lastPrice"])))
        if rate:
            m_ = df["financialCurrency"] == cur
            df.loc[m_, ABS] = df.loc[m_, ABS] * rate; df.loc[m_, "fx_to_usd"] = rate
            df.loc[m_, "flags"] = df.loc[m_, "flags"].fillna("") + f";FX_CONVERTED_{cur}@{rate:.5g}"
            fxlog[cur] = rate
        else:
            m_ = df["financialCurrency"] == cur
            df.loc[m_ & (df["excl"] == ""), "excl"] = "non_usd_fx_unavailable"
    # --- market data / EV ---
    cashlike = df["cash"].fillna(0) + df["sti"].fillna(0)
    df["mcap"] = df["marketCap"]
    df["ev"] = df["mcap"] + df["debt"].fillna(0) - cashlike
    df["net_cash"] = cashlike - df["debt"].fillna(0)
    df["ev_sales"] = df["ev"] / df["rev_ttm"]
    df["ev_ebitda"] = np.where(df["ebitda_ttm"] > 0, df["ev"] / df["ebitda_ttm"], np.nan)
    df["mcap_check"] = df["regularMarketPrice"] * df["cover_shares"] / df["mcap"]
    df["flag_mcap_mismatch"] = (df["mcap_check"] - 1).abs() > 0.2
    df["d_gm"] = df["gm_ttm"] - df["gm_ttm_prior"]
    df["d_opm"] = df["opm_ttm"] - df["opm_ttm_prior"]
    df["d_fcfm"] = df["fcf_margin"] - df["fcf_margin_prior"]
    df["rpo_growth"] = np.where(df["rpo_prior"] > 0, df["rpo"] / df["rpo_prior"] - 1, np.nan)
    df["defrev_growth"] = np.where(df["defrev_prior"] > 0, df["defrev"] / df["defrev_prior"] - 1, np.nan)
    df["ar_growth"] = np.where(df["ar_prior"] > 0, df["ar"] / df["ar_prior"] - 1, np.nan)
    df["inv_growth"] = np.where(df["inv_prior"] > 0, df["inv"] / df["inv_prior"] - 1, np.nan)
    # sustained growth: max(TTM growth, weaker of the last two quarterly YoY prints)
    yq1 = []
    for t in df["symbol"]:
        rec = jl(t); v = None
        if rec:
            ys = [y for _, y in ((rec["metrics"].get("rev_yoy_last4q") or {}).get("value") or []) if y is not None]
            if len(ys) >= 2: v = min(ys[-1], ys[-2])
        yq1.append(v)
    df["yoy_min_last2"] = pd.to_numeric(pd.Series(yq1, index=df.index), errors="coerce")
    df["growth_best"] = df[["rev_growth_ttm", "yoy_min_last2"]].max(axis=1)
    fd = df["fcf_margin"] > 0.8
    df.loc[fd, "flags"] = df.loc[fd, "flags"].fillna("") + ";FCF_DISTORTED_CHECK(customer funds/working capital?)"
    df.loc[fd, ["fcf_margin", "fcf_margin_prior"]] = np.nan

    # --- survival gates ---
    burn_q = -df["fcf_ttm"] / 4
    df["runway_q"] = np.where(df["fcf_ttm"] < 0, cashlike / burn_q, np.inf)
    counts["runway_lt_18m"] = X((df["fcf_ttm"] < 0) & (df["runway_q"] < 6), "cash_runway_lt_18m")
    counts["dilution_gt_25"] = X(df["share_cagr"] > 0.25, "share_cagr_gt_25pct")
    counts["sbc_gt_35"] = X(df["sbc_pct_rev"] > 0.35, "sbc_gt_35pct_rev")
    due = df["due12"].fillna(0) + df["due24"].fillna(0)
    df["flag_refi"] = (due > 0) & (due > cashlike + df["ocf_ttm"].clip(lower=0).fillna(0))
    df["flag_dilution"] = df["share_cagr"] > 0.10
    df["flag_sbc"] = df["sbc_pct_rev"] > 0.15
    df["flag_atm"] = df["n_shelf_24m"].fillna(0) >= 2
    df["flag_auditor_401"] = df["n_k8_401"].fillna(0) > 0

    # --- strict archetype confirmation (SEC numbers) ---
    alive = df["excl"] == ""
    mc = df["mcap"]
    g, gm, opm, fcfm = df["growth_best"], df["gm_ttm"], df["opm_ttm"], df["fcf_margin"]
    near_be = (opm > -0.15) | (fcfm > -0.10)
    improving = (df["d_opm"] > 0) | (df["d_fcfm"] > 0)
    df["A_ok"] = alive & ~df["industry"].isin(COMMODITY) & mc.between(200e6, 5e9) & (df["rev_ttm"] >= 30e6) & ((g > 0.25) | ((df["rev_accel"] > 0.05) & (df["yoy_min_last2"] > 0.15))) \
        & ((gm > 0.45) | ((gm > 0.30) & (df["d_gm"] >= 0.03))) & near_be & improving
    cat_b = pd.DataFrame({
        "new_exec": df["n_k8_502"].fillna(0) > 0,
        "delever": (df["net_debt_prior"] > 0) & ((df["net_cash"] * -1) < 0.85 * df["net_debt_prior"]),
        "capex_ramp": df["capex_int_ttm"] >= 1.5 * df["capex_int_hist_avg"],
        "seq_reaccel": (df["rev_qoq"] > 0.03) & (df["rev_accel"] > 0.05),
    })
    df["B_catalysts"] = cat_b.apply(lambda r: ",".join(k for k, v in r.items() if v), axis=1)
    cheap = ((df["ev_ebitda"] > 0) & (df["ev_ebitda"] < 7)) | ((df["ev_sales"] > 0) & (df["ev_sales"] < 0.8))
    df["B_pre"] = alive & mc.between(150e6, 5e9) & (df["ebitda_ttm"] > 0) & cheap & (df["B_catalysts"] != "")
    df["C_ok"] = alive & df["industry"].isin(C_SET) & mc.between(150e6, 10e9) & ((df["rev_growth_ttm"] > 0.15) | (df["rev_yoy_q0"] > 0.20)) \
        & ((df["rpo_growth"] >= df["rev_growth_ttm"]) | (df["d_gm"] > 0) | (df["defrev_growth"] > df["rev_growth_ttm"]))

    # --- P/S percentile for B candidates (5y monthly prices, batched) ---
    import yfinance as yf
    bt = df.loc[df["B_pre"], "symbol"].tolist()
    pxs = {}
    for i in range(0, len(bt), 40):
        chunk = bt[i:i + 40]
        d = yf_cached("px6y:" + ",".join(chunk), lambda: yf_retry(lambda: yf.download(chunk, period="6y", interval="1mo", auto_adjust=False, progress=False, threads=True)))
        if d is not None and not d.empty:
            cl = d["Close"] if isinstance(d.columns, pd.MultiIndex) else d[["Close"]].rename(columns={"Close": chunk[0]})
            for t in chunk:
                if t in cl: pxs[t] = cl[t].dropna()
        time.sleep(2)
    df["ps_pct_5y"] = np.nan; df["ps_hist"] = ""; df["ps_npts"] = 0
    for i, r in df[df["B_pre"]].iterrows():
        rec = jl(r["symbol"])
        if rec is None or r["symbol"] not in pxs: continue
        pct, n, info = ps_percentile(rec, pxs[r["symbol"]], r["mcap"])
        df.at[i, "ps_npts"] = n
        if pct is not None: df.at[i, "ps_pct_5y"] = pct; df.at[i, "ps_hist"] = json.dumps(info)
    df["B_ok"] = df["B_pre"] & (df["ps_pct_5y"] <= 0.20)
    df["arch_confirmed"] = df.apply(lambda r: "".join(a for a in "ABC" if r[f"{a}_ok"]), axis=1)
    counts["no_archetype_on_sec_data"] = X(alive & (df["arch_confirmed"] == ""), "fails_archetype_on_sec_data")

    surv = df[df["excl"] == ""].copy(); surv["survivor_utc"] = now()
    surv.to_csv(DATA / "survivors.csv", index=False)
    df[df["excl"] != ""][["symbol", "longName", "industry", "mcap", "excl", "flags"]].to_csv(DATA / "excluded.csv", index=False)
    bio_rows = df[df["excl"] == "high_risk_biotech_bucket"][["symbol", "longName", "industry", "mcap", "rev_ttm", "cash", "fcf_ttm", "runway_q"]]
    (ROOT / "high_risk_biotech.json").write_text(json.dumps({"note": "Binary single-asset biotech bucket - NOT part of main shortlist; not deep-dived.",
        "generated_utc": now(), "names": bio_rows.replace({np.inf: None}).to_dict("records")}, indent=1, default=str))
    funnel("s4_survival", fx_rates_yahoo=fxlog, input=len(df), yf_refreshed_stale=refreshed, gm_implausible=int(bad_gm.sum()), share_cagr_restored=restored, exclusions=counts, survivors=len(surv),
           archetype_counts={a: int(surv[f"{a}_ok"].sum()) for a in "ABC"}, b_pre=int(df["B_pre"].sum()),
           b_ps_computed=int(df["ps_pct_5y"].notna().sum()))
    print(counts); print("survivors", len(surv), {a: int(surv[f"{a}_ok"].sum()) for a in "ABC"}, "B_pre", int(df["B_pre"].sum()))

if __name__ == "__main__":
    main()
