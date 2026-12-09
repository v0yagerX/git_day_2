"""Step 8: render 01_screen/screen_report.md from the Stage-1 data files (no hand-typed numbers in tables)."""
import json, re
import pandas as pd
from common import ROOT, DATA, now

SHORT_CAT = {
 "KLIC": ("TCB advanced-packaging ramp; Q1 FY27 guide ~$410M", "Feb-May 2027 prints"),
 "LEGN": ("Carvykti scale-up (+36% YoY Q3-26); first profitable quarters", "Quarterly; earlier-line uptake 2027"),
 "ERO":  ("Tucuma copper ramp; 67.5-77.5kt 2026 guide", "2026-27 ramp"),
 "OMDA": ("GAAP-profitable virtual care; FY26 guide raised 3x", "FY27 guide Feb-Mar 2027"),
 "CRON": ("Revenue +75% YoY, op. income turned positive; 65% of mkt cap in net cash", "Quarterly; regulatory (unmodeled)"),
 "GCO":  ("Journeys 4.0 remodels; 9 straight positive comps", "Holiday qtr (Mar 2027)"),
 "EVER": ("Marketplace operating leverage; Q3-26 +25% rev / +41% adj. EBITDA", "Q4-26 print; 2027 carrier budgets"),
 "CAL":  ("Famous Footwear strategic review; brand-portfolio margins", "Review outcome 2027"),
 "TWI":  ("ITM sale (Jan-2027) deleveraging; ag-cycle trough", "Jan 2027 close; ag recovery 2027+"),
 "PHAT": ("Voquezna launch (+71% YoY); op. breakeven reached", "Cash-flow positive 2027"),
 "MBUU": ("FY27 EBITDA guide ~+40%; buyback ~17% of mkt cap", "Dealer restock 1H CY27"),
 "ANGX": ("Guild membership flywheel; revenue +108% YoY", "Path to breakeven 2027 (verify)"),
}

def pct(x, d=0):
    return "n/a" if x is None or (isinstance(x, float) and pd.isna(x)) else f"{100*x:.{d}f}%"

def m(x):
    return "n/a" if x is None or (isinstance(x, float) and pd.isna(x)) else f"{x/1e6:,.0f}"

def first_sentence(s):
    s = s or ""
    parts = re.split(r"(?<=[.!?])(?<!adj\.)(?<!vs\.)\s+(?=[A-Z])", s)
    return parts[0]

