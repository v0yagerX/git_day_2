"""Step 7: assemble shortlist.json (output contract), screen_report.md, and per-ticker SEC data packs for Stage 2.
Inputs: data/scored.csv, data/triage_candidates.csv, data/triage/{T}.json (press-release scan),
        data/triage/web_notes.json (orchestrator web triage), data/ibkr_prices.json (IBKR connector price checks)."""
import json, shutil, math
import numpy as np, pandas as pd
from common import *

PACK = DATA / "shortlist_enriched"; PACK.mkdir(exist_ok=True)

def fnum(x):
    if x is None: return None
    try:
        if isinstance(x, (float, np.floating)) and (math.isnan(x) or math.isinf(x)): return None
    except Exception: pass
    return float(x) if isinstance(x, (int, float, np.integer, np.floating)) else x

def snap(r, rec):
    m = rec["metrics"]; fu = rec["fetched_utc"]
    def S(k, alt_val=None, src=None, end=None):
        v = m.get(k)
        if isinstance(v, dict):
            return {"value": fnum(v.get("value")) if alt_val is None else fnum(alt_val), "source": src or v.get("source"),
                    "period_end": end or v.get("period_end"), "fetched_utc": fu}
        return {"value": fnum(alt_val), "source": src or "UNVERIFIED", "period_end": end, "fetched_utc": fu}
    yf_t = r.get("fetched_utc")
    out = {
        "price": {"value": fnum(r["regularMarketPrice"]), "source": "yfinance screener (Yahoo)", "fetched_utc": yf_t},
        "market_cap": {"value": fnum(r["mcap"]), "source": "yfinance screener (Yahoo)", "fetched_utc": yf_t},
        "enterprise_value": {"value": fnum(r["ev"]), "source": "derived: mkt cap + SEC debt - SEC cash & ST inv" + (" (debt from Yahoo)" if "DEBT_FROM_YF" in str(r.get("flags")) else ""), "fetched_utc": fu},
        "ttm_revenue": S("rev_ttm", r.get("rev_ttm")), "rev_growth_ttm": S("rev_growth_ttm"),
        "rev_yoy_latest_q": S("rev_yoy_q0", r.get("rev_yoy_q0")), "rev_accel_2q": S("rev_accel"),
        "gross_margin_ttm": S("gm_ttm", r.get("gm_ttm")), "gross_margin_ttm_prior": S("gm_ttm_prior", r.get("gm_ttm_prior")),
        "op_margin_ttm": S("opm_ttm", r.get("opm_ttm")), "op_margin_ttm_prior": S("opm_ttm_prior"),
        "fcf_ttm": S("fcf_ttm", r.get("fcf_ttm")), "fcf_margin_ttm": S("fcf_margin", r.get("fcf_margin")),
        "ebitda_ttm": S("ebitda_ttm"), "sbc_pct_rev": S("sbc_pct_rev"),
        "cash_and_st_inv": {"value": fnum((r.get("cash") or 0) + (0 if pd.isna(r.get("sti")) else r.get("sti"))), "source": (m.get("cash") or {}).get("source"), "period_end": m.get("bs_date"), "fetched_utc": fu},
        "total_debt": {"value": fnum(r.get("debt")), "source": "yfinance quarterly BS (SEC tags absent)" if "DEBT_FROM_YF" in str(r.get("flags")) else (m.get("debt") or {}).get("source"), "period_end": m.get("bs_date"), "fetched_utc": fu},
        "share_cagr": {"value": fnum(r.get("share_cagr")), "source": r.get("share_cagr_src"), "fetched_utc": fu},
        "diluted_shares_latest_q": S("dil_shares_q0"), "cover_page_shares": S("cover_shares"),
        "rpo": S("rpo"), "rpo_prior_year": S("rpo_prior"),
        "ev_sales": {"value": fnum(r.get("ev_sales")), "source": "derived"}, "ev_ebitda": {"value": fnum(r.get("ev_ebitda")), "source": "derived"},
        "insider_pct_gt10": {"value": bool(r.get("INS10")), "source": "yfinance screener pctheldinsider filter"},
        "insider_open_mkt_buyers_6m": {"value": fnum(r.get("insider_buyers_6m")), "usd": fnum(r.get("insider_buy_usd_6m")), "source": "yfinance insider_transactions (SEC Form 4 feed)"},
    }
    if r.get("arch") == "B" and isinstance(r.get("ps_hist"), str) and r.get("ps_hist"):
        out["ps_5y_percentile"] = {"value": fnum(r.get("ps_pct_5y")), "detail": json.loads(r["ps_hist"]), "source": "derived: Yahoo monthly closes x SEC diluted shares / SEC TTM revenue"}
    return out

