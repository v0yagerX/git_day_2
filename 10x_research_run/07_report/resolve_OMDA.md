# OMDA (Omada Health, Inc.): Stage-4 Reconciliation (CIO desk)

| Field | Value |
|---|---|
| Ticker / company | OMDA / Omada Health, Inc. (Nasdaq; CIK 1611115; IBKR conid 789886445). FY = calendar year. IPO 2025-06-06; emerging growth company. |
| **P0** | **$12.35**: IBKR `get_price_snapshot` conid 789886445 (SMART), `last` 12.35, ts 1796849999 = **2026-12-09 20:59:59 UTC**, status REALTIME. Prior close $12.35. 52-week range $10.28-$25.45; 30-day historical volatility 80.7% (IBKR). Cross-check: yfinance daily close on 2026-12-09 is $12.35. |
| 5x / 10x price | **$61.75 / $123.50**. The all-time-high close is $26.78 (2025-10-28, yfinance, fetched today), so **5x is 2.31x the all-time high**. |
| Date | 2026-12-09 |
| Inputs read | `02_dossiers/OMDA_bull.md` (P5_touch ~4%; base Y5 2.05x; the bull says "NO" on 5-10x); `03_redteam/OMDA_bear.md` (P5_touch 2.0%; base Y5 1.54x; KILL); Stage-1 pack `01_screen/data/shortlist_enriched/OMDA.json` |
| **Verdict** | **KILL** for the 5-10x mandate. Final **P5_touch 2.4%, P5_terminal 1.2%, P10_touch 0.5%**. Resolved base Y5 = **1.78x P0**; probability-weighted Y5 = 1.49x. |

**Where the two sides stand.** Both sides fail OMDA against the >50% bar by more than an order of magnitude. They disagree on three things:
- how dangerous the Cigna/Evernorth contract expiry on 2026-12-31 is;
- how fast revenue decelerates;
- how much the earnings-quality issues matter.

**What I checked myself today.** I pulled these primary sources directly:
- SEC submissions index and XBRL companyfacts;
- the Q3-26 10-Q full text;
- the Q3-26, Q4-25 and Q3-25 earnings releases (8-K Ex-99.1);
- the DEF 14A;
- the FY25 10-K, **including Exhibit 10.2(d), Amendment No. 3 to the Evernorth/Cigna MSA, which neither side read**;
- the evernorth.com EncircleRx page;
- IBKR and yfinance.

Scratch files are in `/tmp/claude-0/s/834364320345/scratchpad/OMDA/judge/` (model: `judge_model.py`, output `judge_model_out.json`).

---

## 1. Contradictions resolved

"Verified = yes" means I re-pulled the fact today from a primary source myself.

