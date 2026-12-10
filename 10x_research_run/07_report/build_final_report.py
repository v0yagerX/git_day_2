"""Render ./10x_research_run/04_final_report.md from the run's data files plus a hand-written narrative template.

Every number in a generated table is read from a file written by a script or a workflow agent (paths in the
Methodology Audit section); the narrative template (07_report/narrative_template.md) holds the prose and uses
{{PLACEHOLDER}} tokens for the generated blocks. Re-run after any upstream file changes:
    python3 07_report/build_final_report.py
"""
import json, math, pathlib, re, statistics
from decimal import Decimal, ROUND_HALF_UP

ROOT = pathlib.Path(__file__).resolve().parents[1]
J = lambda p: json.loads((ROOT / p).read_text())


def wf_json(path):
    p = ROOT / path
    return json.loads(p.read_text()) if p.exists() else None


def wf_result(path):
    d = wf_json(path)
    if d is None:
        return None
    r = d.get("result", d)
    return json.loads(r) if isinstance(r, str) else r


def agent_count(*paths):
    return sum((wf_json(p) or {}).get("agentCount", 0) for p in paths)


_ABBR = r"(?<!vs\.)(?<!\bv\.)(?<!approx\.)(?<!adj\.)(?<!e\.g\.)(?<!i\.e\.)(?<!U\.S\.)(?<!Inc\.)(?<!Co\.)(?<!No\.)(?<!Corp\.)(?<!Ltd\.)(?<!St\.)(?<!Dr\.)(?<!Mr\.)(?<!Ms\.)(?<!\bs\.)"


def first_sentences(text, n=2, cap=420):
    text = re.sub(r"\s+", " ", (text or "").strip())
    parts = re.split(r"(?<=[.!?])" + _ABBR + r"\s+(?=[A-Z$(])", text)
    s = " ".join(parts[:n])
    return s if len(s) <= cap else s[:cap].rsplit(" ", 1)[0] + " ..."


def rhu(x, d, scale=1):
    """Round half-up on the decimal value as stored (format() rounds the binary float half-to-even, e.g. 0.25% -> 0.2%)."""
    return (Decimal(repr(x)) * scale).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)


def pct(x, d=1):
    return "n/a" if x is None else f"{rhu(x, d, 100)}%"


def mult(x):
    return "n/a" if x is None else f"{rhu(x, 2)}x"


def money(x):
    return f"${rhu(x, 2)}" if rhu(x, 2) == rhu(x, 4) else f"${rhu(x, 3)}"


def feas(p10):
    """10x Feasibility Score: log scale anchored at P10_touch 0.1% -> 1 and 50% (the CIO bar) -> 10."""
    if p10 is None:
        return None
    return str(rhu(min(10, max(1, 1 + 9 * math.log(max(p10, 1e-3) / 1e-3) / math.log(500))), 1))


# ---------------------------------------------------------------- deep-dive rows (R1 + R1b red-team fill + R2 if any)
RUNS = {"R1": "05_calibration/runs/R1_workflow_output.json", "R1b": "05_calibration/runs/R1b_workflow_output.json",
        "R2": "05_calibration/runs/R2_workflow_output.json"}
rounds = {k: wf_result(v) for k, v in RUNS.items()}
rows = {}
for rnd in ("R1", "R2"):
    res = rounds.get(rnd)
    if not res:
        continue
    for d in res["details"]:
        if d and d.get("bull"):
            rows[d["ticker"]] = {"round": rnd, "bull": d["bull"], "bear": d.get("bear"), "judges": d.get("judges") or []}
if rounds.get("R1b"):
    for d in rounds["R1b"]["details"]:
        if d and d.get("bear") and d["ticker"] in rows:
            rows[d["ticker"]]["bear"] = d["bear"]
            rows[d["ticker"]]["judges"] = d.get("judges") or []
            rows[d["ticker"]]["redteam_round"] = "R1b"