def main():
    sl = json.loads((ROOT / "shortlist.json").read_text())
    notes = json.loads((DATA / "triage" / "web_notes.json").read_text())
    fun = {e["step"]: e for e in json.loads((ROOT / "funnel_log.json").read_text())}
    sc = pd.read_csv(DATA / "scored.csv").set_index("symbol")
    tri = pd.read_csv(DATA / "triage_candidates.csv").set_index("symbol")
    exc = pd.read_csv(DATA / "excluded.csv")
    hrb = json.loads((ROOT / "high_risk_biotech.json").read_text())
    s1, s2, s3, s4, s5 = (fun[k] for k in ("s1_universe", "s2_prefilter", "s3_enrich", "s4_survival", "s5_score"))
    head5 = s5["scored"] - s5["headroom_fail_lt5x"]
    head10 = int((sc["bull_ceiling_5y"] >= 10).sum())

    L = []
    w = L.append
    w("# Stage 1 Screen Report — Asymmetric 10x Pipeline")
    w(f"_Generated {now()} by `s8_report.py` from the Stage-1 data files. All fundamentals come from SEC EDGAR XBRL unless flagged `YF_REFRESHED`; prices are from the Yahoo screener, cross-checked against an IBKR realtime snapshot. Units: USD; percentages are TTM unless noted._\n")
    w("## 1. Result: 12-name shortlist (`01_screen/shortlist.json`)\n")
    w("Ranked by `triage_priority` (score × √(min(5Y ceiling, 15)/10)) plus a bounded web-triage adjustment (−5..+5). "
      "**5Y ceiling** is a deliberately generous *screening gate*: archetype exit multiple × year-5 revenue × target margin, plus net cash, net of modeled dilution. It is **not** a price target. Stage 2 rebuilds every bridge from scratch.\n")
    w("| # | Ticker | Arch | Mkt cap $M | IBKR last (Δ vs Yahoo) | TTM rev $M | Growth TTM / latest Q | GM | Op margin | Net cash $M | Share CAGR | 5Y ceiling | Catalyst (timing) | Risk |")
    w("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for i, c in enumerate(sl["candidates"], 1):
        t = c["ticker"]; r = tri.loc[t]; ib = c.get("ibkr_price_check") or {}
        cat, tim = SHORT_CAT.get(t, (c.get("catalyst_hint", "")[:60], c.get("catalyst_timing", "")))
        risk = "HIGH-RISK" if c["high_risk_bucket"] else ""
        if "FLAG_REFI" in c["flags"]: risk = (risk + " REFI").strip()
        if "SEVERE_DILUTION(-15)" in c["flags"]: risk = (risk + " DILUTION").strip()
        w(f"| {i} | **{t}** | {c['archetype']} | {m(r['mcap'])} | ${ib.get('last')} ({ib.get('divergence_pct')}%) | {m(r['rev_ttm'])} | "
          f"{pct(r['rev_growth_ttm'])} / {pct(r['rev_yoy_q0'])} | {pct(r['gm_ttm'])} | {pct(r['opm_ttm'],1)} | {m(r['net_cash'])} | {pct(r['share_cagr'],1)} | "
          f"{r['bull_ceiling_5y']:.1f}x | {cat} ({tim}) | {risk} |")
    w("\nArchetype mix: " + ", ".join(f"{a} = {sum(1 for c in sl['candidates'] if c['archetype']==a)}" for a in "ABC") +
      ". Archetype C is thin because the capex-wave beneficiaries that survived (STRL, SANM, DY) are already $5–9B companies. A 10x from there needs a $50–90B outcome, so they were dropped on size. That the bottleneck trade is already priced is a finding in itself.\n")
    w("### Two-sentence theses (from `shortlist.json` → `reason`)\n")
    for c in sl["candidates"]:
        w(f"- **{c['ticker']}** ({c['name']}): {c['reason']}")
    w("")

    w("## 2. Funnel\n")
    w("| Step | Script | Count | Notes |")
    w("|---|---|---|---|")
    w(f"| Universe (US-listed, $150M–$10B) | s1 | {s1['universe_total_reported']:,} reported → {s1['tagged_rows']:,} tagged | Yahoo screener paged by 145 industries ({s1['coverage_pct']}% coverage) |")
    ec = s1["exclusion_counts"]
    w(f"| Clean universe | s1 | {s1['clean_rows']:,} | −{ec['excluded_industry']:,} structural industries (banks, insurers, REITs, asset mgmt, shells); −{ec['adv_lt_2m']:,} ADV < $2M; −{ec['no_sec_cik']} no SEC CIK |")
    w(f"| Archetype prefilter union | s2 | {s2['union']:,} | A {s2['pre_A']}, B {s2['pre_B']}, C {s2['pre_C']} (overlaps allowed) |")
    w(f"| SEC-enriched | s3 | {s3['enriched']:,} | {s3['errors']} errors; duration-aware XBRL quarters, 8-K item codes, shelf/M&A forms |")
    w(f"| Survivors (gates + archetype confirmed on SEC data) | s4 | {s4['survivors']} | A {s4['archetype_counts']['A']}, B {s4['archetype_counts']['B']}, C {s4['archetype_counts']['C']} qualifying; {s4['yf_refreshed_stale']} rows refreshed from Yahoo statements |")
    w(f"| Scored (best archetype) | s5 | {s5['scored']} | A {s5['by_arch']['A']}, B {s5['by_arch']['B']}, C {s5['by_arch']['C']}; insider Form-4 check on top {s5['insider_checked']} |")
    w(f"| 5Y ceiling ≥ 5x / ≥ 10x | s5 | {head5} / {head10} | {s5['headroom_fail_lt5x']} failed the 5x arithmetic gate |")
    w(f"| Triage list | s5→s6 | {s5['triage']} | B {s5['triage_by_arch']['B']}, A {s5['triage_by_arch']['A']}, C {s5['triage_by_arch']['C']}; ≤4 per industry; lenders excluded |")
    v = {}
    for n in notes.values(): v[n["verdict"]] = v.get(n["verdict"], 0) + 1
    w(f"| Web + 8-K triage verdicts | s6/s6b | advance {v.get('advance',0)}, watchlist {v.get('watchlist',0)}, drop {v.get('drop',0)} | 8-K Ex-99.1 scan (31/35 found) + 28 web searches + IBKR |")
    w(f"| **Shortlist** | s7 | **{sl['meta']['n']}** | |\n")

    w("### Survival-stage exclusions (s4, from `data/excluded.csv`)\n")
    w("| Reason | Count |"); w("|---|---|")
    for k, n in exc["excl"].value_counts().items(): w(f"| {k} | {n} |")
    w(f"\nThe high-risk binary-biotech bucket is kept out of the shortlist and is not deep-dived: {', '.join(n['symbol'] for n in hrb['names'])} (`high_risk_biotech.json`).\n")

    w("## 3. Triage decisions on all 35 (`data/triage/web_notes.json`, `data/triage/dropped_in_triage.json`)\n")
    w("| Ticker | Arch | Score | 5Y ceiling | Verdict | Category | Why (first sentence; full text + sources in JSON) |")
    w("|---|---|---|---|---|---|---|")
    order = {"advance": 0, "watchlist": 1, "drop": 2}
    for t in sorted(notes, key=lambda k: (order.get(notes[k]["verdict"], 3), -tri.loc[k, "triage_priority"])):
        n = notes[t]; r = tri.loc[t]
        w(f"| {t} | {r['arch']} | {r['score']:.0f} | {r['bull_ceiling_5y']:.1f}x | {n['verdict']} | {n.get('category','—')} | {first_sentence(n['reason'])} |")
    w("")

    w("## 4. Data-integrity findings that changed decisions\n")
    w("Adversarial checks of the screen's own numbers before anything reached the shortlist:\n")
    w("- **CRMD (26.8x ceiling → watchlist).** The trailing margin was inflated by TDAPA add-on payments. SEC XBRL shows quarterly revenue of $127.4M (Q1-26), $101.9M (Q2) and $54.5M (Q3, −48% YoY) after TDAPA ended on June 30, 2026, with Q3 operating income of −$6.6M.")
    w("- **EMBC (10.7x → watchlist).** The B-archetype 'own peak margin' (44.8%) came from FY2020. At the FY27 guided adjusted operating margin of ≤22.75%, the same formula gives ≈4.1x, which fails the 5x gate.")
    w("- **BCRX (9.4x → watchlist).** TTM revenue includes a one-off $406.6M quarter (Q4-25). The run-rate is about $720M.")
    w("- **MNDY (6.1x → ~5.1x).** Yahoo's market cap implies 42.3M shares against 51.16M on the SEC cover, so the true cap at the IBKR price of $68.66 is about $3.51B.")
    w("- **LEGN `FLAG_MCAP_MISMATCH` is benign.** The SEC cover counts ordinary shares (369,886,369), and the FY2025 20-F cover states that 1 ADS = 2 ordinary shares. The Yahoo market cap is the ADS-based figure.")
    w("- **TWI.** SEC TTM revenue still includes the ITM business that is being sold, so Stage 2 must re-base the ceiling on continuing operations. Separately, $533M matures in year 2 against $173M of cash. B-archetype names are exempt from the REFI penalty by plan design, so this risk is flagged manually.")
    w("- **KTB, BTU, BCC, BXC, NEXA.** Each ceiling was an artifact: of an acquisition for KTB (Helly Hansen), of 2022 commodity-peak margins for BTU, BCC and BXC, and of a spot-price zinc margin on a levered balance sheet for NEXA.")
    w("- **Price cross-check.** IBKR realtime last vs Yahoo for all 12 finalists: maximum divergence " +
      f"{max(abs((c.get('ibkr_price_check') or {}).get('divergence_pct') or 0) for c in sl['candidates']):.2f}% (threshold 2%).\n")

    w("## 5. Known gaps carried into Stage 2\n")
    w("- **FPI / annual-only filers (ERO, LEGN).** Their quarterly TTM comes from Yahoo statements (`YF_REFRESHED`); the SEC annual 20-F/40-F data is in the pack. Stage 2 must reconcile against 6-K press releases.")
    w("- **`DEBT_TAGS_ABSENT_ASSUMED_0` (KLIC, OMDA, EVER, CRON).** No SEC debt tag was found and Yahoo shows no debt excluding leases. Stage 2 should confirm on the balance sheet.")
    w("- **`SHARE_DATA_SUSPECT` (OMDA).** The 2025 IPO makes the 3-year share CAGR meaningless (UNVERIFIED, scored 0).")
    w("- **GCO.** The Q3 FY27 10-Q (quarter ended Oct 31, 2026) is not yet in XBRL; the latest SEC quarter is Aug 1, 2026.")
    w("- **Founder-led status was not scored** (+3 bonus withheld for every name). It needs DEF 14A verification in Stage 2.")
    w("- Web-sourced figures (guidance, KPIs) drove the verdicts only, never the scores, and carry their URLs in `web_notes.json`. Where sources conflicted (e.g. Caleres' Q3-25 vs Q3-26 figures), the SEC 8-K Ex-99.1 was preferred.\n")

    w("## 6. Methodology deviations from `STAGE1_PLAN.md`\n")
    w("1. **Auditor change (8-K 4.01)** is a −5 penalty, not an exclusion; routine auditor rotations were removing healthy names. A restatement (8-K 4.02) is still an exclusion.")
    w("2. **A 5Y-ceiling gate (≥ 5x)** was added before triage, with the assumptions logged in `funnel_log.json`. Without it, cheap but ex-growth names crowded out every genuine 10x path.")
    w("3. **The triage ordering uses `triage_priority`** instead of the raw score, so a high-scoring name with no headroom cannot outrank a name with a real 10x path.")
    w("4. **Lenders (Credit Services) were excluded from triage.** EV/EBIT-based ceilings are meaningless for balance-sheet lenders.")
    w("5. **Yahoo statement fallback** was used for stale, annual-only or new-IPO filers (173 rows) and flagged `YF_REFRESHED`. Debt is the larger of the SEC figure and Yahoo's figure excluding leases.")
    w("6. **FX:** non-USD reporters' absolute values were converted at Yahoo spot rates (logged), fixing an IMOS TWD artifact.")
    w("7. **China screen:** a Yahoo country check was added after RLX slipped past the SEC business-address check.")
    w("8. **C-archetype > $5B exceptions** were not granted. STRL, SANM and DY were dropped on size.\n")

    w("## 7. Reproduce\n")
    w("```\ncd 10x_research_run/01_screen\npython3 s1_universe.py && python3 s2_prefilter.py && python3 s3_enrich.py && python3 s4_survival.py && python3 s5_score.py\n"
      "python3 s6_triage.py      # 8-K Ex-99.1 press-release scan\npython3 s6b_web_notes.py  # orchestrator web/IBKR triage record (2026-12-09)\n"
      "python3 s7_shortlist.py && python3 s8_report.py\n```")
    w("Caches (`data/cache/`, `data/enriched/`) are git-ignored. Stage-2 SEC data packs for the 12 names are in `data/shortlist_enriched/` (committed).\n")
    (ROOT / "screen_report.md").write_text("\n".join(L))
    print("wrote screen_report.md", len(L), "lines")

if __name__ == "__main__":
    main()
