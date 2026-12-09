# Stage 1 Screen Report — Asymmetric 10x Pipeline
_Generated 2026-12-09T17:48:38+00:00 by `s8_report.py` from the Stage-1 data files. All fundamentals come from SEC EDGAR XBRL unless flagged `YF_REFRESHED`; prices are from the Yahoo screener, cross-checked against an IBKR realtime snapshot. Units: USD; percentages are TTM unless noted._

## 1. Result: 12-name shortlist (`01_screen/shortlist.json`)

Ranked by `triage_priority` (score × √(min(5Y ceiling, 15)/10)) plus a bounded web-triage adjustment (−5..+5). **5Y ceiling** is a deliberately generous *screening gate*: archetype exit multiple × year-5 revenue × target margin, plus net cash, net of modeled dilution. It is **not** a price target. Stage 2 rebuilds every bridge from scratch.

| # | Ticker | Arch | Mkt cap $M | IBKR last (Δ vs Yahoo) | TTM rev $M | Growth TTM / latest Q | GM | Op margin | Net cash $M | Share CAGR | 5Y ceiling | Catalyst (timing) | Risk |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **KLIC** | A | 3,065 | $57.95 (0.0%) | 1,183 | 81% / 131% | 48% | 17.9% | 517 | -2.4% | 13.1x | TCB advanced-packaging ramp; Q1 FY27 guide ~$410M (Feb-May 2027 prints) |  |
| 2 | **LEGN** | A | 3,235 | $16.83 (0.9%) | 1,358 | 64% / 32% | 57% | 2.5% | 583 | 2.1% | 12.9x | Carvykti scale-up (+36% YoY Q3-26); first profitable quarters (Quarterly; earlier-line uptake 2027) |  |
| 3 | **ERO** | C | 2,310 | $22.04 (-0.36%) | 1,211 | 67% / 97% | 46% | 40.1% | -362 | 3.7% | 11.6x | Tucuma copper ramp; 67.5-77.5kt 2026 guide (2026-27 ramp) |  |
| 4 | **OMDA** | A | 765 | $12.21 (-0.97%) | 333 | 43% / 34% | 71% | 2.1% | 243 | n/a | 10.6x | GAAP-profitable virtual care; FY26 guide raised 3x (FY27 guide Feb-Mar 2027) |  |
| 5 | **CRON** | A | 1,134 | $3.075 (-0.65%) | 206 | 56% / 75% | 47% | 3.4% | 741 | -0.9% | 6.8x | Revenue +75% YoY, op. income turned positive; 65% of mkt cap in net cash (Quarterly; regulatory (unmodeled)) | HIGH-RISK |
| 6 | **GCO** | B | 290 | $26.94 (0.45%) | 2,433 | 3% / -3% | 48% | 2.0% | 41 | -1.3% | 7.6x | Journeys 4.0 remodels; 9 straight positive comps (Holiday qtr (Mar 2027)) |  |
| 7 | **EVER** | A | 1,051 | $29.44 (-0.59%) | 799 | 24% / 25% | 98% | 11.2% | 229 | 3.3% | 9.1x | Marketplace operating leverage; Q3-26 +25% rev / +41% adj. EBITDA (Q4-26 print; 2027 carrier budgets) |  |
| 8 | **CAL** | B | 300 | $8.83 (1.49%) | 2,849 | 5% / 0% | 47% | 3.4% | -230 | -1.0% | 10.2x | Famous Footwear strategic review; brand-portfolio margins (Review outcome 2027) |  |
| 9 | **TWI** | B | 291 | $4.51 (0.0%) | 2,067 | 22% / -6% | 14% | 0.3% | -395 | 0.7% | 11.3x | ITM sale (Jan-2027) deleveraging; ag-cycle trough (Jan 2027 close; ag recovery 2027+) | REFI |
| 10 | **PHAT** | A | 434 | $5.27 (-1.31%) | 275 | 87% / 71% | 81% | -9.3% | 19 | 14.3% | 10.9x | Voquezna launch (+71% YoY); op. breakeven reached (Cash-flow positive 2027) | HIGH-RISK DILUTION |
| 11 | **MBUU** | B | 400 | $20.0 (-1.67%) | 973 | 17% / 30% | 16% | 1.8% | -133 | -1.2% | 7.9x | FY27 EBITDA guide ~+40%; buyback ~17% of mkt cap (Dealer restock 1H CY27) |  |
| 12 | **ANGX** | A | 892 | $4.54 (0.0%) | 496 | 104% / 108% | 60% | -20.7% | -30 | 16.8% | 8.6x | Guild membership flywheel; revenue +108% YoY (Path to breakeven 2027 (verify)) | HIGH-RISK DILUTION |

