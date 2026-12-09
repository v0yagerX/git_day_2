# Stage 1 Screening Plan — Asymmetric 10x Pipeline
_Drafted 2026-12-09. Environment verified the same day; see `00_env/env_check.json`._

## 0. Run configuration (defaults; confirm or override)
| Parameter | Default chosen | Rationale |
|---|---|---|
| Universe | US-listed common equity on NYSE, NASDAQ (GS/GM/CM), NYSE American. TSX/LSE names only if they are SEC registrants (40-F / 20-F / 10-K filers) | EDGAR XBRL is the grounding backbone. Pure TSX/LSE names can't be verified against a free primary source. |
| Market cap | $150M–$5B core; $5–10B allowed **only** for Archetype C, with an `EXCEPTION_>5B` flag and a written justification | A 10x from $10B requires a $100B outcome. |
| Sectors | Open | — |
| Structural exclusions | Banks, insurers, REITs, mortgage finance, asset managers, capital markets, shell companies/SPACs | GM/FCF/EV metrics are meaningless here. The dry run showed RDN/RITM/AGNC passing GM filters as artifacts. Fintech (`Credit Services`, `Financial Data`) is kept but flagged. |
| Hard exclusions | OTC/Pink; China/HK/Macau-domiciled issuers (VIE); pending-M&A targets; delinquent filers (no 10-Q/10-K in 150 days); auditor change or restatement 8-K (Items 4.01/4.02) in the last 12 months; 90-day ADV < $2M | Value traps, untradeable names, and capped-upside takeover targets |
| Biotech | Biotech/pharma with TTM revenue < $50M routed to a separate `high_risk_biotech.json` bucket, never the main shortlist | Per the mission's binary-biotech rule |

## 1. Data stack (verified live, 2026-12-09 UTC)
| Source | Status | Used for |
|---|---|---|
| yfinance 1.8.0 screener | OK, 3,317 listed names at $150M–$10B | Universe pull; prefilter fields (rev growth, GM, EV/Sales, EV/EBITDA, insider %, ADV) |
| yfinance Ticker | OK | Price, mkt cap, EV, quarterly statements, insider transactions, 5-yr price history |
| SEC EDGAR XBRL companyfacts | OK | **Primary** for revenue, GP, op income, OCF, capex, SBC, cash, debt, RPO, diluted shares |
| SEC EDGAR submissions | OK | 8-K item codes (5.02 exec change, 1.01 contracts, 4.01/4.02), S-3/424B5 shelf/ATM activity, DEFM14A/SC TO (M&A), filing recency |
| SEC EDGAR full-text search | OK | Backlog/RPO/guidance language in filings and press releases (Ex-99.1) |
| IBKR connector | OK, realtime | Independent price cross-check on finalists (STRL: IBKR $292.77 vs yf $294.14, Δ0.5%) |
| WebSearch | Available | Catalyst triage on the top ~25 only |
| FMP / Polygon / Nasdaq API | 401 / 401 / timeout | Not used (no keys) |

**Precedence rule:** EDGAR as-reported figures override yfinance for any fundamental. Price and market cap come from yfinance, cross-checked against IBKR for finalists (>2% divergence → re-fetch and flag). Every metric is stored as `{value, source, period_end, fetched_utc}`. A metric that can't be verified is set to `UNVERIFIED` and **scores 0**; nothing is imputed.

## 2. Hazards found during verification, and mitigations
1. **Yahoo crumb rate-limiting (HTTP 429 → 401)** hit mid-test. Mitigation: exponential backoff, disk cache per step, and resumable scripts.
2. **XBRL period ambiguity.** A naive "latest value" read returned Operating Income ($416M) > Gross Profit ($238M) for PRM, because 3-month and 9-month YTD facts share the same `end` date (or a non-operating gain sits in OpInc). Mitigation: duration-aware extraction (derive standalone quarters; Q4 = FY − 9M YTD) plus sanity assertions (GP ≤ Rev; flag OpInc > GP for manual review).
3. **Stale tags.** STRL's `Revenues` tag was last used in 2018; current filings use `RevenueFromContractWithCustomer…`. Mitigation: choose the most recently reported tag per concept family.
4. **Sparse tags.** Debt-maturity tags are often missing or stale, and `GrossProfit` is absent for some filers (e.g., SEZL). Mitigation: fall back to CostOfRevenue-derived GM and to current-portion-of-debt; otherwise mark `UNVERIFIED`.
5. **Founder-led status isn't machine-readable.** It's resolved in triage (DEF 14A / web) and in Stage 2.

## 3. Pipeline (scripts in `01_screen/`; each step writes to `01_screen/data/` and appends to `funnel_log.json`)
| Step | Script | What it does | Expected count |
|---|---|---|---|
| 1 | `s1_universe.py` | Paginate the yfinance screener (US, listed exchanges, $150M–$10B); apply structural and hard exclusions | ~3,300 → ~2,000 |
| 2 | `s2_prefilter.py` | Loose, recall-oriented archetype tags on screener fields (below) | ~800–1,000 unique |
| 3 | `s3_enrich.py` | EDGAR companyfacts + submissions (≤8 req/s) and yfinance (insiders, price history) → 12-quarter series and forensic fields | same |
| 4 | `s4_survival.py` | Survival and alignment gates (below) | ~300–450 |
| 5 | `s5_score.py` | Archetype-specific 100-pt score plus bonuses and penalties; rank within each archetype | top ~35 |
| 6 | `s6_triage.py` + web | Catalyst triage on the top ~35: scan the last 2 earnings press releases for guidance/backlog/capacity language, then batched web search on the top ~25 for dated catalysts and red flags (short reports, probes) | 12–15 |
| 7 | `s7_shortlist.py` | IBKR price cross-check; write `shortlist.json` and `screen_report.md` | 12–15 |