| # | Issue | Bull | Bear | My evidence | Ruling | Verified |
|---|---|---|---|---|---|---|
| 1 | **P0** | $12.24 (IBKR 18:13 UTC) | $12.35 (IBKR 20:59:59 UTC) | My IBKR snapshot: last $12.35, ts 1796849999 = 2026-12-09 20:59:59 UTC. yfinance close $12.35. The bull's multiples are overstated by 0.9%. | **bear** | yes |
| 2 | **Cigna/Evernorth contract expiry (63% of revenue)**: cliff or routine? | Renewal status UNVERIFIED. "Renewals of this kind are often papered late," but the MFN clause makes a price concession likely. | "UNVERIFIED, 22 days before expiry." Pre-mortem: repricing in Jan-Mar 2027, then loss of the SOW in 2029. "Cigna is already routing GLP-1 populations to competitors." | **DEF 14A (verified):**<br>- The MSA expires 2026-12-31 "but continues beyond such date with respect to any SOW with a later termination date."<br>- Evernorth may terminate any SOW for convenience.<br>- MFN "prospectively match the lower pricing."<br>- Omada pays Evernorth an administrative fee built into the pricing.<br>**New primary fact. FY25 10-K Ex-10.2(d), Amendment No. 3:**<br>- Signed 2025-10-29 and **effective retroactively as of 2025-01-01**.<br>- Recital: "the Agreement included an expiration date on December 31, 2024, but ... **has remained in full force and effect continuously since January 1, 2020**."<br>- Purpose: "to ensure continuity of services, while also **allowing time to negotiate and implement revised agreement structures**."<br>- New term: "until the later of December 31, 2026 or the termination or expiration of all Statements of Work."<br>**So the last expiry ran 10 months unpapered with no break in service.**<br>**Other checks:**<br>- No 8-K Item 1.01 since then (submissions index, fetched today). The Q3-26 10-Q exhibit index has no MSA amendment.<br>- Cigna-affiliate revenue is **still growing: +28.8% YoY in Q3-26** ($57.7M vs $44.8M) and **+40.8% in 9M-26** (10-Q income-statement footnotes).<br>- EncircleRx Vendor+ lists Form Health, Virta and Vida "Starting January 1, 2026," with no Omada (evernorth.com, fetched today). That exclusion has run for 9 months with no visible hit to Cigna revenue. | **split** (evidence-derived).<br>**The bull is right** that a missing amendment is not evidence of non-renewal. The 2024-25 precedent proves late, retroactive papering. The bear's "22-day cliff" framing is wrong.<br>**The bear is right** that a repricing is coming. Cigna itself wrote "revised agreement structures." The levers are MFN, the admin fee, termination for convenience, and a competing vendor program.<br>**Resolved weights:** non-renewal tail **7%** (lower than the bear implies); repricing bear case **33%**. | yes |
| 3 | **FY27-31 revenue path** | FY27 +19% (= consensus $412.5M), then +16/+14/+12/+11%. FY31 = $675M. | FY27 +13%, anchored on the "Q4-26 exit run-rate +14.5-17.1%," then +12/+11/+10/+9%. FY31 = $581M. | **XBRL / Ex-99.1:** Q4-25 revenue was $75.846M. The FY26 guide of $344-346M implies Q4-26 of $86.8-88.8M (**+14.5% to +17.1%**, a 3.8% QoQ decline). The arithmetic is correct.<br>**Q3-25 Ex-99.1 (verified):** the FY25 guide was $251.5-254.5M, implying Q4-25 of $67.1-70.1M (+40-46%). **Actual Q4-25 was $75.8M (+58%), a 10.5% beat against the implied midpoint.**<br>**Q4-25 Ex-99.1 (verified):** the initial FY26 guide was $312-322M (+22%). It is now $344-346M (+33%).<br>**Against that:**<br>- Services revenue per average member fell **~4.1%** YoY (services +35.3%, average members +41%; 10-Q MD&A).<br>- -$2.9M (Q3) and -$6.5M (9M) are attributed to "lower average service fees per member."<br>- The top five partners are 78% of revenue.<br>- Consensus (yfinance, today): Q1-27 $95.1M (+21.9%); FY27 $412.5M, **with a low estimate of $406M (+17.6%)**. | **split**, set by evidence rather than by midpoint.<br>The bear's anchor is a guide-implied number from a company that has beaten its implied Q4 by ~10%. Its FY27 figure (~$390M) sits below every analyst estimate.<br>The bull's "consensus" FY27 ignores per-member price erosion and the Cigna repricing.<br>**Resolved:** FY26E $347M; FY27 +17%, then +14/+12/+10/+9%. **FY31 = $621M.** | yes |
| 4 | **Margin path and earnings quality** | GAAP operating margin 10% (FY29) / 15% (FY31). The material weakness is **not mentioned**. | 8% / 12%. Unremediated MW, credit allowance 2.7x, interest 53% of pre-tax, $2.4M "one-time" tax charge, SBC rising. | **10-Q Item 4 (verified):** disclosure controls "**not effective** ... because of the material weakness." Allowance $3.423M vs $1.286M (**2.66x** YoY; 6.6% of gross AR), including a $461K "other adjustment" in Q3. G&A "$2.4 million one time charge related to tax obligations." **TTM interest income $7.47M = 53.2% of pre-tax income of $14.03M** (XBRL). **Offsetting fact (XBRL):** TTM incremental operating margin is 29% (operating income -$22.4M → +$6.9M on +$100.7M revenue); Q3-26 GAAP operating margin is 5.3%, or 7.9% excluding the $2.4M charge. | **bear on the facts.** The bull's omission of the MW is a real gap. **Margin resolved at 13% FY31 / 9% FY29.** This applies a ~25% incremental margin to FY26E operating income of ~$5M. That is below the verified TTM 29% because of the coming Cigna repricing (each 5% concession is ~$11.5M) and SBC still rising ($5.85M in Q3, 6.4% of revenue). | yes |
| 5 | **Dilution** | 3%/yr from 73.26M gross → 84.9M at FY31 | 3.5%/yr → 87.0M | **10-Q Note 7:**<br>- 3.429M RSUs granted in 9M-26 at $14.10 ($48.3M), equal to ~3.9M shares at P0 (5.3% of 73.3M gross).<br>- 2025 Plan evergreen: 5%/yr; ESPP evergreen: 1%/yr (2026-2035).<br>- No buyback.<br>**Cover shares:** 57.575M (2025-08-05) → 62.038M (2026-11-03). | **bear.** At prices of $12-20, the current dollar grant budget is ≥3.5%/yr. **87.0M diluted at FY31.** | yes |
| 6 | **Net cash path / FCF quality** | Net cash $650M at FY31 | $611M. 9M-26 FCF only $2.5M; most of the 2026 cash build came from option exercises. | **XBRL:** 9M-26 OCF $7.313M - PP&E $0.342M - capitalized software $4.512M = **$2.459M FCF**. Option proceeds $19.984M. Cash $222.0M → $243.2M. Q4-25 FCF $20.0M (seasonal). TTM FCF $22.5M (6.8%); after SBC, $3.1M. | **split.** The bear is right that 2026 cash growth was option-funded. FCF still scales with adj. EBITDA (FY26 guide $32-34M vs $6M in FY25). **Resolved:** FCF margin ramps 8% → 15% plus 3% interest, giving **$697M net cash at FY31** (no M&A). Sensitivity: ±$50M = ±$0.57/share (±0.05x), not decision-relevant. | yes (inputs) |
| 7 | **Probability chain inputs** | P(bull) 3%; ×1.2 volatility; ×0.55 concentration; ×0.8 deceleration; no quality haircut → 3.8% ("≈4%") | P(bull) 1.5%; ×1.1 volatility; ×0.5; ×0.75; ×0.85 quality; ×0.9 distance → 2.0% | **GBM arithmetic re-run:** zero expected return, 5-year touch of 5x = 10.1% at σ=0.64 and 7.6% at σ=0.55. Both sides computed correctly. Realized 1-year volatility is 64.0% (yfinance, today) and the IBKR 30-day figure is 80.7%. **The cohort's own volatility is not in `base_rates.json`, so neither side's volatility multiplier is verifiable.** | **split, item by item:**<br>- volatility ×1.1 (bear; post-IPO volatility decays);<br>- Cigna ×0.55 (bull; issue 2 evidence cuts the cliff risk);<br>- deceleration ×0.8 (bull; issue 3);<br>- quality ×0.9 (bear direction; issue 4);<br>- distance ×0.9 (bear).<br>**P(bull) = 2%.** | partly (GBM, volatility) |