Archetype mix: A = 7, B = 4, C = 1. Archetype C is thin because the capex-wave beneficiaries that survived (STRL, SANM, DY) are already $5–9B companies. A 10x from there needs a $50–90B outcome, so they were dropped on size. That the bottleneck trade is already priced is a finding in itself.

### Two-sentence theses (from `shortlist.json` → `reason`)

- **KLIC** (Kulicke and Soffa Industries, Inc.): Net-cash semicap supplier whose SEC quarterly revenue rose from $148M (Jun-25) to $410M (Oct-26) with operating margin expanding to 21% in the latest quarter, giving a 13.1x SEC-derived 5Y ceiling. Web triage confirms the Q4 FY26 report guided another ~$410M quarter and a $150-200M FY27 TCB target, though 2H FY27 visibility is weaker.
- **LEGN** (Legend Biotech Corporation): Commercial-stage CAR-T company passing the profitability inflection with ~$900M cash and revenue growth of 64% TTM (Yahoo-refreshed; SEC FPI data annual-only), 12.9x 5Y ceiling. Web triage confirms Carvykti net trade sales of ~$710M in Q3 2026 (+36% YoY) and the first company-wide profitable quarter in Q2 2026.
- **ERO** (Ero Copper Corp.): Mid-tier copper producer where latest-quarter revenue nearly doubled YoY (Yahoo-refreshed; SEC annual revenue $470M FY24 -> $786M FY25) as Tucuma ramps, with an 11.6x C-archetype ceiling. Web/SEC triage confirms 2026 consolidated guidance of 67.5-77.5kt copper, but C1 cost guidance was raised and returns are copper-price dependent.
- **OMDA** (Omada Health, Inc.): High-gross-margin (71% TTM, expanding) digital-health platform growing 43% TTM per SEC XBRL with $243M cash and no debt, now operating-income positive in 2 of the last 3 quarters; 10.6x ceiling. Web triage confirms a third guidance raise (FY26 revenue $344-346M) but flags slower Q4 growth and 2027 GLP-1 coverage uncertainty.
- **CRON** (Cronos Group Inc.): Cash-rich (EV ~$390M vs $1.13B market cap) cannabis producer whose revenue growth accelerated to +75% YoY in Q3 2026 with two straight quarters of positive operating income per SEC XBRL. Included as a downside-protected asymmetric option, but the 6.8x ceiling means a 10x needs a regulatory catalyst outside the base model.
- **GCO** (Genesco Inc.): Net-cash footwear retailer at 0.10x EV/sales with two insider open-market buyers in 6 months and P/S near the bottom of its 5-year range; 7.6x ceiling at its own 6.4% peak margin. Web triage confirms Journeys' ninth straight positive comp and improved margins, but full-year comps were cut and inventory is rising.
- **EVER** (EverQuote, Inc.): Net-cash ($229M) insurance-shopping marketplace growing 24% TTM with operating income rising every quarter in SEC XBRL ($14M -> $24M), 9.1x ceiling. Web triage confirms a Q3 beat and raised outlook, but carrier ad spend is cyclical and AI spend is compressing margins near term.
- **CAL** (Caleres, Inc.): Footwear retailer/brand owner trading at 0.19x EV/sales and P/S in the bottom 20% of its 5-year range, with a 10.2x ceiling if operating margin returns to its own 7.4% peak. Web triage confirms a strategic review of Famous Footwear (a concrete catalyst) but FY26 guidance was cut again in December 2026.
- **TWI** (Titan International, Inc.): Trough-cycle ag/OTR wheel & tire maker at 0.33x EV/sales with near-zero operating margin vs a 9.5% own-peak margin, giving an 11.3x B-archetype ceiling. Web triage confirms the ITM divestiture (deleveraging) but the ag recovery has slipped to 2027 and Q4 guidance was cut.
- **PHAT** (Phathom Pharmaceuticals, Inc.): Single-product commercial pharma with 81% gross margin whose SEC quarterly revenue rose from $39.5M to $84.7M in five quarters while operating losses shrank to breakeven; 10.9x ceiling net of ~2x modeled dilution. Web triage confirms +71% YoY Q3 growth but FY26 guidance was cut in July and the balance sheet carries a 9.85% term loan.
- **MBUU** (Malibu Boats, Inc.): Recreational boat maker whose SEC quarterly operating income recovered from -$3.5M to +$13.2M over four quarters, with latest-quarter revenue +30% YoY; 7.9x ceiling at its own peak margin. Web triage confirms FY27 EBITDA guidance ~40% above FY26 and a buyback sized at ~17% of market cap, though dealers are still destocking.
- **ANGX** (Angel Studios, Inc.): Membership-driven film studio whose SEC quarterly revenue doubled YoY to $159M with 60% gross margin, though operating losses persist; 8.6x ceiling after heavy modeled dilution. Web triage confirms Guild members of 2.94M and Guild revenue +95%, with marketing spend at ~55% of revenue the key risk.

