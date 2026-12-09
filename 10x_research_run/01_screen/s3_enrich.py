"""Step 3: SEC EDGAR enrichment for every prefiltered name.
- companyfacts (XBRL, as-reported): duration-aware quarterly series (direct 3M facts, else derived from YTD cumulatives
  sharing a start date; Q4 = FY - 9M), TTM metrics, latest balance sheet (only facts dated at the latest BS date, to
  avoid stale tags), RPO, AR, inventory, diluted shares 3y CAGR, debt maturities.
- submissions: SIC, business-address country, filing recency, 8-K items (4.01/4.02/5.02/1.01), shelf/ATM forms,
  M&A forms.
Outputs: data/enriched/{TICKER}.json (full detail incl. quarterly series for Stage 2 reuse), data/enriched.csv (flat)."""
import json, sys, math, datetime as dt
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
import pandas as pd
from common import *

OUTDIR = DATA / "enriched"; OUTDIR.mkdir(exist_ok=True)
D = lambda s: dt.date.fromisoformat(s)
TODAY = dt.date.today()

FAM = {  # concept families (us-gaap first, then ifrs-full)
    "rev":   (["RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues", "RevenueFromContractWithCustomerIncludingAssessedTax",
               "SalesRevenueNet", "SalesRevenueGoodsNet", "SalesRevenueServicesNet", "RevenuesNetOfInterestExpense", "RevenueNet"],
              ["Revenue", "RevenueFromContractsWithCustomers"]),
    "cogs":  (["CostOfRevenue", "CostOfGoodsAndServicesSold", "CostOfGoodsSold", "CostOfServices",
               "CostOfGoodsAndServiceExcludingDepreciationDepletionAndAmortization"], ["CostOfSales"]),
    "gp":    (["GrossProfit"], ["GrossProfit"]),
    "opinc": (["OperatingIncomeLoss"], ["ProfitLossFromOperatingActivities"]),
    "ni":    (["NetIncomeLoss", "ProfitLoss"], ["ProfitLoss"]),
    "ocf":   (["NetCashProvidedByUsedInOperatingActivities", "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"],
              ["CashFlowsFromUsedInOperatingActivities"]),
    "capex": (["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets", "PaymentsForCapitalImprovements",
               "PaymentsToAcquireOilAndGasPropertyAndEquipment", "PaymentsToAcquireOilAndGasProperty", "PaymentsToAcquireMiningAssets"],
              ["PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities"]),
    "capsw": (["PaymentsToDevelopSoftware"], []),
    "sbc":   (["ShareBasedCompensation", "AllocatedShareBasedCompensationExpense"], ["AdjustmentsForSharebasedPayments"]),
    "da":    (["DepreciationDepletionAndAmortization", "DepreciationAndAmortization", "DepreciationAmortizationAndAccretionNet", "Depreciation"],
              ["DepreciationAndAmortisationExpense", "AdjustmentsForDepreciationAndAmortisationExpense"]),
    "intexp": (["InterestExpense", "InterestExpenseNonoperating", "InterestExpenseDebt"], ["InterestExpense", "FinanceCosts"]),
    "dil_sh": (["WeightedAverageNumberOfDilutedSharesOutstanding"], ["WeightedAverageNumberOfSharesOutstandingDiluted"]),
}
INST = {
    "cash":  (["CashAndCashEquivalentsAtCarryingValue", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents", "Cash"], ["CashAndCashEquivalents"]),
    "sti":   (["ShortTermInvestments", "MarketableSecuritiesCurrent", "AvailableForSaleSecuritiesDebtSecuritiesCurrent",
               "HeldToMaturitySecuritiesCurrent", "OtherShortTermInvestments"], ["CurrentInvestments"]),
    "assets": (["Assets"], ["Assets"]),
    "equity": (["StockholdersEquity"], ["Equity"]),
    "rpo":   (["RevenueRemainingPerformanceObligation"], []),
    "defrev": (["ContractWithCustomerLiability", "ContractWithCustomerLiabilityCurrent", "DeferredRevenueCurrent", "DeferredRevenue"], ["ContractLiabilities"]),
    "ar":    (["AccountsReceivableNetCurrent", "ReceivablesNetCurrent"], ["TradeAndOtherCurrentReceivables"]),
    "inv":   (["InventoryNet"], ["Inventories"]),
    "due12": (["LongTermDebtMaturitiesRepaymentsOfPrincipalInNextTwelveMonths"], []),
    "due24": (["LongTermDebtMaturitiesRepaymentsOfPrincipalInYearTwo"], []),
}
DEBT_TAGS = (["LongTermDebt", "LongTermDebtNoncurrent", "LongTermDebtCurrent", "ShortTermBorrowings", "DebtCurrent",
              "ConvertibleNotesPayable", "ConvertibleNotesPayableCurrent", "ConvertibleDebtNoncurrent", "ConvertibleDebtCurrent",
              "LongTermDebtAndCapitalLeaseObligations", "LongTermDebtAndCapitalLeaseObligationsCurrent", "LinesOfCreditCurrent",
              "SeniorNotes", "NotesPayable", "SecuredDebt", "LongTermLineOfCredit", "FinanceLeaseLiability"],
             ["Borrowings", "NoncurrentPortionOfNoncurrentBorrowings", "CurrentPortionOfNoncurrentBorrowings",
              "CurrentBorrowingsAndCurrentPortionOfNoncurrentBorrowings", "NoncurrentBorrowings", "CurrentBorrowings"])

def adjust_splits(entries):
    """Detect stock splits from periods re-reported with a different share value (ratio >1.4 or <0.7) and
    restate pre-split facts. Returns (adjusted_entries, events)."""
    byk = defaultdict(list)
    for e in entries: byk[(e.get("start"), e["end"])].append((e["filed"], e["val"]))
    ev = []
    for lst in byk.values():
        lst.sort()
        for (f1, v1), (f2, v2) in zip(lst, lst[1:]):
            if v1 and v2 and v1 > 0 and v2 > 0 and (v2 / v1 > 1.4 or v2 / v1 < 0.7): ev.append((f2, v2 / v1))
    if not ev: return entries, []
    clusters = []  # (boundary_filed, ratio)
    for f2, r in sorted(ev):
        for i, (b, rr) in enumerate(clusters):
            if abs(r / rr - 1) < 0.08 and abs((D(f2) - D(b)).days) < 400: clusters[i] = (min(b, f2), rr); break
        else: clusters.append((f2, r))
    out = []
    for e in entries:
        fac = 1.0
        for b, r in clusters:
            if e["filed"] < b: fac *= r
        out.append({**e, "val": e["val"] * fac} if fac != 1.0 else e)
    return out, clusters

def _entries(facts, ns, concept, unit_pref=("USD", "shares")):
    c = facts.get(ns, {}).get(concept)
    if not c: return []
    for u in unit_pref:
        if u in c["units"]:
            ent = c["units"][u]
            if u == "shares":
                ent, _ = adjust_splits(ent)
            return ent
    return list(c["units"].values())[0]

def quarterly(entries):
    """end_date -> (value, how). Direct 3M facts preferred; else derived from same-start cumulative pairs."""
    by = {}
    for e in entries:
        if "start" not in e or e.get("form", "").startswith("8-K"): continue
        k = (e["start"], e["end"])
        if k not in by or e["filed"] > by[k]["filed"]: by[k] = e
    q = {}
    for (s, e), x in by.items():
        if 80 <= (D(e) - D(s)).days <= 100: q[e] = (x["val"], "3M")
    g = defaultdict(list)
    for (s, e), x in by.items(): g[s].append((e, x["val"]))
    for s, lst in g.items():
        lst.sort()
        for i in range(1, len(lst)):
            (ep, vp), (ec, vc) = lst[i - 1], lst[i]
            if 80 <= (D(ec) - D(ep)).days <= 100 and ec not in q and (D(ep) - D(s)).days >= 80:
                q[ec] = (vc - vp, "YTDdiff")
    return dict(sorted(q.items()))

def shares_q(entries):
    """Share counts are NOT additive: per period end take the fact whose duration is closest to 3 months
    (YTD weighted-average is an acceptable approximation); never difference."""
    best = {}
    for e in entries:
        if "start" not in e: continue
        dur = (D(e["end"]) - D(e["start"])).days
        if dur < 60 or dur > 380: continue
        k = e["end"]; key = (abs(dur - 91), e["filed"] * -1 if False else 0)
        cur = best.get(k)
        if cur is None or abs(dur - 91) < cur[0] or (abs(dur - 91) == cur[0] and e["filed"] > cur[1]):
            best[k] = (abs(dur - 91), e["filed"], e["val"])
    return {k: (v[2], "shares") for k, v in sorted(best.items()) if v[2] and v[2] > 0}

def annual(entries):
    by = {}
    for e in entries:
        if "start" not in e: continue
        if 350 <= (D(e["end"]) - D(e["start"])).days <= 380:
            if e["end"] not in by or e["filed"] > by[e["end"]]["filed"]: by[e["end"]] = e
    return {k: v["val"] for k, v in sorted(by.items())}

def fam_series(facts, fam, kind="q"):
    """Pick the concept whose most recent period is latest; fill older gaps from others if levels agree within 5%."""
    us, ifrs = fam
    cands = []
    for ns, lst in (("us-gaap", us), ("ifrs-full", ifrs)):
        for c in lst:
            ent = _entries(facts, ns, c)
            if not ent: continue
            if kind == "q": s = shares_q(ent) if fam is FAM.get("dil_sh") else quarterly(ent)
            else: s = annual(ent)
            if s: cands.append((max(s), len(s), f"{ns}:{c}", s))
    if not cands: return {}, None
    cands.sort(key=lambda t: (t[0], t[1]), reverse=True)
    _, _, name, base = cands[0]; base = dict(base)
    for _, _, n2, s2 in cands[1:]:
        V = lambda x: x[0] if isinstance(x, tuple) else x
        common = [k for k in s2 if k in base and V(base[k])]
        if common and all(abs(V(s2[k]) / V(base[k]) - 1) < 0.05 for k in common):
            for k, v in s2.items(): base.setdefault(k, v)
    return dict(sorted(base.items())), name

def inst_latest(facts, fam, at=None, tol_days=5):
    best = None
    for ns, lst in (("us-gaap", fam[0]), ("ifrs-full", fam[1])):
        for c in lst:
            for e in _entries(facts, ns, c):
                if "start" in e: continue
                if at and abs((D(e["end"]) - D(at)).days) > tol_days: continue
                if best is None or (e["end"], e["filed"]) > (best[0]["end"], best[0]["filed"]): best = (e, f"{ns}:{c}")
    return best

def inst_series(facts, fam):
    out = {}
    for ns, lst in (("us-gaap", fam[0]), ("ifrs-full", fam[1])):
        for c in lst:
            for e in _entries(facts, ns, c):
                if "start" in e: continue
                if e["end"] not in out or e["filed"] > out[e["end"]][1]: out[e["end"]] = (e["val"], e["filed"])
            if out: return {k: v[0] for k, v in sorted(out.items())}, f"{ns}:{c}"
    return {}, None

def chain(q, n):
    """Last n consecutive quarters (gaps 80-100d) as list of (end, val), newest last; None if broken."""
    ks = sorted(q)
    if len(ks) < n: return None
    tail = ks[-n:]
    for a, b in zip(tail, tail[1:]):
        if not 80 <= (D(b) - D(a)).days <= 100: return None
    return [(k, q[k][0] if isinstance(q[k], tuple) else q[k]) for k in tail]

def ttm_at(q, end):
    ks = [k for k in sorted(q) if k <= end]
    if len(ks) < 4: return None
    tail = ks[-4:]
    if tail[-1] != end: return None
    for a, b in zip(tail, tail[1:]):
        if not 80 <= (D(b) - D(a)).days <= 100: return None
    return sum(q[k][0] for k in tail)

def find_near(keys, target, tol=25):
    best = None
    for k in keys:
        d = abs((D(k) - target).days)
        if d <= tol and (best is None or d < best[1]): best = (k, d)
    return best[0] if best else None

def M(v, src, end=None, **kw):
    return {"value": v, "source": src, "period_end": end, **kw}

def enrich(row):
    t, cik = row["symbol"], int(row["cik"])
    fp = OUTDIR / f"{t}.json"
    if fp.exists(): return json.loads(fp.read_text())
    fetched = now()
    sub = sec_json(f"https://data.sec.gov/submissions/CIK{cik:010d}.json")
    cf = sec_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json")
    rec = {"ticker": t, "cik": cik, "fetched_utc": fetched, "metrics": {}, "flags": [], "series": {}}
    m = rec["metrics"]
    # ---------- submissions ----------
    if sub:
        biz = (sub.get("addresses") or {}).get("business") or {}
        rec["sec_name"] = sub.get("name"); rec["sic"] = sub.get("sic"); rec["sic_desc"] = sub.get("sicDescription")
        rec["biz_country"] = biz.get("stateOrCountryDescription") or biz.get("stateOrCountry")
        rec["state_inc"] = sub.get("stateOfIncorporationDescription") or sub.get("stateOfIncorporation")
        r = sub["filings"]["recent"]
        F = list(zip(r["form"], r["filingDate"], r.get("items", [""] * len(r["form"])), r["accessionNumber"], r["primaryDocument"]))
        dago = lambda n: (TODAY - dt.timedelta(days=n)).isoformat()
        periodic = [f for f in F if f[0] in ("10-Q", "10-K", "20-F", "40-F", "10-K/A", "10-Q/A")]
        rec["last_periodic"] = periodic[0][1] if periodic else None
        rec["last_periodic_form"] = periodic[0][0] if periodic else None
        rec["is_fpi"] = any(f[0] in ("20-F", "40-F") for f in F[:200])
        k8 = [f for f in F if f[0] in ("8-K", "8-K/A")]
        it = lambda code, days: [f[1] for f in k8 if f[1] >= dago(days) and code in (f[2] or "").split(",")]
        rec["k8_402_12m"] = it("4.02", 365); rec["k8_401_12m"] = it("4.01", 365)
        rec["k8_502_18m"] = it("5.02", 548); rec["k8_101_12m"] = it("1.01", 365)
        rec["k8_earnings"] = [(f[1], f[3], f[4]) for f in k8 if "2.02" in (f[2] or "")][:3]
        rec["shelf_24m"] = [(f[0], f[1]) for f in F if f[0] in ("S-3", "S-3ASR", "424B5", "S-1", "F-3", "F-3ASR", "S-3/A") and f[1] >= dago(730)]
        rec["mna_9m"] = [(f[0], f[1]) for f in F if f[0] in ("PREM14A", "DEFM14A", "SC 14D9", "SC TO-T", "SC 13E3", "425", "S-4") and f[1] >= dago(270)]
        rec["form4_6m"] = sum(1 for f in F if f[0] == "4" and f[1] >= dago(183))
    if not cf:
        rec["flags"].append("NO_XBRL"); fp.write_text(json.dumps(rec, default=str)); return rec
    facts = cf["facts"]
    # ---------- quarterly flows ----------
    S = {}
    for k, fam in FAM.items():
        s, name = fam_series(facts, fam, "q"); S[k] = (s, name)
    A = {k: fam_series(facts, FAM[k], "a") for k in FAM}
    TT = ttm_at; mode = "Q"
    rq = S["rev"][0]
    q_ok = bool(rq) and ttm_at(rq, max(rq)) is not None
    a_latest = max(A["rev"][0]) if A["rev"][0] else None
    if (not q_ok and a_latest) or (q_ok and a_latest and a_latest > max(rq)):
        mode = "A"; rec["flags"].append("ANNUAL_ONLY")
        S = {k: ({e: (v, "FY") for e, v in A[k][0].items()}, A[k][1]) for k in FAM}
        TT = lambda s_, end: (s_[end][0] if end in s_ else None)
    rec["period_mode"] = mode
    rev, rname = S["rev"]
    # gross profit: tagged GP, else rev - cogs
    gp, gname = S["gp"]
    if not gp and S["cogs"][0]:
        gp = {k: (rev[k][0] - v[0], "rev-cogs") for k, v in S["cogs"][0].items() if k in rev}; gname = f"rev - {S['cogs'][1]}"
    rec["series"] = {k: {e: v[0] for e, v in list(S[k][0].items())[-16:]} for k in S if S[k][0]}
    rec["series"]["gp"] = {e: v[0] for e, v in list(gp.items())[-16:]}
    rec["series_src"] = {k: S[k][1] for k in S}; rec["series_src"]["gp"] = gname
    rec["annual"] = {k: dict(list(v[0].items())[-6:]) for k, v in A.items() if v[0]}
    if not rev:
        rec["flags"].append("NO_REVENUE_SERIES")
    else:
        q0 = max(rev); m["q0_end"] = q0
        r_ttm = TT(rev, q0)
        prior_end = find_near(rev.keys(), D(q0) - dt.timedelta(days=365))
        r_ttm_p = TT(rev, prior_end) if prior_end else None
        m["rev_ttm"] = M(r_ttm, f"SEC XBRL {rname}", q0)
        m["rev_ttm_prior"] = M(r_ttm_p, f"SEC XBRL {rname}", prior_end)
        m["rev_growth_ttm"] = M((r_ttm / r_ttm_p - 1) if r_ttm and r_ttm_p and r_ttm_p > 0 else None, "derived", q0)
        # quarterly YoY for last 4 quarters
        yoy = []
        for e in (sorted(rev)[-4:] if mode == "Q" else []):
            pe = find_near(rev.keys(), D(e) - dt.timedelta(days=364))
            yoy.append((e, rev[e][0] / rev[pe][0] - 1 if pe and rev[pe][0] and rev[pe][0] > 0 else None))
        m["rev_yoy_last4q"] = M(yoy, "derived from SEC XBRL quarterly", q0)
        lastq = [y for _, y in yoy if y is not None]
        m["rev_yoy_q0"] = M(lastq[-1] if lastq else None, "derived", q0)
        m["rev_accel"] = M((lastq[-1] - lastq[-3]) if len(lastq) >= 3 else None, "q0 YoY minus q-2 YoY", q0)
        ks = sorted(rev)
        m["rev_qoq"] = M(rev[ks[-1]][0] / rev[ks[-2]][0] - 1 if mode == "Q" and len(ks) >= 2 and rev[ks[-2]][0] else None, "derived", q0)
        def ratio_ttm(num, end):
            if not num: return None
            a = TT(num, end); b = TT(rev, end)
            return a / b if a is not None and b else None
        m["gm_ttm"] = M(ratio_ttm(gp, q0), f"SEC XBRL {gname}", q0)
        m["gm_ttm_prior"] = M(ratio_ttm(gp, prior_end) if prior_end else None, f"SEC XBRL {gname}", prior_end)
        opi = S["opinc"][0]
        m["opm_ttm"] = M(ratio_ttm(opi, q0), f"SEC XBRL {S['opinc'][1]}", q0)
        m["opm_ttm_prior"] = M(ratio_ttm(opi, prior_end) if prior_end else None, "SEC XBRL", prior_end)
        m["opinc_ttm"] = M(TT(opi, q0) if opi else None, f"SEC XBRL {S['opinc'][1]}", q0)
        m["opm_q0"] = M(opi[q0][0] / rev[q0][0] if opi and q0 in opi and rev[q0][0] else None, "SEC XBRL", q0)
        # cash flow
        ocf, cap, csw = S["ocf"][0], S["capex"][0], S["capsw"][0]
        def fcf_at(end):
            o = TT(ocf, end) if ocf else None
            if o is None: return None, None, None
            c = TT(cap, end) if cap else None
            sw = TT(csw, end) if csw else 0
            c = (c or 0) + (sw or 0)
            return o, c, o - c
        o, c, f = fcf_at(q0)
        m["ocf_ttm"] = M(o, f"SEC XBRL {S['ocf'][1]}", q0)
        m["capex_ttm"] = M(c, f"SEC XBRL {S['capex'][1]}" + (" + PaymentsToDevelopSoftware" if csw else ""), q0)
        m["fcf_ttm"] = M(f, "derived OCF - capex", q0)
        m["fcf_margin"] = M(f / r_ttm if f is not None and r_ttm else None, "derived", q0)
        if prior_end:
            _, _, fp_ = fcf_at(prior_end)
            m["fcf_margin_prior"] = M(fp_ / r_ttm_p if fp_ is not None and r_ttm_p else None, "derived", prior_end)
        sbc = S["sbc"][0]
        s_ttm = TT(sbc, q0) if sbc else None
        m["sbc_ttm"] = M(s_ttm, f"SEC XBRL {S['sbc'][1]}", q0)
        m["sbc_pct_rev"] = M(s_ttm / r_ttm if s_ttm is not None and r_ttm else None, "derived", q0)
        da = S["da"][0]; da_ttm = TT(da, q0) if da else None
        m["ebitda_ttm"] = M((m["opinc_ttm"]["value"] + da_ttm) if m["opinc_ttm"]["value"] is not None and da_ttm is not None else None,
                            "derived OpInc + D&A (SEC XBRL)", q0)
        ie = S["intexp"][0]
        m["interest_ttm"] = M(TT(ie, q0) if ie else None, f"SEC XBRL {S['intexp'][1]}", q0)
        # capex intensity vs history (annual)
        ar_, ac_ = A["rev"][0], A["capex"][0]
        hist = [ac_[k] / ar_[k] for k in ac_ if k in ar_ and ar_[k]]
        m["capex_int_ttm"] = M(c / r_ttm if c is not None and r_ttm else None, "derived", q0)
        m["capex_int_hist_avg"] = M(sum(hist[:-1]) / len(hist[:-1]) if len(hist) >= 3 else None, "SEC XBRL annual", None)
    # ---------- balance sheet at latest date ----------
    la = inst_latest(facts, INST["assets"])
    bs = la[0]["end"] if la else None
    m["bs_date"] = bs
    if bs:
        def at(fam, when=bs):
            x = inst_latest(facts, fam, at=when); return (x[0]["val"], x[1]) if x else (None, None)
        cash, cs = at(INST["cash"]); sti, ss = at(INST["sti"])
        m["cash"] = M(cash, f"SEC XBRL {cs}", bs); m["sti"] = M(sti, f"SEC XBRL {ss}", bs)
        m["equity"] = M(at(INST["equity"])[0], "SEC XBRL", bs)
        # debt: only tags dated at bs date
        vals = {}
        for ns, lst in (("us-gaap", DEBT_TAGS[0]), ("ifrs-full", DEBT_TAGS[1])):
            for c in lst:
                for e in _entries(facts, ns, c):
                    if "start" in e or abs((D(e["end"]) - D(bs)).days) > 5: continue
                    if c not in vals or e["filed"] > vals[c][1]: vals[c] = (e["val"], e["filed"])
        g = lambda c: vals.get(c, (0,))[0] or 0
        cands = {
            "LTD+STB": g("LongTermDebt") + g("ShortTermBorrowings") + g("LinesOfCreditCurrent"),
            "LTDnc+LTDc+STB": g("LongTermDebtNoncurrent") + g("LongTermDebtCurrent") + g("ShortTermBorrowings") + g("LinesOfCreditCurrent"),
            "LTDCL+cur": g("LongTermDebtAndCapitalLeaseObligations") + g("LongTermDebtAndCapitalLeaseObligationsCurrent") + g("ShortTermBorrowings"),
            "DebtCur+LTDnc": g("DebtCurrent") + g("LongTermDebtNoncurrent"),
            "Convertibles": g("ConvertibleNotesPayable") + g("ConvertibleNotesPayableCurrent") + g("ConvertibleDebtNoncurrent") + g("ConvertibleDebtCurrent"),
            "Notes": g("SeniorNotes") + g("NotesPayable") + g("SecuredDebt") + g("LongTermLineOfCredit"),
            "IFRS": g("Borrowings") or (g("NoncurrentPortionOfNoncurrentBorrowings") + g("CurrentPortionOfNoncurrentBorrowings")
                                        + g("CurrentBorrowingsAndCurrentPortionOfNoncurrentBorrowings") + g("NoncurrentBorrowings") + g("CurrentBorrowings")),
        }
        k_, v_ = max(cands.items(), key=lambda kv: kv[1])
        m["debt"] = M(v_, f"SEC XBRL max-of-candidates [{k_}] tags={sorted(vals)}", bs)
        if not vals: rec["flags"].append("DEBT_TAGS_ABSENT_ASSUMED_0")
        for k in ("rpo", "defrev", "ar", "inv", "due12", "due24"):
            v, src = at(INST[k]); m[k] = M(v, f"SEC XBRL {src}" if src else "UNVERIFIED", bs)
            ser, _ = inst_series(facts, INST[k])
            pk = find_near(ser.keys(), D(bs) - dt.timedelta(days=365), tol=40)
            m[k + "_prior"] = M(ser.get(pk) if pk else None, "SEC XBRL", pk)
        # net debt one year ago (deleveraging test)
        pbs = find_near(inst_series(facts, INST["assets"])[0].keys(), D(bs) - dt.timedelta(days=365), tol=40)
        if pbs:
            pc = (at(INST["cash"], pbs)[0] or 0) + (at(INST["sti"], pbs)[0] or 0)
            pv = {}
            for ns, lst in (("us-gaap", DEBT_TAGS[0]), ("ifrs-full", DEBT_TAGS[1])):
                for c in lst:
                    for e in _entries(facts, ns, c):
                        if "start" in e or abs((D(e["end"]) - D(pbs)).days) > 5: continue
                        if c not in pv or e["filed"] > pv[c][1]: pv[c] = (e["val"], e["filed"])
            gp_ = lambda c: pv.get(c, (0,))[0] or 0
            pdebt = max(gp_("LongTermDebt") + gp_("ShortTermBorrowings"), gp_("LongTermDebtNoncurrent") + gp_("LongTermDebtCurrent") + gp_("ShortTermBorrowings"),
                        gp_("LongTermDebtAndCapitalLeaseObligations") + gp_("LongTermDebtAndCapitalLeaseObligationsCurrent"),
                        gp_("DebtCurrent") + gp_("LongTermDebtNoncurrent"), gp_("Borrowings"))
            m["net_debt_prior"] = M(pdebt - pc, "SEC XBRL", pbs)
    # ---------- shares ----------
    dil = S["dil_sh"][0]
    if dil:
        e0 = max(dil); s0 = dil[e0][0]
        e3 = find_near(dil.keys(), D(e0) - dt.timedelta(days=1095), tol=50)
        yrs = 3
        if not e3:
            e3 = find_near(dil.keys(), D(e0) - dt.timedelta(days=730), tol=50); yrs = 2
        if e3 and dil[e3][0] and dil[e3][0] > 0 and s0 > 0:
            m["share_cagr"] = M((s0 / dil[e3][0]) ** (1 / yrs) - 1, f"SEC XBRL {S['dil_sh'][1]} ({yrs}y)", e0, years=yrs, start=e3)
        m["dil_shares_q0"] = M(s0, f"SEC XBRL {S['dil_sh'][1]}", e0)
    cov = _entries(facts, "dei", "EntityCommonStockSharesOutstanding")
    if cov:
        last_end = max(e["end"] for e in cov)
        tot = sum(e["val"] for e in {(e["end"], e["val"]): e for e in cov if e["end"] == last_end}.values())
        m["cover_shares"] = M(tot, "SEC XBRL dei:EntityCommonStockSharesOutstanding (cover page)", last_end)
    # share-data sanity: diluted WASO vs cover-page shares; implausible CAGR
    ds, cs_ = (m.get("dil_shares_q0") or {}).get("value"), (m.get("cover_shares") or {}).get("value")
    sc = (m.get("share_cagr") or {}).get("value")
    if (ds and cs_ and not 0.5 < ds / cs_ < 2.0) or (sc is not None and (sc > 1.0 or sc < -0.4)):
        rec["flags"].append("SHARE_DATA_SUSPECT")
        if "share_cagr" in m: m["share_cagr"]["value_raw"] = sc; m["share_cagr"]["value"] = None; m["share_cagr"]["source"] += " -> UNVERIFIED (sanity fail)"
    lp = m.get("q0_end") or m.get("bs_date")
    if lp and (TODAY - D(lp)).days > 200: rec["flags"].append("STALE_FINANCIALS")
    for ns, c in (("us-gaap", "WeightedAverageNumberOfDilutedSharesOutstanding"), ("ifrs-full", "WeightedAverageNumberOfSharesOutstandingDiluted")):
        cc = facts.get(ns, {}).get(c)
        if cc and "shares" in cc["units"]:
            _, ev = adjust_splits(cc["units"]["shares"])
            ev = [x for x in ev if (TODAY - D(x[0])).days < 1460]
            if ev: rec["split_events"] = ev; rec["flags"].append("SPLIT_ADJUSTED")
            break
    fp.write_text(json.dumps(rec, default=str))
    return rec

def flat(rec):
    out = {"symbol": rec["ticker"], "cik": rec["cik"], "sec_name": rec.get("sec_name"), "sic": rec.get("sic"), "sic_desc": rec.get("sic_desc"),
           "biz_country": rec.get("biz_country"), "is_fpi": rec.get("is_fpi"), "last_periodic": rec.get("last_periodic"),
           "n_k8_402": len(rec.get("k8_402_12m", [])), "n_k8_401": len(rec.get("k8_401_12m", [])), "n_k8_502": len(rec.get("k8_502_18m", [])),
           "n_shelf_24m": len(rec.get("shelf_24m", [])), "mna_9m": ";".join(f"{a}@{b}" for a, b in rec.get("mna_9m", [])),
           "form4_6m": rec.get("form4_6m"), "flags": ";".join(rec.get("flags", [])), "bs_date": rec["metrics"].get("bs_date"),
           "q0_end": rec["metrics"].get("q0_end"), "period_mode": rec.get("period_mode")}
    for k, v in rec["metrics"].items():
        if isinstance(v, dict) and "value" in v and not isinstance(v["value"], list): out[k] = v["value"]
    return out

def main():
    pre = pd.read_csv(DATA / "prefiltered.csv")
    rows = pre.to_dict("records")
    recs, errs = [], []
    with ThreadPoolExecutor(6) as ex:
        futs = {ex.submit(enrich, r): r["symbol"] for r in rows}
        for i, f in enumerate(as_completed(futs)):
            try: recs.append(f.result())
            except Exception as e: errs.append((futs[f], repr(e)[:200]))
            if i % 100 == 0: print(i, len(rows), flush=True)
    df = pd.DataFrame([flat(r) for r in recs])
    df = pre.merge(df, on="symbol", how="left", suffixes=("", "_sec"))
    df.to_csv(DATA / "enriched.csv", index=False)
    funnel("s3_enrich", enriched=len(recs), errors=len(errs), error_samples=errs[:15],
           no_revenue=int(df["flags"].fillna("").str.contains("NO_REVENUE|NO_XBRL").sum()),
           source="SEC EDGAR companyfacts + submissions (data.sec.gov)")
    print("done", len(recs), "errors", len(errs), errs[:5])

if __name__ == "__main__":
    if len(sys.argv) > 1:  # debug single tickers
        for t in sys.argv[1:]:
            tick = sec_json("https://www.sec.gov/files/company_tickers_exchange.json", "company_tickers_exchange")
            cik = [r[0] for r in tick["data"] if r[2] == t][0]
            (OUTDIR / f"{t}.json").unlink(missing_ok=True)
            r = enrich({"symbol": t, "cik": cik})
            print(json.dumps({k: (v["value"] if isinstance(v, dict) and "value" in v else v) for k, v in r["metrics"].items()}, default=str, indent=0)[:3000])
            print(r["flags"], r.get("series_src"), r.get("shelf_24m"), r.get("mna_9m"), r.get("biz_country"))
    else:
        main()