### Step 2: archetype prefilters
- **A — Hyper-Compounder Inflection:** mkt cap $200M–$5B; TTM revenue growth > 25% **or** latest-quarter YoY > 25%; GM > 45% (names at 35–45% are kept *only* if Step 3 shows GM expanding ≥ 300 bps YoY); TTM revenue ≥ $30M.
- **B — Cyclical / Turnaround Re-Rating:** mkt cap $150M–$5B; positive TTM EBITDA and (EV/EBITDA < 7 **or** EV/Sales < 0.8). In Step 3, current EV/Sales must sit in the **bottom quintile of the company's own 5-year range**. A catalyst proxy is also required: new CEO/CFO (8-K 5.02, ≤ 18 months), net-debt reduction ≥ 15% YoY, capex/revenue ≥ 1.5× its 5-year average (capacity ramp), a return to sequential revenue growth, or insider cluster buying.
- **C — Picks-and-Shovels Bottleneck:** mkt cap $150M–$10B; industry in a curated capex-wave list (electrical equipment, grid/power, IPPs, uranium/nuclear fuel, semis and semi-cap, optical/comms equipment, electronic components, A&D, E&C, industrial automation/machinery, scientific instruments, copper/critical materials); TTM revenue growth > 15%. In Step 3: rising RPO/backlog (RPO growth ≥ revenue growth where tagged) and/or GM expansion as a pricing-power proxy.

### Step 4: survival and alignment gates
| Test | Rule | Action |
|---|---|---|
| Cash runway | If TTM FCF < 0: (cash + ST investments) / quarterly burn ≥ 6 quarters (18 months) | Fail → exclude (Archetype B may be tagged `DISTRESSED_TURNAROUND` instead, but only with explicit evidence) |
| Refi cliff | Debt due ≤ 24 months > cash + 1 year of OCF | `REFI_RISK` flag; exclude unless Archetype B |
| Dilution | 3-year diluted share CAGR (EDGAR) | > 10%/yr → `SEVERE_DILUTION`, −15 pts; > 25%/yr → exclude |
| SBC | SBC ÷ revenue | > 15% → −5 pts; > 20% → −10 pts; > 35% → exclude |
| Shelf/ATM | S-3 / S-3ASR / 424B5 count in the last 24 months | ≥ 2 → `ATM_RISK`, −5 pts |
| Alignment | Insider ownership > 10% (+5); ≥ 2 distinct insiders buying in the open market in the last 6 months (+5); founder-led (+3, from triage) | Bonus |

### Step 5: scoring (100 pts; weights vary by archetype)
| Factor | A | B | C |
|---|---|---|---|
| Growth (TTM YoY, 2-quarter acceleration) | 30 | 10 | 20 |
| Margin inflection (ΔGM, Δop margin, FCF-margin trajectory) | 25 | 20 | 20 |
| Valuation asymmetry (growth-adjusted EV/Sales; EV/EBITDA vs own 5-year history) | 15 | 35 | 15 |
| Backlog/RPO momentum and pricing power | 5 | 5 | 20 |
| Capital discipline (dilution, SBC, ATM) | 15 | 10 | 15 |
| Balance sheet (net cash/leverage, runway) | 10 | 20 | 10 |

On top of these: a size bonus of up to +8, log-scaled (smaller cap = more headroom to 10x); alignment bonuses (Step 4); and penalties from the Step 4 gates. Ties are broken by the triage catalyst quality.

## 4. Output contract
`01_screen/shortlist.json` holds an array of 12–15 objects:
```json
{"ticker":"", "name":"", "archetype":"A|B|C", "score":0, "score_breakdown":{},
 "snapshot":{"price":{"value":0,"source":"yfinance","fetched_utc":""}, "market_cap":{...}, "ev":{...},
   "ttm_revenue":{"value":0,"source":"SEC XBRL 10-Q","period_end":"","fetched_utc":""}, "rev_growth_yoy":{...},
   "gross_margin":{...}, "op_margin":{...}, "fcf_ttm":{...}, "sbc_pct_rev":{...}, "cash":{...}, "debt":{...},
   "share_cagr_3y":{...}, "rpo":{...}, "insider_pct":{...}},
 "flags":[], "catalyst_hint":"", "reason":"<2 sentences>", "ibkr_price_check":{...}}
```
Supporting files: `data/universe_raw.csv`, `data/enriched.parquet`, `data/scored.csv`, `funnel_log.json`, `screen_report.md`, and `high_risk_biotech.json` (if enabled).

## 5. Stages 2–4 preview (run after the shortlist is reviewed)
- **Stage 2:** the top 8–10 shortlisted names, one deep-dive agent each → `02_dossiers/{T}_bull.md`, with a 3-scenario Year-3/Year-5 dilution-adjusted math bridge.
- **Stage 3:** the top 5–6 dossiers, one adversarial red-team agent each → `03_redteam/{T}_bear.md`, ending in a Kill / Watchlist / Survives verdict.
- **Stage 4:** CIO synthesis → `04_final_report.md`.