## 2. Funnel

| Step | Script | Count | Notes |
|---|---|---|---|
| Universe (US-listed, $150M–$10B) | s1 | 3,300 reported → 3,285 tagged | Yahoo screener paged by 145 industries (99.5% coverage) |
| Clean universe | s1 | 1,865 | −1,110 structural industries (banks, insurers, REITs, asset mgmt, shells); −813 ADV < $2M; −6 no SEC CIK |
| Archetype prefilter union | s2 | 811 | A 251, B 534, C 200 (overlaps allowed) |
| SEC-enriched | s3 | 811 | 0 errors; duration-aware XBRL quarters, 8-K item codes, shelf/M&A forms |
| Survivors (gates + archetype confirmed on SEC data) | s4 | 206 | A 44, B 76, C 97 qualifying; 173 rows refreshed from Yahoo statements |
| Scored (best archetype) | s5 | 206 | A 38, B 76, C 92; insider Form-4 check on top 120 |
| 5Y ceiling ≥ 5x / ≥ 10x | s5 | 51 / 15 | 155 failed the 5x arithmetic gate |
| Triage list | s5→s6 | 35 | B 16, A 13, C 6; ≤4 per industry; lenders excluded |
| Web + 8-K triage verdicts | s6/s6b | advance 12, watchlist 7, drop 16 | 8-K Ex-99.1 scan (31/35 found) + 28 web searches + IBKR |
| **Shortlist** | s7 | **12** | |

### Survival-stage exclusions (s4, from `data/excluded.csv`)

| Reason | Count |
|---|---|
| fails_archetype_on_sec_data | 442 |
| cash_runway_lt_18m | 75 |
| share_cagr_gt_25pct | 22 |
| revenue_lt_20m | 14 |
| restatement_8k_4.02 | 10 |
| stale_financials_unrefreshed | 9 |
| pending_mna_target | 6 |
| china_hk_macau_domicile | 6 |
| sbc_gt_35pct_rev | 6 |
| delinquent_or_no_periodic | 5 |
| unverifiable_financials | 5 |
| high_risk_biotech_bucket | 5 |

The high-risk binary-biotech bucket is kept out of the shortlist and is not deep-dived: BHVN, OABI, OBIO, DTIL, YARW (`high_risk_biotech.json`).

## 3. Triage decisions on all 35 (`data/triage/web_notes.json`, `data/triage/dropped_in_triage.json`)