RESOLVE_RUNS = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "05_calibration/runs").glob("resolve_*.json"))
resolved = {}
for f in RESOLVE_RUNS:
    for x in (wf_result(f) or {}).get("resolved", []):
        if x and not x.get("failed"):
            resolved[x["ticker"]] = x

VORDER = {"Survives Red-Team": 0, "Watchlist Only": 1, "Kill": 2, None: 3}
table = []
for t, r in rows.items():
    b, be = r["bull"], r["bear"]
    rz = resolved.get(t, {})
    ev5 = sum(b[k]["prob"] * b[k]["y5_multiple_of_p0"] for k in ("bear", "base", "bull"))
    js = sorted(j["p5_touch"] for j in r["judges"])
    gl = rz.get("graveyard_two_lines")
    risk = first_sentences(gl, 1, 430) if gl else (first_sentences(be["primary_risk"], 2, 260) if be else "not red-teamed")
    if gl and len(risk) < 120:
        risk = first_sentences(gl, 2, 430)
    table.append({
        "ticker": t, "round": r["round"], "archetype": b.get("archetype"), "mcap": b.get("market_cap_musd"), "p0": b.get("p0"),
        "p0_src": b.get("p0_source_ts"), "base_y5": b["base"]["y5_multiple_of_p0"], "bull_y5": b["bull"]["y5_multiple_of_p0"],
        "bull_prob": b["bull"]["prob"], "ev5": ev5, "p5_bull": b["p5_touch"], "p10_bull": b["p10_touch"],
        "verdict": be["verdict"] if be else None, "p5_rt": be["p5_touch_adjusted"] if be else None,
        "p5term_rt": be["p5_terminal_adjusted"] if be else None, "p10_rt": be["p10_touch_adjusted"] if be else None,
        "corr_base": be.get("corrected_base_y5_multiple") if be else None,
        "risk": risk, "risk_src": "reconciled" if gl else "red-team",
        "judge_median": js[len(js) // 2] if js else None, "judges": js,
        "passes": bool(be and be["verdict"] != "Kill" and len(js) >= 3 and js[len(js) // 2] > 0.5 and sum(p > 0.5 for p in js) >= 2),
        "final_verdict": rz.get("final_verdict"), "p5_final": rz.get("final_p5_touch"),
        "p5term_final": rz.get("final_p5_terminal"), "p10_final": rz.get("final_p10_touch"),
        "base_final": rz.get("final_base_y5_multiple"),
    })
first = lambda *v: next((a for a in v if a is not None), None)
for x in table:
    x["verdict_best"] = first(x["final_verdict"], x["verdict"])
    x["p5_best"] = first(x["judge_median"], x["p5_final"], x["p5_rt"], x["p5_bull"])
    x["base_best"] = first(x["base_final"], x["corr_base"], x["base_y5"])
    x["feas"] = feas(first(x["p10_final"], x["p10_rt"], x["p10_bull"]))
table.sort(key=lambda x: (VORDER.get(x["verdict_best"], 3), -(x["p5_best"] or 0), -(x["base_best"] or 0)))

exec_lines = ["| Rank | Ticker | Arch. | Mkt cap ($M) | P0 | Base-case Y5 multiple: bull -> red-team -> reconciled | 10x Feasibility (1-10) | P5_touch: bull -> red-team -> reconciled | Red-Team status (reconciled) | Primary risk (reconciled kill reason, Stage 4) |",
              "|---|---|---|---|---|---|---|---|---|---|"]
for i, x in enumerate(table, 1):
    st = (x["verdict"] or "not red-teamed") + (f" ({x['final_verdict']})" if x["final_verdict"] and x["final_verdict"] != x["verdict"] else "")
    risk = x["risk"] + ("" if x["risk_src"] == "reconciled" else " _(red-team text; not reconciled)_")
    exec_lines.append(f"| {i} | {x['ticker']} | {x['archetype']} | {rhu(x['mcap'], 0):,} | {money(x['p0'])} | {mult(x['base_y5'])} -> {mult(x['corr_base'])} -> {mult(x['base_final'])} | {x['feas']} | "
                      f"{pct(x['p5_bull'])} -> {pct(x['p5_rt'])} -> {pct(x['p5_final'])} | {st} | {risk.replace('|', '/')} |")
EXEC = "\n".join(exec_lines)

prob_lines = ["| Ticker | P5_touch bull / red-team / reconciled | P5_terminal red-team / reconciled | P10_touch red-team / reconciled | Bull-analyst prob-weighted Y5 | Calibration panel (3 judges) | Passes >50% bar? |", "|---|---|---|---|---|---|---|"]
for x in table:
    panel = ", ".join(pct(p) for p in x["judges"]) if x["judges"] else "not run (gate: not Kill and red-team P5 >= 20%)"
    prob_lines.append(f"| {x['ticker']} | {pct(x['p5_bull'])} / {pct(x['p5_rt'])} / {pct(x['p5_final'])} | {pct(x['p5term_rt'], 2)} / {pct(x['p5term_final'], 2)} | "
                      f"{pct(x['p10_rt'], 2)} / {pct(x['p10_final'], 2)} | {mult(x['ev5'])} | {panel} | {'YES' if x['passes'] else 'No'} |")
PROBS = "\n".join(prob_lines)

# ---------------------------------------------------------------- search sweep
SWEEP = "06_search/sweep_workflow_output.json"
sweep = wf_result(SWEEP)
lens_map = J("06_search/candidate_lens_map.json")  # ticker -> discovery lens(es), from the sweep journal
ol_path = ROOT / "06_search/skeptic_oneliners.json"  # one-line rejection reasons summarised from each skeptic file
oneliners = json.loads(ol_path.read_text()) if ol_path.exists() else {}
fnum = lambda v: None if v in (None, "") else float(v)
skeptic_rows = []
for s in sweep["screened"]:
    c, k = s.get("candidate") or {}, s.get("skeptic") or {}
    skeptic_rows.append((c.get("ticker"), c.get("name", ""), ", ".join(lens_map.get(c.get("ticker"), [])), fnum(c.get("p5_touch_quick")),
                         fnum(k.get("p5_touch_skeptic")), k.get("verdict", "skeptic failed"),
                         (oneliners.get(c.get("ticker"), {}).get("why_rejected") or first_sentences(k.get("reasoning") or "", 2, 300))))
skeptic_rows.sort(key=lambda r: -(r[4] if r[4] is not None else -1))
cutoff = min(r[3] for r in skeptic_rows if r[3] is not None)  # lowest discovery estimate that got a skeptic slot
not_screened = sweep.get("not_screened", [])
n_tied = sum(1 for n in not_screened if fnum(n.get("p5_touch_quick")) is not None and rhu(fnum(n["p5_touch_quick"]), 4) >= rhu(cutoff, 4))
s_lines = ["| Ticker | Company | Lens | Discovery P5 (quick) | Skeptic P5 | Skeptic verdict | Why rejected (from the skeptic file) |", "|---|---|---|---|---|---|---|"]
for r in skeptic_rows:
    s_lines.append(f"| {r[0]} | {r[1]} | {r[2]} | {pct(r[3], 0)} | {pct(r[4], 1)} | {r[5]} | {r[6].replace('|', '/')} |")
for n in not_screened:
    q = fnum(n.get("p5_touch_quick"))
    lab = "tied at cut-off, not selected" if q is not None and rhu(q, 4) >= rhu(cutoff, 4) else "below skeptic cut-off"
    s_lines.append(f"| {n['ticker']} | {n.get('name', '')} | {', '.join(n.get('lenses', []))} | {pct(q, 0)} | not screened | {lab} | |")
SEARCH = "\n".join(s_lines)
quick_all = [(r[3], r[0]) for r in skeptic_rows if r[3] is not None] + [(fnum(n.get("p5_touch_quick")), n["ticker"]) for n in not_screened if n.get("p5_touch_quick") not in (None, "")]
q_max = max(quick_all)

# Appendix B: lens-level rejects. Rows can group several tickers ("A/B/C"); some tickers were rejected by one lens but
# advanced as candidates by another (annotated, from candidate_lens_map.json).
lens_rej = [(l["lens"], r["ticker"], first_sentences(r["reason"], 2, 300)) for l in sweep["lenses"] for r in l.get("rejected", [])]
rej_tickers = [t.strip() for _, tt, _ in lens_rej for t in tt.split("/") if t.strip()]
rej_single = {tt.strip() for _, tt, _ in lens_rej if "/" not in tt}
rej_grouped_only = {t for t in rej_tickers if t not in rej_single}
rej_unique = set(rej_tickers)
rej_cands = sorted(t for t in rej_unique if t in lens_map)
lr_lines = ["| Lens | Ticker | Reason rejected at discovery |", "|---|---|---|"]
for a, b, c in lens_rej:
    note = ""
    cands = [t for t in b.split("/") if t.strip() in lens_map]
    if cands:
        note = " _(" + "; ".join(f"{t}: advanced as a candidate by {', '.join(lens_map[t])}; see Section 4" for t in cands) + ")_"
    lr_lines.append(f"| {a} | {b} | {c.replace('|', '/')}{note} |")
LENSREJ = "\n".join(lr_lines)
LENSREJ_SUMMARY = (f"{len(lens_rej)} rejection notes covering {len(rej_single)} individually named tickers plus "
                   f"{len(rej_grouped_only)} more named only in grouped rows, {len(rej_unique)} unique in all; "
                   f"{', '.join(rej_cands[:-1])} and {rej_cands[-1]} also became candidates through another lens")

# ---------------------------------------------------------------- graveyard
g = ["| Ticker | Stage killed | Why (2 lines, from the killing file) |", "|---|---|---|"]
for x in table:
    if x["verdict_best"] == "Kill":
        be = rows[x["ticker"]]["bear"]
        two = resolved.get(x["ticker"], {}).get("graveyard_two_lines") or first_sentences(be["verdict_justification"], 2, 380)
        g.append(f"| {x['ticker']} | Stage 3 red-team ({rows[x['ticker']].get('redteam_round', x['round'])}), confirmed at Stage 4 reconciliation | {two.replace('|', '/').replace(chr(10), ' ')} |")
for x in table:
    if x["verdict_best"] in ("Watchlist Only", "Survives Red-Team", None) and not x["passes"]:
        why = (f"Not killed, but fails the bar: red-team P5_touch {pct(x['p5_rt'])}" if x["p5_rt"] is not None else f"Bull-analyst P5_touch {pct(x['p5_bull'])}") \
              + (f"; red-team corrected base Y5 {mult(x['corr_base'])}." if x["corr_base"] is not None else f"; bull-analyst base Y5 {mult(x['base_y5'])} (no red-team).")
        g.append(f"| {x['ticker']} | Fails probability bar ({x['verdict'] or 'not red-teamed'}) | {why} |")
wn = J("01_screen/data/triage/web_notes.json")
for t, n in wn.items():
    if n.get("verdict") in ("drop", "watchlist"):
        lab = "Stage 1 triage: dropped" if n["verdict"] == "drop" else "Stage 1 triage: watchlist, not advanced"
        g.append(f"| {t} | {lab} | {first_sentences(n.get('reason', ''), 2, 520).replace('|', '/')} |")
hr = J("01_screen/high_risk_biotech.json")
for n in hr.get("names", []):
    fm = lambda v: "n/a" if v is None else ("-" if v < 0 else "") + f"${abs(v) / 1e6:,.1f}M"
    g.append(f"| {n['symbol']} | Stage 1: high-risk binary-biotech bucket, set aside (not deep-dived) | {n.get('longName', '')}: "
             f"biotech in the Stage-1 bucket for binary, single-asset names (TTM revenue {fm(n.get('rev_ttm'))}, cash {fm(n.get('cash'))}, TTM FCF {fm(n.get('fcf_ttm'))}, "
             + (f"~{n['runway_q']:.1f} quarters of runway" if n.get("runway_q") is not None else "no runway figure (FCF positive)" if (n.get("fcf_ttm") or 0) > 0 else "runway not computed") +
             " in the Stage-1 pack). Held in the separate high-risk bucket the mandate requires; "
             f"not part of the main shortlist. |")
for r in skeptic_rows:
    if r[5] != "advance_to_deep_dive":
        g.append(f"| {r[0]} | Search-sweep skeptic ({r[5]}, P5 {pct(r[4], 1)}) | {r[6].replace('|', '/')} |")
GRAVE = "\n".join(g)

# ---------------------------------------------------------------- calibration evidence blocks
br = J("05_calibration/base_rates.json")
br_lines = ["| Start -> end | n | P(touch >=5x) | P(touch >=10x) | P(terminal >=5x) | Median terminal multiple |", "|---|---|---|---|---|---|"]
for w, v in br["windows"].items():
    b = v["start_cap_150M_5B"]
    br_lines.append(f"| {w} | {b['n']} | {pct(b['touch_ge5x'])} | {pct(b['touch_ge10x'])} | {pct(b['terminal_ge5x'])} | {mult(b['median_terminal_multiple'])} |")
BASE = "\n".join(br_lines)
anchor = statistics.median(v["start_cap_150M_5B"]["touch_ge5x"] for v in br["windows"].values())
cr = J("05_calibration/conditional_rates.json")
cr_lines = ["| Cell (features known at start) | n | Unique tickers | P(touch >=5x) | P(touch >=10x) | P(terminal >=5x) |", "|---|---|---|---|---|---|"]
for c in cr["top_20_cells"][:10]:
    cr_lines.append(f"| {c['cell']} | {c['n']} | {c['unique_tickers']} | {pct(c['p_touch5'])} | {pct(c['p_touch10'])} | {pct(c['p_term5'])} |")
COND = "\n".join(cr_lines)
sv = J("05_calibration/survivorship_check.json")
sb = J("05_calibration/structural_bounds.json")
gb = ["| Volatility | mu = 8%/yr | mu = 15%/yr | mu = 30%/yr | Drift needed for 50% |", "|---|---|---|---|---|"]
drift = {}
for s, v in sb["gbm_touch5_5y_table"].items():
    need = sb["drift_needed_for_50pct_touch5_5y"][s]
    vol = float(s.split("=")[1])
    drift[round(vol, 2)] = need
    gb.append(f"| {pct(vol, 0)} | {pct(v['mu=0.08'])} | {pct(v['mu=0.15'])} | {pct(v['mu=0.3'])} | {pct(need, 0)}/yr |")
GBM = "\n".join(gb)
T5 = 5
mu_doob = math.log(2.5) / T5  # e^(mu T)/5 = 0.5

rz = ["| Ticker | Disputed issue | Ruling | Evidence (abridged) | Independently re-checked by the judge? |", "|---|---|---|---|---|"]
# The resolve JSON for OMDA's margin row says 'split' but the judge's own md table (resolve_OMDA.md, row 4) rules
# "bear on the facts"; the resolved margin sits between the two sides, closer to the bear (fact-check C, item 37).
def abridge_evidence(ev, winner):
    """Bull/bear wins: first 3 sentences. Split/unresolved rulings: keep both sides, so show the whole evidence when
    short, else the first 2 and last 2 sentences (the judge's resolution is usually last; fact-check C items 35-36)."""
    if winner in ("bull", "bear"):
        return first_sentences(ev, 3, 450)
    ev = re.sub(r"\s+", " ", (ev or "").strip())
    if len(ev) <= 750:
        return ev
    parts = re.split(r"(?<=[.!?])" + _ABBR + r"\s+(?=[A-Z$(])", ev)
    if len(parts) <= 4:
        return first_sentences(ev, 4, 750)
    return first_sentences(" ".join(parts[:2]), 2, 380) + " [...] " + first_sentences(" ".join(parts[-2:]), 2, 380)


RULING_NOTE = {("OMDA", "Margin path"): "bear (facts); margin split, closer to bear"}
for x in table:
    for r in resolved.get(x["ticker"], {}).get("resolutions", []):
        ruling = next((v for (t, pre), v in RULING_NOTE.items() if t == x["ticker"] and r["issue"].startswith(pre)), r["winner"])
        rz.append(f"| {x['ticker']} | {first_sentences(r['issue'], 1, 160)} | {ruling} | {abridge_evidence(r['evidence'], r['winner']).replace('|', '/')} | {'yes' if r.get('independently_verified') else 'no'} |")
RESOLVE = "\n".join(rz) if len(rz) > 2 else "_Reconciliation outputs not available._"

P0_TIMING = re.compile(r"stale P0|P0 stale|P0 drift|P0s were intraday|used P0 \$|P0 of \$", re.I)
MODEL_NOTE = re.compile(r"^\s*Model difference, not an error", re.I)
errs, notes = [], []
for x in table:
    for e in resolved.get(x["ticker"], {}).get("numeric_errors_found", []):
        (notes if MODEL_NOTE.search(e) else errs).append((x["ticker"], e))
n_p0 = sum(1 for _, e in errs if P0_TIMING.search(e[:120]))
ERRORS = "\n".join(f"- **{t}:**{' _(P0-timing restatement)_' if P0_TIMING.search(e[:120]) else ''} {first_sentences(e, 2, 320)}" for t, e in errs) or "_None recorded._"
if notes:
    ERRORS += "\n\n**Model notes (logged with the errors by the judge, but not errors):**\n\n" + "\n".join(f"- **{t}:** {first_sentences(e, 2, 320)}" for t, e in notes)

memo_names = [x["ticker"] for x in table if (ROOT / f"07_report/memo_{x['ticker']}.md").exists()]
MEMOS = "\n\n---\n\n".join((ROOT / f"07_report/memo_{t}.md").read_text().strip() for t in memo_names) or "_No memos written._"
memo_rows = [x for x in table if x["ticker"] in memo_names]
memo_lo, memo_hi = min(memo_rows, key=lambda x: x["base_best"]), max(memo_rows, key=lambda x: x["base_best"])
nonmemo_higher = [x for x in table if x["ticker"] not in memo_names and x["base_best"] > sorted(m["base_best"] for m in memo_rows)[-2]]

p5s = [x["p5_best"] for x in table if x["p5_best"] is not None]
p_mean = sum(p5s) / len(p5s)
n_basket = math.ceil(math.log(0.5) / math.log(1 - p_mean))
fnone = [x["p5_final"] for x in table if x["p5_final"] is not None]
p5_ranked = sorted(fnone, reverse=True)
bull_p5 = [x["p5_bull"] for x in table]
ceil = [c["bull_ceiling_5y"]["value"] for c in J("01_screen/shortlist.json")["candidates"]]
fc = wf_json("05_calibration/runs/factcheck.json") or {}
fc_issues = (wf_result("05_calibration/runs/factcheck.json") or {}).get("issues", [])
fc_sev = {s: sum(1 for i in fc_issues if i.get("severity") == s) for s in ("critical", "major", "minor")}
fv = wf_json("05_calibration/runs/factcheck_verify.json") or {}
fv_problems = (wf_result("05_calibration/runs/factcheck_verify.json") or {}).get("problems", [])

tokens = {
    "EXEC_TABLE": EXEC, "PROB_TABLE": PROBS, "SEARCH_TABLE": SEARCH, "LENS_REJECTS": LENSREJ, "GRAVEYARD": GRAVE,
    "BASE_RATES": BASE, "COND_TABLE": COND, "GBM_TABLE": GBM,
    "N_DEEP": str(len(table)), "N_REDTEAM": str(sum(1 for x in table if x["verdict"])), "N_KILL": str(sum(1 for x in table if x["verdict"] == "Kill")),
    "N_PASS": str(sum(1 for x in table if x["passes"])),
    "N_KILL_FINAL": str(sum(1 for x in table if x["verdict_best"] == "Kill")),
    "N_RESOLVED": str(len(resolved)), "RESOLVE_TABLE": RESOLVE, "ERRORS_FOUND": ERRORS,
    "N_ERRORS": str(len(errs)), "N_ERR_P0": str(n_p0), "N_ERR_SUBST": str(len(errs) - n_p0), "N_ERR_NOTES": str(len(notes)),
    "MEMOS": MEMOS, "MEMO_NAMES": ", ".join(memo_names),
    "MEMO_BASE_RANGE": f"{mult(memo_lo['base_best'])} ({memo_lo['ticker']}) to {mult(memo_hi['base_best'])} ({memo_hi['ticker']})",
    "NONMEMO_HIGHER": ", ".join(f"{x['ticker']} {mult(x['base_best'])}" for x in sorted(nonmemo_higher, key=lambda x: -x["base_best"])),
    "MAX_P5_FINAL": pct(max(fnone)) if fnone else "n/a", "MAX_P5_FINAL_X2": pct(2 * max(fnone)) if fnone else "n/a",
    "P5_RANGE_ALL": f"{pct(min(fnone))} and {pct(max(fnone))}" if fnone else "n/a",
    "P5_SPREAD_2_11": f"{pct(p5_ranked[-1])} to {pct(p5_ranked[1])}" if len(p5_ranked) > 2 else "n/a",
    "BASE_RANGE": f"{mult(min(x['base_best'] for x in table))} to {mult(max(x['base_best'] for x in table))}",
    "N_BASE_GE2": str(sum(1 for x in table if (x["base_best"] or 0) >= 2.0)),
    "BASE_GE2_NAMES": ", ".join(f"{x['ticker']} at {mult(x['base_best'])}" for x in table if (x["base_best"] or 0) >= 2.0) or "none",
    "N_P5_RAISED": str(sum(1 for x in table if x["p5_final"] is not None and x["p5_rt"] is not None and x["p5_final"] > x["p5_rt"])),
    "N_BASE_RAISED": str(sum(1 for x in table if x["base_final"] is not None and x["corr_base"] is not None and x["base_final"] > x["corr_base"])),
    "P5_MEAN": pct(p_mean), "N_BASKET": str(n_basket),
    "MAX_P5_RT": pct(max((x["p5_rt"] for x in table if x["p5_rt"] is not None), default=None)),
    "MAX_P5_BULL": pct(max(bull_p5)), "BULL_P5_RANGE": f"{pct(min(bull_p5))} to {pct(max(bull_p5))}",
    "CEIL_RANGE": f"{rhu(min(ceil), 1)}x to {rhu(max(ceil), 1)}x",
    "N_SEARCH_UNIQUE": str(len(skeptic_rows) + len(not_screened)), "N_SKEPTIC": str(len(skeptic_rows)),
    "N_NOT_SCREENED": str(len(not_screened)), "N_TIED_CUTOFF": str(n_tied), "SKEPTIC_CUTOFF": pct(cutoff, 0),
    "N_SKEPTIC_ADV": str(sum(1 for r in skeptic_rows if r[5] == "advance_to_deep_dive")),
    "MAX_P5_SKEPTIC": f"{pct(max(r[4] for r in skeptic_rows if r[4] is not None), 1)} ({max((r for r in skeptic_rows if r[4] is not None), key=lambda r: r[4])[0]})",
    "MAX_P5_QUICK": f"{pct(q_max[0], 0)} ({q_max[1]})",
    "LENSREJ_SUMMARY": LENSREJ_SUMMARY,
    "COND_MAX": f"{cr['max_cell_p_touch5']['cell']} = {pct(cr['max_cell_p_touch5']['p_touch5'])} (n={cr['max_cell_p_touch5']['n']})",
    "COND_N_CELLS": f"{cr['n_cells_tested']:,}", "COND_N_NONEMPTY": f"{cr['n_cells_nonempty']:,}",
    "COND_OVERALL": pct(cr["overall"]["p_touch5"]), "COND_NOBS": f"{cr['overall']['n_obs']:,}", "COND_NSTARTS": str(cr["overall"]["n_starts"]),
    "COND_START_RANGE": " to ".join(cr["effective_start_range"]),
    "N_PRICED": f"{int(br['n_tickers_with_prices']):,}", "ANCHOR": pct(anchor, 2),
    "SV_NULL0": pct(sv["null_mu0"]["p_touch5_null_selected"]), "SV_NULL10": pct(sv["null_mu10pct"]["p_touch5_null_selected"]),
    "SV_UNSEL0": pct(sv["null_mu0"]["p_touch5_null_unselected"]), "SV_UNSEL10": pct(sv["null_mu10pct"]["p_touch5_null_unselected"]),
    "SV_PIT": " to ".join(pct(v) for v in sv["point_in_time_estimate_for_cell"]["estimated_p_touch5_range"]),
    "SV_ABSENT": " to ".join(pct(v, 0) for v in sv["point_in_time_estimate_for_cell"]["null_share_of_cell_that_would_be_absent_from_todays_universe"]),
    "SV_EXCL2020": pct(sv["observed_excluding_2020_crash_starts"]["p_touch5"]),
    "SV_SHARE2020": pct(sv["share_of_hits_from_2020-03_and_2020-06_starts"], 0),
    "SV_WHOLE_OBS": pct(sv["whole_population_check"]["observed_p_touch5_sample"]),
    "SV_WHOLE_NULL": f"{pct(sv['whole_population_check']['null_mu0']['p_touch5_null_selected'])} to {pct(sv['whole_population_check']['null_mu10pct']['p_touch5_null_selected'])}",
    "RF": f"{pct(sb['risk_free_5y']['value'], 2)} ({sb['risk_free_5y']['source']}, {sb['risk_free_5y']['date']})",
    "DOOB5": pct(sb["doob_bound_Q_touch5_within_5y"]), "DOOB10": pct(sb["doob_bound_Q_touch10_within_5y"]),
    "MU_DOOB": pct(mu_doob), "DRIFT_LIMIT": pct(math.log(5) / T5), "DRIFT_LIMIT0": pct(math.log(5) / T5, 0),
    "DRIFT30": pct(drift[0.3], 0), "DRIFT100": pct(drift[1.0], 0), "DRIFT150": pct(drift[1.5], 0),
    "AG_R1": str(agent_count(RUNS["R1"])), "AG_R1B": str(agent_count(RUNS["R1b"])), "AG_SWEEP": str(agent_count(SWEEP)),
    "AG_RESOLVE": str(agent_count(*RESOLVE_RUNS)), "AG_MEMOS": str(agent_count("05_calibration/runs/memos.json")),
    "N_FACTCHECK": str(fc.get("agentCount", 0)), "FC_ISSUES": str(len(fc_issues)),
    "N_FCVERIFY": str(fv.get("agentCount", 0)), "FV_PROBLEMS": str(len(fv_problems)),
    "FV_MAJOR": str(sum(1 for x in fv_problems if x.get("severity") == "major")),
    "FC_CRIT": str(fc_sev["critical"]), "FC_MAJOR": str(fc_sev["major"]), "FC_MINOR": str(fc_sev["minor"]),
}
tpl = (ROOT / "07_report/narrative_template.md").read_text()
missing = sorted(set(re.findall(r"\{\{([A-Z0-9_]+)\}\}", tpl)) - set(tokens))
if missing:
    raise SystemExit(f"template tokens without data: {missing}")
out = re.sub(r"\{\{([A-Z0-9_]+)\}\}", lambda m: tokens[m.group(1)], tpl)
(ROOT / "04_final_report.md").write_text(out)
(ROOT / "07_report/report_data.json").write_text(json.dumps({"deep_dive_table": table, "tokens": {k: v for k, v in tokens.items() if "\n" not in v}}, indent=1, default=str))
print(f"wrote 04_final_report.md ({len(out.splitlines())} lines); deep-dived {len(table)}, pass {tokens['N_PASS']}")