def main():
    sc = pd.read_csv(DATA / "scored.csv"); tri = pd.read_csv(DATA / "triage_candidates.csv")
    notes = json.loads((DATA / "triage" / "web_notes.json").read_text())
    ibkr = json.loads((DATA / "ibkr_prices.json").read_text()) if (DATA / "ibkr_prices.json").exists() else {}
    rows = []
    for _, r in tri.iterrows():
        t = r["symbol"]; n = notes.get(t, {})
        # rank basis: headroom-aware triage_priority (= score x sqrt(min(ceiling,15)/10)) + bounded manual triage_adj
        adj = r["triage_priority"] + (3 if n.get("founder_led") else 0) + n.get("triage_adj", 0)
        rows.append((t, adj, n))
    rows.sort(key=lambda x: -x[1])
    adv = [x for x in rows if x[2].get("verdict") == "advance"]
    short = adv[:15]
    out = []
    for t, adj, n in short:
        r = sc[sc["symbol"] == t].iloc[0].to_dict()
        rec = json.loads((DATA / "enriched" / f"{t}.json").read_text())
        shutil.copy(DATA / "enriched" / f"{t}.json", PACK / f"{t}.json")
        pr = DATA / "triage" / f"{t}.json"
        if pr.exists(): shutil.copy(pr, PACK / f"{t}_press_release_scan.json")
        flags = [f for f in str(r.get("flags", "")).split(";") if f and f != "nan"] + [p for p in str(r.get("penalties", "")).split(";") if p and p != "nan"]
        for k in ("flag_refi", "flag_dilution", "flag_sbc", "flag_atm", "flag_auditor_401", "flag_mna", "flag_mcap_mismatch"):
            if r.get(k) is True: flags.append(k.upper())
        ib = ibkr.get(t)
        if ib and ib.get("last"):
            ib = {**ib, "yf_price": r["regularMarketPrice"], "divergence_pct": round(100 * (ib["last"] / r["regularMarketPrice"] - 1), 2)}
            if abs(ib["divergence_pct"]) > 2: flags.append("PRICE_DIVERGENCE_GT2PCT")
        out.append({
            "ticker": t, "name": r.get("longName"), "archetype": r["arch"], "archetypes_qualified": r.get("arch_confirmed"),
            "sector": r.get("sector"), "industry": r.get("industry"), "cik": int(r["cik"]),
            "score": round(float(r["score"]), 1), "triage_priority": round(float(r["triage_priority"]), 1),
            "triage_adj": n.get("triage_adj", 0), "rank_score": round(adj, 1), "score_breakdown": json.loads(r["breakdown"]),
            "bull_ceiling_5y": {"value": round(float(r["bull_ceiling_5y"]), 2), "detail": json.loads(r["bull_ceiling_detail"]),
                                "note": "Stage-1 screening gate only (generous assumptions); Stage 2 must rebuild the bridge"},
            "high_risk_bucket": bool(n.get("high_risk", False)),
            "snapshot": snap(r, rec), "flags": sorted(set(flags)),
            "catalyst_hint": n.get("catalyst"), "catalyst_timing": n.get("catalyst_timing"), "red_flags_found": n.get("red_flags", []),
            "founder_led": n.get("founder_led"), "reason": n.get("reason"), "triage_sources": n.get("sources", []),
            "ibkr_price_check": ib, "sec_data_pack": f"01_screen/data/shortlist_enriched/{t}.json",
        })
    meta = {"generated_utc": now(), "run": "10x pipeline Stage 1", "n": len(out),
            "rank_basis": "triage_priority (score x sqrt(min(bull_ceiling,15)/10)) + triage_adj (-5..+5, web-triage evidence)",
            "method": "See 01_screen/STAGE1_PLAN.md and screen_report.md; funnel in funnel_log.json",
            "units": "fractions (0.25 = 25%); currency USD unless noted"}
    (ROOT / "shortlist.json").write_text(json.dumps({"meta": meta, "candidates": out}, indent=1, default=str))
    dropped = [{"ticker": t, "verdict": n.get("verdict"), "category": n.get("category"), "reason": n.get("reason"),
                "sources": n.get("sources", [])} for t, _, n in rows if n.get("verdict") != "advance"]
    (DATA / "triage" / "dropped_in_triage.json").write_text(json.dumps(dropped, indent=1))
    funnel("s7_shortlist", shortlisted=len(out), triage_dropped=len(dropped))
    print("shortlist", [c["ticker"] for c in out])

if __name__ == "__main__":
    main()