| Ticker | Arch | Score | 5Y ceiling | Verdict | Category | Why (first sentence; full text + sources in JSON) |
|---|---|---|---|---|---|---|
| KLIC | A | 91 | 13.1x | advance | — | Net-cash semicap supplier whose SEC quarterly revenue rose from $148M (Jun-25) to $410M (Oct-26) with operating margin expanding to 21% in the latest quarter, giving a 13.1x SEC-derived 5Y ceiling. |
| LEGN | A | 74 | 12.9x | advance | — | Commercial-stage CAR-T company passing the profitability inflection with ~$900M cash and revenue growth of 64% TTM (Yahoo-refreshed; SEC FPI data annual-only), 12.9x 5Y ceiling. |
| CRON | A | 99 | 6.8x | advance | — | Cash-rich (EV ~$390M vs $1.13B market cap) cannabis producer whose revenue growth accelerated to +75% YoY in Q3 2026 with two straight quarters of positive operating income per SEC XBRL. |
| ERO | C | 74 | 11.6x | advance | — | Mid-tier copper producer where latest-quarter revenue nearly doubled YoY (Yahoo-refreshed; SEC annual revenue $470M FY24 -> $786M FY25) as Tucuma ramps, with an 11.6x C-archetype ceiling. |
| GCO | B | 88 | 7.6x | advance | — | Net-cash footwear retailer at 0.10x EV/sales with two insider open-market buyers in 6 months and P/S near the bottom of its 5-year range; 7.6x ceiling at its own 6.4% peak margin. |
| OMDA | A | 73 | 10.6x | advance | — | High-gross-margin (71% TTM, expanding) digital-health platform growing 43% TTM per SEC XBRL with $243M cash and no debt, now operating-income positive in 2 of the last 3 quarters; 10.6x ceiling. |
| CAL | B | 72 | 10.2x | advance | — | Footwear retailer/brand owner trading at 0.19x EV/sales and P/S in the bottom 20% of its 5-year range, with a 10.2x ceiling if operating margin returns to its own 7.4% peak. |
| EVER | A | 75 | 9.1x | advance | — | Net-cash ($229M) insurance-shopping marketplace growing 24% TTM with operating income rising every quarter in SEC XBRL ($14M -> $24M), 9.1x ceiling. |
| TWI | B | 55 | 11.3x | advance | — | Trough-cycle ag/OTR wheel & tire maker at 0.33x EV/sales with near-zero operating margin vs a 9.5% own-peak margin, giving an 11.3x B-archetype ceiling. |
| PHAT | A | 53 | 10.9x | advance | — | Single-product commercial pharma with 81% gross margin whose SEC quarterly revenue rose from $39.5M to $84.7M in five quarters while operating losses shrank to breakeven; 10.9x ceiling net of ~2x modeled dilution. |
| MBUU | B | 57 | 7.9x | advance | — | Recreational boat maker whose SEC quarterly operating income recovered from -$3.5M to +$13.2M over four quarters, with latest-quarter revenue +30% YoY; 7.9x ceiling at its own peak margin. |
| ANGX | A | 52 | 8.6x | advance | — | Membership-driven film studio whose SEC quarterly revenue doubled YoY to $159M with 60% gross margin, though operating losses persist; 8.6x ceiling after heavy modeled dilution. |
| ZUMZ | B | 86 | 9.6x | watchlist | no_catalyst | Net-cash and at the bottom of its 5-year P/S range, but Q3 comps fell 6.0% and quarter-to-date comps to Dec 1 fell 10.6% with Q4 sales guided down low double digits. |
| VRRM | B | 61 | 14.4x | watchlist | broken_thesis | Avis terminated its contract effective Sept 2026 ($135-145M revenue, >10% of sales); the stock fell ~71% on May 26-27, 2026 and FY guidance was cut to $985-995M. |
| EMBC | B | 56 | 10.7x | watchlist | ceiling_artifact | The 10.7x ceiling uses a 44.8% 'own peak' operating margin from FY2020 (FY2020-21: 44.8%/42.2%; FY2023-25 only 14.9-22.4% per SEC XBRL); at the FY27 guided adjusted operating margin of 21.25-22.75% the same formula gives ~4.1x (below the 5x gate). |
| CRMD | A | 47 | 26.8x | watchlist | ceiling_artifact | The 26.8x ceiling is built on TDAPA-inflated margins: SEC XBRL shows Q3 2026 revenue of $54.5M (-48% YoY, vs $127M in Q1-26) and an operating loss of -$6.6M after TDAPA add-on payments ended June 30, 2026. |
| STAA | A | 72 | 5.7x | watchlist | low_headroom | Shareholders rejected Alcon's offer (Jan 6, 2026); STAAR is independent with Broadwood at ~30%, but growth is off a depressed China base and the ceiling is only 5.7x at 110x EV/EBITDA. |
| BCRX | A | 52 | 9.4x | watchlist | ceiling_artifact | TTM revenue ($962M SEC) is inflated by a one-off $407M Q4-25 quarter; run-rate is ~$720M (FY26 guide $715-730M) with Orladeyo roughly flat (+10% ex-Europe), so the 9.4x ceiling overstates. |
| MNDY | A | 60 | 6.1x | watchlist | low_headroom | Data check: Yahoo market cap ($2.92B) implies 42.3M shares vs 51.16M on the SEC cover; at the IBKR last of $68.66 the true market cap is ~$3.51B and the ceiling falls from 6.1x to ~5.1x. |
| KTB | A | 69 | 23.5x | drop | archetype_misfit | A-archetype growth is inorganic: Helly Hansen (closed May 31, 2025) contributed ~18 points of FY25 growth and FY26 guidance is only +12-13% ($2.66-2.71B) with the Lee divestiture pending. |
| SHOE | B | 76 | 8.6x | drop | broken_thesis | Q3 2026 sales fell to $280.0M with a GAAP net loss and adjusted EPS guidance was slashed to $0.20-0.28; management is now reversing most of the Shoe Station rebanners that were the turnaround thesis. |
| ARKO | B | 76 | 7.3x | drop | secular_decline | FY26 adj. EBITDA guide ($250-265M) leans on volatility-driven fuel margins (48.8c/gal) while gallons and traffic declines are accelerating and merchandise contribution fell; leveraged convenience retail in secular volume decline with a 7.3x ceiling. |
| IMXI | B | 77 | 7.0x | drop | event_binary | Western Union terminated the Intermex merger on Nov 10, 2026 citing California DFPI conditions; Intermex rejects the termination and seeks specific performance. |
| BTU | B | 60 | 10.7x | drop | commodity_peak_artifact | Thermal coal: B-archetype ceiling uses the 27.7% 2022 peak operating margin (commodity price spike), while TTM operating margin is -4.5%; not a repeatable earnings base. |
| STRL | C | 80 | 5.8x | drop | size | Market cap ~$9.0B (above the $5B core range; 10x would require ~$90B) and the 5.8x ceiling fails the spirit of the 10x mandate - the AI/data-center capex wave is already priced. |
| USNA | B | 73 | 6.3x | drop | broken_thesis | Q3 2026 sales fell ~4% to $205.9M, full-year outlook was cut (~$900M sales, $77M adj. EBITDA) and a $29.1M Hiya goodwill impairment was booked; no catalyst and a 6.3x ceiling. |
| SANM | C | 68 | 6.7x | drop | size | Market cap ~$8.3B, 5.8% target margin EMS business; 6.7x ceiling depends on revenue reaching ~$54B. |
| BXC | B | 56 | 9.6x | drop | commodity_peak_artifact | Building-products distributor: ceiling uses its ~10% FY2022 peak margin vs 1.2% TTM; housing-cycle beta, not a company-specific catalyst. |
| BCC | B | 67 | 6.4x | drop | commodity_peak_artifact | Wood products/building materials: ceiling uses the 13.8% FY2022 lumber-spike peak margin vs 2.8% TTM; market cap $2.2B. |
| MNRO | B | 70 | 5.2x | drop | low_headroom | Comps turned negative again (-1.8% in Q2 FY27) with gross margin down 50bp after the 145-store closure program; 'explore all options' language points to a capped sale outcome and the ceiling is only 5.2x. |
| OOMA | A | 61 | 6.5x | drop | low_headroom | Growth of ~25% is partly acquired (AirDial +75% is the organic driver) and FY27 guidance is $332-333.5M; the ceiling of 6.5x leaves no 10x path. |
| BBWI | B | 60 | 6.4x | drop | low_headroom | Shrinking revenue (-2%) with $3.4B debt; 6.4x ceiling requires returning to a 25.5% peak margin - a value-trap profile rather than a 10x setup. |
| NEXA | C | 40 | 12.9x | drop | commodity_and_data | Zinc producer, 6-K/20-F filer with no press-release exhibits (S6) and ANNUAL_ONLY data; net debt ~$1.2B vs $1.4B market cap and the ceiling relies on a 21% margin assumption. |
| DY | C | 43 | 9.2x | drop | size_and_data_gap | Market cap ~$5.35B and SEC operating-income/gross-margin tags missing (own peak margin UNVERIFIED), so the 9.2x ceiling rests on a default 12% margin assumption. |
| ACDC | C | 37 | 5.9x | drop | balance_sheet | REFI_RISK and ATM/shelf penalties: ~$1.02B debt vs $44M cash and -11.8% TTM operating margin; frac-services cyclicality with modeled 25% dilution. |