**Notes on the rulings**

- **Issue 2 is the most decision-relevant finding, and it cuts both ways.** The Amendment No. 3 recital shows that Omada and Cigna have operated past a nominal MSA expiry before without disruption. So the absence of an 8-K by 2026-12-09 says almost nothing. The same document also shows that Cigna wanted time to "negotiate and implement revised agreement structures." Three further facts point toward a repricing rather than a clean extension:
  - the MFN clauses;
  - the admin fee: Omada paid $25.6M of related-party S&M in 9M-26, 15.5% of Cigna revenue (10-Q footnote 5);
  - EncircleRx Vendor+ listing three direct competitors.

  The best case (a clean multi-year extension) re-rates the stock toward $19-25 (1.5-2x). It does not create a 5x path.
- **Issue 3: the bear's +13% is not the honest midpoint.** The company guided Q4-25 at +40-46% and printed +58%. It guided FY26 at +22% and will print ~+33%. A guide-implied Q4-26 of +14.5-17.1%, still with a QoQ decline, is more likely sandbagged than a true exit rate.

  That said, three things cap the upside:
  - the guide implies a QoQ revenue decline this year, versus flat QoQ last year (Q3-25 implied +0.9% QoQ at the midpoint);
  - per-member service fees are falling;
  - management guided members down in Q4 (Q3 call, secondary source).

  I put FY27 at +17%, just under the lowest sell-side estimate, and fade growth to +9% by FY31 as the GLP-1 and per-member pricing headwinds compound.
