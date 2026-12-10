"""Render ./10x_research_run/04_final_report.md from the run's data files plus a hand-written narrative template.

Every number in a generated table is read from a file written by a script or a workflow agent (paths in the
Methodology Audit section); the narrative template (07_report/narrative_template.md) holds the prose and uses
{{PLACEHOLDER}} tokens for the generated blocks. Re-run after any upstream file changes:
    python3 07_report/build_final_report.py
"""
import json, math, pathlib, re

ROOT = pathlib.Path("/home/user/git_day_2/10x_research_run")
J = lambda p: json.loads((ROOT / p).read_text())


def wf_result(path):
    p = ROOT / path
    if not p.exists():
        return None
    d = json.loads(p.read_text())
    r = d.get("result", d)
    return json.loads(r) if isinstance(r, str) else r


def first_sentences(text, n=2, cap=420):
    text = re.sub(r"\s+", " ", (text or "").strip())
    parts = re.split(r"(?<=[.!?])(?<!vs\.)(?<!\bv\.)(?<!approx\.)(?<!adj\.)(?<!e\.g\.)(?<!i\.e\.)(?<!U\.S\.)(?<!Inc\.)(?<!Co\.)(?<!No\.)(?<!Corp\.)(?<!Ltd\.)(?<!St\.)(?<!Dr\.)(?<!Mr\.)(?<!Ms\.)\s+(?=[A-Z$(])", text)
    s = " ".join(parts[:n])
    return s if len(s) <= cap else s[:cap].rsplit(" ", 1)[0] + " ..."


def feas(p10):
    """10x Feasibility Score: log scale anchored at P10_touch 0.1% -> 1 and 50% (the CIO bar) -> 10."""
    if p10 is None:
        return None
    return f"{min(10, max(1, 1 + 9 * math.log(max(p10, 1e-3) / 1e-3) / math.log(500))):.1f}"


def pct(x, d=1):
    return "n/a" if x is None else f"{100 * x:.{d}f}%"


def mult(x):
    return "n/a" if x is None else f"{x:.2f}x"


# ---------------------------------------------------------------- deep-dive rows (R1 + R1b red-team fill + R2 if any)
rounds = {k: wf_result(v) for k, v in {"R1": "05_calibration/runs/R1_workflow_output.json",
                                        "R1b": "05_calibration/runs/R1b_workflow_output.json",
                                        "R2": "05_calibration/runs/R2_workflow_output.json"}.items()}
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

resolved = {}
for f in sorted((ROOT / "05_calibration/runs").glob("resolve_*.json")):
    r = wf_result(f.relative_to(ROOT))
    for x in (r or {}).get("resolved", []):
        if x and not x.get("failed"):
            resolved[x["ticker"]] = x