## 4. Data-integrity findings that changed decisions

Adversarial checks of the screen's own numbers before anything reached the shortlist:

- **CRMD (26.8x ceiling → watchlist).** The trailing margin was inflated by TDAPA add-on payments. SEC XBRL shows quarterly revenue of $127.4M (Q1-26), $101.9M (Q2) and $54.5M (Q3, −48% YoY) after TDAPA ended on June 30, 2026, with Q3 operating income of −$6.6M.
- **EMBC (10.7x → watchlist).** The B-archetype 'own peak margin' (44.8%) came from FY2020. At the FY27 guided adjusted operating margin of ≤22.75%, the same formula gives ≈4.1x, which fails the 5x gate.
- **BCRX (9.4x → watchlist).** TTM revenue includes a one-off $406.6M quarter (Q4-25). The run-rate is about $720M.
- **MNDY (6.1x → ~5.1x).** Yahoo's market cap implies 42.3M shares against 51.16M on the SEC cover, so the true cap at the IBKR price of $68.66 is about $3.51B.
- **LEGN `FLAG_MCAP_MISMATCH` is benign.** The SEC cover counts ordinary shares (369,886,369), and the FY2025 20-F cover states that 1 ADS = 2 ordinary shares. The Yahoo market cap is the ADS-based figure.
- **TWI.** SEC TTM revenue still includes the ITM business that is being sold, so Stage 2 must re-base the ceiling on continuing operations. Separately, $533M matures in year 2 against $173M of cash. B-archetype names are exempt from the REFI penalty by plan design, so this risk is flagged manually.
- **KTB, BTU, BCC, BXC, NEXA.** Each ceiling was an artifact: of an acquisition for KTB (Helly Hansen), of 2022 commodity-peak margins for BTU, BCC and BXC, and of a spot-price zinc margin on a levered balance sheet for NEXA.
- **Price cross-check.** IBKR realtime last vs Yahoo for all 12 finalists: maximum divergence 1.67% (threshold 2%).