- **Agreed and not contested** (re-verified where marked):
  - **Concentration.** Cigna affiliates are 63% of Q3-26 revenue and 60% of AR; the top five are 78% (10-Q Note 2 and MD&A; verified).
  - **Balance sheet.** No debt, converts, warrants or ATM. Liabilities are $75.4M, all current (XBRL; verified).
  - **Margins.** Services GM is 84.5% in Q3-26 (10-Q; verified). Hardware runs at a -$12.4M gross loss in 9M-26 (verified).
  - **Not re-verified (secondary sources):** Medicare ACCESS non-participation; HCSC 1.5M covered lives.
  - **NOLs.** Federal NOLs are $358.2M. Section 382 usability is UNVERIFIED (the 10-K only warns).
  - **Exit multiple.** Both sides effectively use ~15x EV/EBIT at Y5 (bull 2.2x EV/S ≈ 14.7x EBIT; bear 15x). There is no real dispute on the multiple. The dispute is the margin it is applied to.

---

## 2. Errors found

**Bull**
1. **Stale P0.** It used $12.24 (IBKR 18:13 UTC) against an IBKR last of $12.35 at 20:59:59 UTC. Every multiple is overstated by ~0.9% (base 2.05x → ~2.03x on its own model).
2. **Rounding up.** The chain product is 6.0 × 0.8 × 1.5 × 1.2 × 0.55 × 0.8 = 3.80%, presented as "≈4%."
3. **Run-rate anchoring.** It uses the guide-implied Q4-26 growth (+14.5-17.1%) as the "run-rate" in its deceleration step and its net view ("consensus looks optimistic against the ~16% Q4 run-rate"). It does not test that against last year's 10.5% Q4 beat of the implied guide. The error is shared with the bear.
4. **Omission (sourcing, not arithmetic).** It never mentions:
   - the unremediated material weakness and ineffective disclosure controls (10-Q Item 4);
   - the 2.66x credit allowance;
   - the $2.4M tax-obligation charge.

   It does say interest income makes up a large part of net income ("about $7-8M").
5. **Missed supporting evidence.** It did not cite Ex-10.2(d) (Amendment No. 3), which would have turned its "often papered late" from an assertion into a documented precedent.

**Bear**
1. **"22 days before expiry" cliff framing.** Ex-10.2(d) shows the MSA ran past its 2024-12-31 expiry "in full force and effect continuously" and was ratified on 2025-10-29, retroactive to 2025-01-01. An absent amendment is not evidence of non-renewal. The pre-mortem's January-March 2027 sequence assumes a hard break that the contract history does not support.
2. **FY27 +13% is anchored on a guide-implied number.**
   - The same calculation in Nov-2025 implied Q4-25 growth of +40-46%; actual was +58%.
   - The bear's FY27 (~$390M) is below the lowest sell-side estimate ($406M, yfinance).
3. **"Cigna is already routing GLP-1 populations to competitors."** The EncircleRx Vendor+ fact is correct (verified), but the inference is not visible in the numbers. Cigna-affiliate revenue rose +28.8% YoY in Q3-26 and +40.8% in 9M-26, nine months into the Vendor+ program.
4. **Minor.** Services revenue per average member is -4.1% (85.106/62.936 = +35.3% vs +41% members), not -4.3%. Immaterial.