VORDER = {"Survives Red-Team": 0, "Watchlist Only": 1, "Kill": 2, None: 3}
table = []
for t, r in rows.items():
    b, be = r["bull"], r["bear"]
    ev5 = sum(b[k]["prob"] * b[k]["y5_multiple_of_p0"] for k in ("bear", "base", "bull"))
    js = sorted(j["p5_touch"] for j in r["judges"])
    table.append({
        "ticker": t, "round": r["round"], "archetype": b.get("archetype"), "mcap": b.get("market_cap_musd"), "p0": b.get("p0"),
        "p0_src": b.get("p0_source_ts"), "base_y5": b["base"]["y5_multiple_of_p0"], "bull_y5": b["bull"]["y5_multiple_of_p0"],
        "bull_prob": b["bull"]["prob"], "ev5": ev5, "p5_bull": b["p5_touch"], "p10_bull": b["p10_touch"],
        "verdict": be["verdict"] if be else None, "p5_rt": be["p5_touch_adjusted"] if be else None,
        "p5term_rt": be["p5_terminal_adjusted"] if be else None, "p10_rt": be["p10_touch_adjusted"] if be else None,
        "corr_base": be.get("corrected_base_y5_multiple") if be else None,
        "risk": first_sentences(be["primary_risk"], 2, 260) if be else "not red-teamed",
        "judge_median": js[len(js) // 2] if js else None, "judges": js,
        "passes": bool(be and be["verdict"] != "Kill" and len(js) >= 3 and js[len(js) // 2] > 0.5 and sum(p > 0.5 for p in js) >= 2),
        "final_verdict": resolved.get(t, {}).get("final_verdict"), "p5_final": resolved.get(t, {}).get("final_p5_touch"),
        "p5term_final": resolved.get(t, {}).get("final_p5_terminal"), "p10_final": resolved.get(t, {}).get("final_p10_touch"),
        "base_final": resolved.get(t, {}).get("final_base_y5_multiple"),
    })
first = lambda *v: next((a for a in v if a is not None), None)
for x in table:
    x["verdict_best"] = first(x["final_verdict"], x["verdict"])
    x["p5_best"] = first(x["judge_median"], x["p5_final"], x["p5_rt"], x["p5_bull"])
    x["base_best"] = first(x["base_final"], x["corr_base"], x["base_y5"])
    x["feas"] = feas(first(x["p10_final"], x["p10_rt"], x["p10_bull"]))
table.sort(key=lambda x: (VORDER.get(x["verdict_best"], 3), -(x["p5_best"] or 0), -(x["base_best"] or 0)))

exec_lines = ["| Rank | Ticker | Arch. | Mkt cap ($M) | P0 | Base-case Y5 multiple: bull -> red-team -> reconciled | 10x Feasibility (1-10) | P5_touch: bull -> red-team -> reconciled | Red-Team status (reconciled) | Primary risk (red-team) |",
              "|---|---|---|---|---|---|---|---|---|---|"]
for i, x in enumerate(table, 1):
    st = (x["verdict"] or "not red-teamed") + (f" ({x['final_verdict']})" if x["final_verdict"] and x["final_verdict"] != x["verdict"] else "")
    exec_lines.append(f"| {i} | {x['ticker']} | {x['archetype']} | {x['mcap']:,.0f} | ${x['p0']:g} | {mult(x['base_y5'])} -> {mult(x['corr_base'])} -> {mult(x['base_final'])} | {x['feas']} | "
                      f"{pct(x['p5_bull'])} -> {pct(x['p5_rt'])} -> {pct(x['p5_final'])} | {st} | {x['risk'].replace('|', '/')} |")
EXEC = "\n".join(exec_lines)

prob_lines = ["| Ticker | P5_touch bull / red-team / reconciled | P5_terminal red-team / reconciled | P10_touch red-team / reconciled | Bull-analyst prob-weighted Y5 | Calibration panel (3 judges) | Passes >50% bar? |", "|---|---|---|---|---|---|---|"]
for x in table:
    panel = ", ".join(pct(p) for p in x["judges"]) if x["judges"] else "not run (gate: not Kill and red-team P5 >= 20%)"
    prob_lines.append(f"| {x['ticker']} | {pct(x['p5_bull'])} / {pct(x['p5_rt'])} / {pct(x['p5_final'])} | {pct(x['p5term_rt'])} / {pct(x['p5term_final'])} | "
                      f"{pct(x['p10_rt'])} / {pct(x['p10_final'])} | {mult(x['ev5'])} | {panel} | {'YES' if x['passes'] else 'No'} |")
PROBS = "\n".join(prob_lines)

# ---------------------------------------------------------------- search sweep
sweep = wf_result("06_search/sweep_workflow_output.json")
s_lines = ["| Ticker | Company | Lens | Discovery P5 (quick) | Skeptic P5 | Skeptic verdict | Why rejected (from the skeptic file) |", "|---|---|---|---|---|---|---|"]
skeptic_rows = []
lens_map = J("06_search/candidate_lens_map.json")  # ticker -> discovery lens(es), from the sweep journal
ol_path = ROOT / "06_search/skeptic_oneliners.json"  # one-line rejection reasons summarised from each skeptic file
oneliners = json.loads(ol_path.read_text()) if ol_path.exists() else {}
fnum = lambda v: None if v in (None, "") else float(v)
for s in sweep["screened"]:
    c, k = s.get("candidate") or {}, s.get("skeptic") or {}
    skeptic_rows.append((c.get("ticker"), c.get("name", ""), ", ".join(lens_map.get(c.get("ticker"), [])), fnum(c.get("p5_touch_quick")),
                         fnum(k.get("p5_touch_skeptic")), k.get("verdict", "skeptic failed"),
                         (oneliners.get(c.get("ticker"), {}).get("why_rejected") or first_sentences(k.get("reasoning") or "", 2, 300))))
skeptic_rows.sort(key=lambda r: -(r[4] if r[4] is not None else -1))
for r in skeptic_rows:
    s_lines.append(f"| {r[0]} | {r[1]} | {r[2]} | {pct(r[3], 0)} | {pct(r[4], 0)} | {r[5]} | {r[6].replace('|', '/')} |")
for n in sweep.get("not_screened", []):
    s_lines.append(f"| {n['ticker']} | {n.get('name', '')} | {', '.join(n.get('lenses', []))} | {pct(n.get('p5_touch_quick'), 0)} | not screened | below skeptic cut-off | |")
SEARCH = "\n".join(s_lines)
lens_rej = [(l["lens"], r["ticker"], first_sentences(r["reason"], 1, 200)) for l in sweep["lenses"] for r in l.get("rejected", [])]
LENSREJ = "\n".join(["| Lens | Ticker | Reason rejected at discovery |", "|---|---|---|"] + [f"| {a} | {b} | {c.replace('|', '/')} |" for a, b, c in lens_rej])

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
for r in skeptic_rows:
    if r[5] != "advance_to_deep_dive":
        g.append(f"| {r[0]} | Search-sweep skeptic ({r[5]}, P5 {pct(r[4], 0)}) | {r[6].replace('|', '/')} |")
GRAVE = "\n".join(g)

# ---------------------------------------------------------------- calibration evidence blocks
br = J("05_calibration/base_rates.json")
br_lines = ["| Start -> end | n | P(touch >=5x) | P(touch >=10x) | P(terminal >=5x) | Median terminal multiple |", "|---|---|---|---|---|---|"]
for w, v in br["windows"].items():
    b = v["start_cap_150M_5B"]
    br_lines.append(f"| {w} | {b['n']} | {pct(b['touch_ge5x'])} | {pct(b['touch_ge10x'])} | {pct(b['terminal_ge5x'])} | {b['median_terminal_multiple']:.2f}x |")
BASE = "\n".join(br_lines)
cr = J("05_calibration/conditional_rates.json")
cr_lines = ["| Cell (features known at start) | n | Unique tickers | P(touch >=5x) | P(touch >=10x) | P(terminal >=5x) |", "|---|---|---|---|---|---|"]
for c in cr["top_20_cells"][:10]:
    cr_lines.append(f"| {c['cell']} | {c['n']} | {c['unique_tickers']} | {pct(c['p_touch5'])} | {pct(c['p_touch10'])} | {pct(c['p_term5'])} |")
COND = "\n".join(cr_lines)
sv = J("05_calibration/survivorship_check.json")
sb = J("05_calibration/structural_bounds.json")
gb = ["| Volatility | mu = 8%/yr | mu = 15%/yr | mu = 30%/yr | Drift needed for 50% |", "|---|---|---|---|---|"]
for s, v in sb["gbm_touch5_5y_table"].items():
    need = sb["drift_needed_for_50pct_touch5_5y"][s]
    gb.append(f"| {float(s.split('=')[1]):.0%} | {pct(v['mu=0.08'])} | {pct(v['mu=0.15'])} | {pct(v['mu=0.3'])} | {pct(need, 0)}/yr |")
GBM = "\n".join(gb)

rz = ["| Ticker | Disputed issue | Ruling | Evidence (abridged) | Re-verified from primary source? |", "|---|---|---|---|---|"]
for x in table:
    for r in resolved.get(x["ticker"], {}).get("resolutions", []):
        rz.append(f"| {x['ticker']} | {first_sentences(r['issue'], 1, 160)} | {r['winner']} | {first_sentences(r['evidence'], 2, 300).replace('|', '/')} | {'yes' if r.get('independently_verified') else 'no'} |")
RESOLVE = "\n".join(rz) if len(rz) > 2 else "_Reconciliation outputs not available._"
errs = [(x["ticker"], e) for x in table for e in resolved.get(x["ticker"], {}).get("numeric_errors_found", [])]
ERRORS = "\n".join(f"- **{t}:** {first_sentences(e, 2, 320)}" for t, e in errs) or "_None recorded._"
memo_files = [ROOT / f"07_report/memo_{x['ticker']}.md" for x in table]
MEMOS = "\n\n---\n\n".join(f.read_text().strip() for f in memo_files if f.exists()) or "_No memos written._"
p5s = [x["p5_best"] for x in table if x["p5_best"] is not None]
p_mean = sum(p5s) / len(p5s)
n_basket = math.ceil(math.log(0.5) / math.log(1 - p_mean))
fnone = [x["p5_final"] for x in table if x["p5_final"] is not None]

tokens = {
    "EXEC_TABLE": EXEC, "PROB_TABLE": PROBS, "SEARCH_TABLE": SEARCH, "LENS_REJECTS": LENSREJ, "GRAVEYARD": GRAVE,
    "BASE_RATES": BASE, "COND_TABLE": COND, "GBM_TABLE": GBM,
    "N_DEEP": str(len(table)), "N_REDTEAM": str(sum(1 for x in table if x["verdict"])), "N_KILL": str(sum(1 for x in table if x["verdict"] == "Kill")),
    "N_PASS": str(sum(1 for x in table if x["passes"])),
    "N_KILL_FINAL": str(sum(1 for x in table if x["verdict_best"] == "Kill")),
    "N_RESOLVED": str(len(resolved)), "RESOLVE_TABLE": RESOLVE, "ERRORS_FOUND": ERRORS, "N_ERRORS": str(len(errs)), "MEMOS": MEMOS,
    "MAX_P5_FINAL": pct(max(fnone)) if fnone else "n/a",
    "BASE_RANGE": f"{min(x['base_best'] for x in table):.2f}x to {max(x['base_best'] for x in table):.2f}x",
    "N_BASE_GE2": str(sum(1 for x in table if (x["base_best"] or 0) >= 2.0)),
    "P5_MEAN": pct(p_mean), "N_BASKET": str(n_basket),
    "N_FACTCHECK": str(len(list((ROOT / "07_report").glob("factcheck_*.md")))),
    "MAX_P5_RT": pct(max((x["p5_rt"] for x in table if x["p5_rt"] is not None), default=None)),
    "MAX_P5_BULL": pct(max(x["p5_bull"] for x in table)),
    "N_SEARCH_UNIQUE": str(len(skeptic_rows) + len(sweep.get("not_screened", []))), "N_SKEPTIC": str(len(skeptic_rows)),
    "N_SKEPTIC_ADV": str(sum(1 for r in skeptic_rows if r[5] == "advance_to_deep_dive")),
    "MAX_P5_SKEPTIC": pct(max((r[4] for r in skeptic_rows if r[4] is not None), default=None), 0),
    "N_LENS_REJ": str(len(lens_rej)),
    "COND_MAX": f"{cr['max_cell_p_touch5']['cell']} = {pct(cr['max_cell_p_touch5']['p_touch5'])} (n={cr['max_cell_p_touch5']['n']})",
    "COND_N_CELLS": str(cr["n_cells_tested"]), "COND_OVERALL": pct(cr["overall"]["p_touch5"]), "COND_NOBS": f"{cr['overall']['n_obs']:,}",
    "SV_NULL0": pct(sv["null_mu0"]["p_touch5_null_selected"]), "SV_NULL10": pct(sv["null_mu10pct"]["p_touch5_null_selected"]),
    "SV_UNSEL0": pct(sv["null_mu0"]["p_touch5_null_unselected"]), "SV_UNSEL10": pct(sv["null_mu10pct"]["p_touch5_null_unselected"]),
    "SV_PIT": " to ".join(pct(v) for v in sv["point_in_time_estimate_for_cell"]["estimated_p_touch5_range"]),
    "SV_ABSENT": " to ".join(pct(v, 0) for v in sv["point_in_time_estimate_for_cell"]["null_share_of_cell_that_would_be_absent_from_todays_universe"]),
    "SV_EXCL2020": pct(sv["observed_excluding_2020_crash_starts"]["p_touch5"]),
    "RF": f"{100 * sb['risk_free_5y']['value']:.2f}% ({sb['risk_free_5y']['source']}, {sb['risk_free_5y']['date']})",
    "DOOB5": pct(sb["doob_bound_Q_touch5_within_5y"]), "DOOB10": pct(sb["doob_bound_Q_touch10_within_5y"]),
}
tpl = (ROOT / "07_report/narrative_template.md").read_text()
missing = sorted(set(re.findall(r"\{\{([A-Z0-9_]+)\}\}", tpl)) - set(tokens))
if missing:
    raise SystemExit(f"template tokens without data: {missing}")
out = re.sub(r"\{\{([A-Z0-9_]+)\}\}", lambda m: tokens[m.group(1)], tpl)
pathlib.Path("/tmp/claude-0/s/834364320345/scratchpad/factcheck/regen_report.md").write_text(out)
pathlib.Path("/tmp/claude-0/s/834364320345/scratchpad/factcheck/regen_data.json").write_text(json.dumps({"deep_dive_table": table, "tokens": {k: v for k, v in tokens.items() if "\n" not in v}}, indent=1, default=str))
print(f"wrote 04_final_report.md ({len(out.splitlines())} lines); deep-dived {len(table)}, pass {tokens['N_PASS']}")