## 5. Known gaps carried into Stage 2

- **FPI / annual-only filers (ERO, LEGN).** Their quarterly TTM comes from Yahoo statements (`YF_REFRESHED`); the SEC annual 20-F/40-F data is in the pack. Stage 2 must reconcile against 6-K press releases.
- **`DEBT_TAGS_ABSENT_ASSUMED_0` (KLIC, OMDA, EVER, CRON).** No SEC debt tag was found and Yahoo shows no debt excluding leases. Stage 2 should confirm on the balance sheet.
- **`SHARE_DATA_SUSPECT` (OMDA).** The 2025 IPO makes the 3-year share CAGR meaningless (UNVERIFIED, scored 0).
- **GCO.** The Q3 FY27 10-Q (quarter ended Oct 31, 2026) is not yet in XBRL; the latest SEC quarter is Aug 1, 2026.
- **Founder-led status was not scored** (+3 bonus withheld for every name). It needs DEF 14A verification in Stage 2.
- Web-sourced figures (guidance, KPIs) drove the verdicts only, never the scores, and carry their URLs in `web_notes.json`. Where sources conflicted (e.g. Caleres' Q3-25 vs Q3-26 figures), the SEC 8-K Ex-99.1 was preferred.

## 6. Methodology deviations from `STAGE1_PLAN.md`

1. **Auditor change (8-K 4.01)** is a −5 penalty, not an exclusion; routine auditor rotations were removing healthy names. A restatement (8-K 4.02) is still an exclusion.
2. **A 5Y-ceiling gate (≥ 5x)** was added before triage, with the assumptions logged in `funnel_log.json`. Without it, cheap but ex-growth names crowded out every genuine 10x path.
3. **The triage ordering uses `triage_priority`** instead of the raw score, so a high-scoring name with no headroom cannot outrank a name with a real 10x path.
4. **Lenders (Credit Services) were excluded from triage.** EV/EBIT-based ceilings are meaningless for balance-sheet lenders.
5. **Yahoo statement fallback** was used for stale, annual-only or new-IPO filers (173 rows) and flagged `YF_REFRESHED`. Debt is the larger of the SEC figure and Yahoo's figure excluding leases.
6. **FX:** non-USD reporters' absolute values were converted at Yahoo spot rates (logged), fixing an IMOS TWD artifact.
7. **China screen:** a Yahoo country check was added after RLX slipped past the SEC business-address check.
8. **C-archetype > $5B exceptions** were not granted. STRL, SANM and DY were dropped on size.

## 7. Reproduce

```
cd 10x_research_run/01_screen
python3 s1_universe.py && python3 s2_prefilter.py && python3 s3_enrich.py && python3 s4_survival.py && python3 s5_score.py
python3 s6_triage.py      # 8-K Ex-99.1 press-release scan
python3 s6b_web_notes.py  # orchestrator web/IBKR triage record (2026-12-09)
python3 s7_shortlist.py && python3 s8_report.py
```
Caches (`data/cache/`, `data/enriched/`) are git-ignored. Stage-2 SEC data packs for the 12 names are in `data/shortlist_enriched/` (committed).