**Spot-checked and correct (both sides):**
- TTM revenue $333.0M (+43.3%); TTM operating income $6.869M.
- FCF $22.49M TTM and $2.46M for 9M-26.
- Interest at 53% of pre-tax; DSO 48.6 days; services GM 84.5%.
- Allowance 6.6% of gross AR; unbilled AR at 56% of net AR.
- Cigna run-rate $231M and $11.5M per 5% concession.
- RSU grant $48.3M = 3.9M shares at P0.
- FD TSM count 68.15-68.20M; GBM touch figures (10.1% at σ=0.64; 7.6% at σ=0.55).
- The bear's re-run of the bull bridge and its weighted 1.26x.

---

## 3. Resolved base case (Year 5 = FY2031; Y3 = FY2029)

**Model:** `/tmp/claude-0/s/834364320345/scratchpad/OMDA/judge/judge_model.py`.

**Starting point:**
- 73.26M gross diluted shares: 62.038M basic (cover, 2026-11-03), 7.631M options and 3.595M RSUs (10-Q Note 6).
- Net cash $243.151M (XBRL, 2026-09-30), plus Q4-26 FCF of ~$15M (Q4-25 was $20.0M), plus ~$62.6M of option proceeds (7.631M × ~$8.20 derived WAEP).

**Operating assumptions:**
- Dilution 3.5%/yr.
- 3% yield on cash.
- Cash taxes ~5% through FY29 (NOLs). Valuation is on EBIT, so the tax rate does not drive the exit.

| Line | FY2029 (Y3) | **FY2031 (Y5)** | Basis |
|---|---|---|---|
| Revenue | $518M | **$621M** | FY26E $347M; +17/+14/+12/+10/+9% (issue 3) |
| GAAP operating margin | 9% | **13%** | Issue 4 |
| EBIT | $47M | **$81M** | |
| Net income (EBIT + interest, low cash tax) | $56M | **$89M** | Interest $12.6M / $17.6M |
| FCF (that year, incl. interest) | $74M | **$110M** | FCF margin 12% / 15% before interest |
| Diluted shares | 81.2M | **87.0M** | 3.5%/yr (issue 5) |
| Exit multiple | 18x EV/EBIT (1.62x EV/S) | **15x EV/EBIT (1.95x EV/S; ~21.6x P/E)** | Both sides' ~15x EBIT at Y5 |
| EV | $841M | **$1,212M** | |
| + Net cash | $493M | **$697M** | Issue 6 |
| Equity value | $1,334M | **$1,909M** | |
| **Price** | **$16.42** | **$21.94** | |
| **Multiple of P0 ($12.35)** | **1.33x** | **1.78x** | |

**Scenarios (Y5 multiple of P0):**

| Scenario | Weight | Y5 multiple | Basis |
|---|---|---|---|
| Repricing bear | 0.33 | 0.70x | The bear's $8.65: Cigna price reset, +2-4% growth, 0.9x EV/S. Roughly reproduced at ~$8.7-9.2. |
| Non-renewal tail | 0.07 | 0.42x | The bull's $4-6 stress case |
| Resolved base | 0.58 | 1.78x | Table above |
| 10x-bull | 0.02 | 10.0x | The bull's 28% CAGR, 26% margin, 7.5x EV/S |

The weighted Y5 multiple is **1.49x**, inside the base-rate median range of 1.1-1.8x.

**What 5x requires on the resolved Y5 balance sheet (87.0M shares, $697M net cash):**
- Equity of $5.37B, so EV of $4.68B.
- That is **7.5x EV/S on the base revenue of $621M**, or 15x EBIT on $312M of EBIT (a 50% margin).
- Realistically it needs ~$935M of revenue (22% CAGR) at a 25% margin and 20x EBIT.
- Both sides already show that path has no verified support.
- 10x needs an EV of ~$10.0B.

---

## 4. Final probabilities and chain

The base rate comes from `05_calibration/base_rates.json`: the $150M-$5B start-cap cohort, 5-year touch ≥5x. The figures across the 7 windows are 5.19 / 2.79 / 7.92 / 6.79 / 7.54 / 5.83 / 5.58%, with a **median of 5.83%**.

| Step | Factor | Result | Evidence (verified unless stated) |
|---|---|---|---|
| 0 | start | 5.83% | Median of the 7 windows |
| 1 | ×0.75 | 4.37% | The base rate is survivors-only, so it is biased upward |
| 2 | ×1.4 | 6.12% | Verified inflection: TTM revenue +43.3%; GAAP operating income positive in 3 of the last 4 quarters; net cash $243.2M (29% of FD cap); EV/S 1.8x vs own history of 1.9-6.4x (XBRL; P0) |
| 3 | ×1.1 | 6.73% | Realized volatility 64% (1 year) / 80.7% (IBKR 30-day). Not the bull's ×1.2: post-IPO volatility should decay, and the cohort's volatility is UNVERIFIED (judgment) |
| 4 | ×0.55 | 3.70% | Cigna 63% of revenue; MFN; termination for convenience; admin fee; "revised agreement structures"; EncircleRx Vendor+ excludes Omada. **Offset:** Amendment No. 3 continuity precedent and Cigna revenue +28.8% YoY. The bull's 0.55 rather than the bear's 0.5 |
| 5 | ×0.8 | 2.96% | Per-member service fees -4.1%; guide-implied QoQ decline in Q4; GLP-1 coverage headwind. **Offset:** a documented guide-beat history (Q4-25 +10.5% vs implied; FY26 +22% guided → ~+33%) |
| 6 | ×0.9 | 2.67% | Unremediated material weakness heading into the first SOX 404 report; allowance 2.66x; interest is 53% of pre-tax; $2.4M tax charge with open sales-tax exposure |
| 7 | ×0.9 | **2.40%** | Target distance: $61.75 is 2.31x the all-time-high close. A take-out at a normal 30-80% premium is $16-22 |

**Final figures:**
- **P5_touch = 2.4%.** This is P(bull path) 2% plus ~0.4% for partial paths that overshoot on the multiple. A 2025-peak 6.4x EV/S on ~$520M of FY29 revenue plus cash is only ~3.7x, so overshoot paths are thin.
- **P5_terminal = 1.2%.** That is 2.4% × 0.5, the median terminal/touch ratio across the 7 base-rate windows (range 0.24-0.74). It is ≤ P(bull) = 2%, as required, because only the bull scenario is ≥5x at Y5.
- **P10_touch = 0.5%.** That is 2.4% × 0.2, the median 10x/5x touch ratio (range 0.09-0.30). The 10x-bull reaches exactly 10.0x only at Y5, and only at 7.5x EV/S, so P10 should be about a quarter of P(bull).
- **Consistency checks:**
  - P10_touch 0.5% ≤ P5_terminal 1.2% ≤ P5_touch 2.4%.
  - P5_terminal ≤ P(bull) 2%.
  - The scenario weights sum to 1.00.
- **CIO bar (P5_touch > 50%): fails by ~20x.**

---

## 5. Verdict: **KILL** (for the 5-10x mandate)

1. **The 5x arithmetic does not close.** It needs a ~$5.4B equity value in 2031: ~22% revenue CAGR for five years, a 25% margin and a premium multiple. Every verified leading indicator points to decelerating growth with falling unit price. The re-rating that is on the table (a clean Cigna extension plus a guide beat) is worth $19-25, or 1.5-2x.
2. **The counterparty holds the levers.** Cigna/Evernorth controls 63% of revenue. It can exercise MFN, terminate for convenience, adjust the admin fee, and steer volume to its competing vendor program. Its own amendment says "revised agreement structures" are being negotiated. I rule that the bear over-dramatized the 12/31 date. That lowers the tail risk, not the cap on upside.
3. **Why not Watchlist Only.** No plausible near-term event (renewal, FY27 guide, HCSC go-live) moves P5_touch above ~4-5%, an order of magnitude below the bar. The net-cash floor (~$243M, ~29% of FD cap) and possible re-rating make this a value/event idea for a different mandate.

**Graveyard entry:** OMDA is a real, newly profitable virtual-care grower, but 63% of its revenue sits with Cigna/Evernorth, which holds MFN pricing, a for-convenience exit and its own competing vendor list, and has put the contract into "revised agreement structures" talks. Even a clean renewal with continued guide beats resolves to ~1.8x by 2031, and 5x needs ~$5.4B of equity (2.3x the all-time high), so P5_touch is ~2.4%, far below the 50% bar.

---

## 6. Sources

**IBKR:** `get_price_snapshot` conid 789886445, fields last / bid_ask / prior_close / misc_statistics / historical_vol. Last $12.35 at ts 1796849999 (2026-12-09 20:59:59 UTC), status REALTIME.

**SEC EDGAR (CIK 1611115), all fetched 2026-12-09/10 by me:**
- **Submissions index** `https://data.sec.gov/submissions/CIK0001611115.json`: none of the 8-Ks filed since 2025-06-09 carries Item 1.01 (items seen: 2.02, 5.02, 5.03, 5.07, 8.01, 9.01); latest filings are the Form 144 (2026-12-09) and Form 4s (2026-12-08).
- **XBRL companyfacts** `https://data.sec.gov/api/xbrl/companyfacts/CIK0001611115.json`, tags used:
  - RevenueFromContractWithCustomerExcludingAssessedTax
  - CashAndCashEquivalentsAtCarryingValue
  - InvestmentIncomeInterest
  - NetCashProvidedByUsedInOperatingActivities
  - ProceedsFromStockOptionsExercised
  - Liabilities
  - dei:EntityCommonStockSharesOutstanding
- **10-Q Q3-26**, accn 0001628280-26-071654: https://www.sec.gov/Archives/edgar/data/1611115/000162828026071654/omda-20260930.htm. Used:
  - income statement and related-party footnotes;
  - Note 2 concentration; Note 4 allowance rollforward; Note 7 RSUs and evergreens; Note 8 Cigna cash flows;
  - MD&A (per-member fees, $2.4M tax charge, top-five share);
  - Item 4 (material weakness); exhibit index.
- **8-K Ex-99.1 Q3-26** (accn 0001628280-26-070989): FY26 guide $344-346M and adj. EBITDA $32-34M, up from $334-340M.
- **8-K Ex-99.1 Q3-25** (accn 0001628280-25-050158), `q3pressrelease.htm`: FY25 guide $251.5-254.5M.
- **8-K Ex-99.1 Q4-25** (accn 0001628280-26-015153): initial FY26 guide $312-322M.
- **10-K FY25** (accn 0001628280-26-015637): exhibit list (MSA dated 2020-01-01; Amendments 1-3) and §382 warning.
  - **Ex-10.2(d)** `cignaevn-amend3tomsawith.htm`: Amendment No. 3, effective 2025-01-01, signed 2025-10-29.
- **DEF 14A** (accn 0001628280-26-027923): MSA and SOW expiry dates, termination for convenience, MFN, admin fee.

**Market data and web:**
- yfinance (fetched 2026-12-10 for 2026-12-09 data): OMDA daily history (ATH close $26.78 on 2025-10-28; close $12.35 on 2026-12-09; 1-year realized volatility 64.0%); revenue_estimate (Q1-27 $95.1M; FY27 $412.5M, low $406M); info (short interest 8.87M = 14.6% of float; 12 analysts, mean target $26.5).
- https://www.evernorth.com/consultant-encirclerx (fetched today): Vendor+ partners Form Health, Virta, Vida, "Starting January 1, 2026"; Omada not mentioned.
- Web search ("Omada Health Evernorth Cigna agreement renewal 2027"): no renewal announcement found.

**Calibration and inputs:**
- `05_calibration/base_rates.json`
- `02_dossiers/OMDA_bull.md`, `03_redteam/OMDA_bear.md`, `01_screen/data/shortlist_enriched/OMDA.json`

**Secondary items not re-verified (used only qualitatively):**
- Q3-26 call quotes (Motley Fool via Webull);
- Medicare ACCESS non-participation (Fierce / Boston Globe);
- HCSC covered lives;
- Hinge/Virta/Sword data;
- the bear's repricing-scenario price ($8.65).
