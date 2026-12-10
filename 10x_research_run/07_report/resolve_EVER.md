# EVER (EverQuote, Inc.): Stage-4 Reconciliation (CIO desk)

| Field | Value |
|---|---|
| Ticker | EVER (Nasdaq, Class A), IBKR conid 324062315, CIK 1640428. Dual class: Class B carries 10 votes per share. |
| **P0** | **$29.57**: IBKR `get_price_snapshot` last, status REALTIME, ts 1796849990 = **2026-12-09 20:59:50 UTC**. The snapshot was fetched at about 2026-12-10 00:03 UTC and returned the same last print the bear used. It is a post-close print: `is_close` false, bid/ask $28.09/$29.97. IBKR 52-week low/high: $13.88 / $31.20; 13-week low $17.38; 30-day historical vol 68.5%; implied vol 59.5%. |
| P0 cross-check | yfinance regular-session close on 2026-12-09 was **$29.59**. The bull used $29.49 (IBKR, 18:02 UTC), so its multiples of P0 are overstated by 0.3%. That is immaterial, so I do not restate them. |
| 5x / 10x price | **$147.85 / $295.70**. At 39.24M fully diluted shares that is **$5.80B / $11.60B** of equity, against $1.16B today. 5x is **2.3x the all-time monthly high** ($63.44, Jul-2020, yfinance). |
| Date | 2026-12-09 |
| Inputs | Bull: `02_dossiers/EVER_bull.md` (P5_touch 2.5%, base 2.10x). Bear: `03_redteam/EVER_bear.md` (KILL; P5_touch 1.5%, base 1.54x). Stage-1 pack: `01_screen/data/shortlist_enriched/EVER.json`. |
| **Verdict** | **KILL** for the 5-10x mandate. **P5_touch 1.8%, P5_terminal 0.6%, P10_touch 0.3%.** Resolved base case Y5 = **1.65x P0** (1.41-1.88x across 8-12x exit multiples). Probability-weighted Y5 is about **1.42x**. |

**What both sides already agree on (verified, not disputed):**
- No debt. The $60M Western Alliance revolver is undrawn.
- Cash was $229.07M at 2026-09-30 (XBRL `CashAndCashEquivalentsAtCarryingValue`, 10-Q accn 0001193125-26-445464).
- No converts, warrants or preferred stock.
- Revenue recognition and DSO (about 33-36 days) are clean.
- The honest answer to ">50% for 5x" is **no**. The fight is over how far below the bar EVER sits and what the base case is worth.

---

## 1. Contradictions resolved

**Primary sources re-verified in this task (fetched 2026-12-09/10):**
- SEC XBRL companyfacts CIK0001640428: revenue, AdvertisingExpense, IncomeTaxExpenseBenefit, DeferredIncomeTaxExpenseBenefit, DeferredIncomeTaxAssetsNet, AccountsPayableCurrent, cash, PaymentsForRepurchaseOfCommonStock, InvestmentIncomeInterest.
- 10-Q Q3-26 full text (accn 0001193125-26-445464): Note 2, Note 8 (purchase commitment), Note 10 (related parties), Item 5.
- Q3-26 8-K Ex-99.1 (accn 0001193125-26-443633): Q4 outlook.
- FY25 10-K full text (accn 0001193125-26-066957): Note 2 concentration, Note 13 related parties, valuation allowance.
- Q1-23 10-Q full text (accn 0000950170-23-019073): Progressive and State Farm named.
- IBKR snapshot.
- Secondary sources: yfinance 1.8 (EVER daily and monthly prices; consensus; peer multiples) and one web search (Progressive Q3-26).

| # | Issue | Bull | Bear | Ruling | Resolved input |
|---|---|---|---|---|---|
| 1 | **Cycle position and FY31 revenue** (largest value driver) | 910 / 960 / 1,040 / 1,110 / **$1,190M**: no down year, ~7.7% CAGR, at 61.5% weight | 900 / 830 / 900 / 990 / **$1,070M**: one mild FY28 pullback (−8%) | **Bear** (note 1) | 913 / 840 / 905 / 990 / **$1,070M** |
| 2 | **Margin path** (VMM trend; FY31 GAAP op margin) | 11.0% rising to **13.5%** | 10.5 / 8.0 / 10.5 / 11.5 / **12.0%** | **Bear**: margin follows the revenue ruling, and Q4 guidance is verified (note 2) | 10.5 / 8.0 / 10.5 / 11.5 / **12.0%** |
| 3 | **Related-party traffic and governance** | Not mentioned. Founder control treated as neutral (×1.0). | Chairman's affiliates supplied **11.4%** of Q3-26 ad spend; payables build; $21M buyback from the chairman | **Bear on the facts** (all verified). Overpricing is **unproven**, so there is no VMM haircut (note 3). | Governance ×0.9 in the P5 chain; no change to base-case margin |
| 4 | **Cash, FCF quality and capital allocation** | Dec-26 cash $254M; FY31 net cash **$710M** credited at par | Owner FCF ~$69M vs headline $115M; $10M/yr M&A, $35M/yr buybacks; FY31 net cash **$554M** | **Bear** (note 4) | Dec-26 $245M (estimate); FY31 **$546M** at par |
| 5 | **Exit multiple** | **10x** EV/GAAP EBITDA (EVER today 10.0x FD) | **9x** (peer median ~8.8x) | **Bull, marginally**: the bear compares on different bases (note 5) | **10x**, with 8x / 12x sensitivity |
| 6 | **AI channel: optionality or threat** | ×1.1 optionality (Luva, Waniwani, pending app approvals) | ×0.8 net threat (three sell-offs; LLM traffic <1%; competitors first) | **Bear on direction**, magnitude trimmed to ×0.85 (note 6) | ×0.85 |
| 7 | **Calibration** (P5_touch) | 2.5% | 1.5% | **Split**, ruled factor by factor (note 7) | **1.8%** |

Diluted share count is not a contested driver. The bear's 39.24M is more accurate than the bull's 39.38M, which used the FY25 option count. I take −0.3%/yr net (bear), giving 38.65M at FY31; the bull's −0.5%/yr would add only about $0.4 per share.

### Notes

**1. Cycle position and revenue (independently verified).**
- **Revenue history** (XBRL, $M): FY21 418.5; FY22 404.1; **FY23 287.9**; FY24 500.2; FY25 692.5. FY26E is about 822 (9M $604.0M plus the Q4 guide midpoint of $218M).
- **Q4-26 outlook:** revenue **$213-223M** (Ex-99.1, 2026-11-02). At the midpoint that is **+11.6% YoY**, against +25.4% in Q3. FY27 consensus is **$913.2M (+11.0%)** and Q1-27 consensus +12.75% (yfinance, 2026-12-09).
- **Concentration, verified:**
  - Q3-26: the largest customer was **34%** of revenue and the second 11% (10-Q Note 2). Q3-25 was also 34% / 10%.
  - FY24: 39%. FY25: 38% / 11%. FY23: **18%** (FY25 10-K Note 2).
- **The 2023 crash had a name.** The Q1-23 10-Q risk factor reads: "Sales to Progressive Casualty Insurance Company accounted for **34%** of our revenue for the three months ended March 31, 2023 and 21% … for the year ended December 31, 2022 … under short-term agreements and may decrease or cease doing business with us at any time with no notice."
- **The bear's deduction checks out.** Progressive in Q1-23 was 0.34 × $109.2M ≈ $37.1M. FY23's largest customer was 18% × $287.9M = $51.8M, so Progressive's Q2-Q4 2023 spend was **≤ $14.7M** in total. Revenue fell from $109.2M (Q1-23) to $55.0M (Q3-23).
- **Carrier cycle.** Progressive's Q3-26 combined ratio was **88.7** with net premiums written **+4%** (Progressive monthly release via stockanalysis.com and Insurance Business, 2026-10; web search 2026-12-09, secondary). That is a 7-point cushion to its 96 target, so near-term spend can hold. But premium growth has stalled, and the setup resembles the run-up to 2022-23.
- **Why the bear wins.**
  - The bull's own dossier says a carrier pullback within five years is "more likely than not" (bull §6). Yet its 61.5%-weighted base case has **no** down year. That is internally inconsistent.
  - EVER has had a carrier-driven contraction in every cycle since its IPO: FY22 −3%, FY23 −29%.
- **What the bull gets right.** Peak-to-peak growth FY21 to FY26E was about 14.5%/yr, so a 5.4% FY26-31 CAGR is not generous. However, that run rode record rate-driven premium growth that has now stopped. I keep the bear's FY31 figure of $1,070M and treat a no-cycle path ($1,240M) as the "upside" scenario.

**2. Margin path (independently verified).**
- **Annual VMM** (revenue minus XBRL `AdvertisingExpense`, divided by revenue): FY22 31.7%, **FY23 34.8%**, FY24 31.0%, FY25 27.7%. TTM to Q3-26 is 28.1% and Q3-26 alone 28.7%.
  - VMM is *highest at the trough*. This partly cushions a pullback, which is why my FY28 margin is 8%, not negative.
- **Q4-26 guide** (Ex-99.1): VMD **$57-60M** and adj. EBITDA **$29-32M** on $213-223M of revenue. That is **26.8% VMM** and **14.0% adj. EBITDA margin** at the midpoints, against 28.7% and 16.3% in Q3-26.
  - Less SBC (2.87% of revenue TTM, XBRL) and D&A (~0.45%), GAAP EBIT is about **10.7%**.
  - The 10-Q Item 5 pRSU amendment explicitly cites "the possible impact on 2027 Adjusted EBITDA of the Company's expected increased investment in AI".
- **TTM GAAP op margin** is 11.2% ($89.5M, XBRL). That includes a **$4.0M** fee to exit an $18.5M five-year advertising commitment (10-Q: "remaining $15.5 million commitment was terminated in exchange for a $4.0 million payment"). Ex-fee it is 11.7%.
- **Why 12.0% is right for FY31.** At $1,070M of revenue, with ~27-28% VMM and overhead growing about 5%/yr from ~$140M, the arithmetic gives 11-12%. The bull's 13.5% needs the bull's $1,190M revenue. Ruling: bear.

**3. Related-party traffic (independently verified; new in the bear file).**
- **Disclosure.** 10-Q Q3-26 Note 10: "related-party affiliates receive payments for providing website visitor referrals."

| Period | Expense | Paid | Source |
|---|---|---|---|
| Q3-26 | **$17.7M** (vs $12.7M; +39%) | $11.2M | 10-Q Note 10 |
| 9M-26 | **$42.5M** (vs $31.3M) | $34.7M | 10-Q Note 10 |
| FY25 / FY24 / FY23 | $41.2M / $14.5M / $3.6M | | FY25 10-K Note 13 |

- **Share of advertising expense** (XBRL `AdvertisingExpense`): **11.4%** in Q3-26 ($17.7M of $155.4M), 9.9% in 9M-26, 8.2% FY25, 4.2% FY24, 1.9% FY23. The bear's figures are exact.
- **Payables:** amounts due to related-party affiliates were **$11.4M** at 9/30/26 vs $3.7M at 12/31/25. That is about 59 days of related-party expense.
- **The $21.0M buyback** of 900,000 shares from Link Ventures (the chairman's entity) at $23.33 on 2025-08-11 is confirmed in 10-Q Notes 6 and 10.
- **Ruling.**
  - The bull's omission is a material diligence gap.
  - But neither side shows that EVER overpays. The bear's "10% overpayment = 0.7 pt VMM" is hypothetical (UNVERIFIED), so I do not cut base-case margins.
  - The fact does justify a governance factor below 1.0 in the P5 chain:
    - the controller is paid on both sides;
    - control is dual-class (Class B ≈ 52.7% of votes by itself per the 10-Q share counts; the bear's DEF 14A figure is 57.1% including the chairman's Class A, and both numbers are consistent);
    - any ≥5x takeover needs the controller's consent.

**4. Cash and FCF quality (independently verified).**
- **Tax normalization.** The Q4-25 income-tax line was a **−$38.19M** benefit (XBRL: FY25 −$37.488M less 9M-25 +$0.702M). The gross valuation-allowance release was $48.5M (FY25 10-K).
  - 9M-26 tax expense was $17.98M, of which **$12.95M was deferred** (XBRL `DeferredIncomeTaxExpenseBenefit`).
  - The net DTA fell from $38.70M (12/31/25) to $25.75M (9/30/26) (XBRL), about $4.3M per quarter.
  - Cash taxes therefore normalize around 2028, as the bear says.
- **Working capital.** AP was $83.6M at 9/30/26 vs AR of $79.9M. AP fell 44% in 2023, from $30.68M to $17.20M (XBRL `AccountsPayableCurrent`). Working capital reverses in a pullback; I charge −$5M in FY28.
- **Capital allocation.** 2026 buybacks were $29.0M (XBRL). The new $50M program started 2026-10-21. The credit amendment permits $15M of investments.
- **Ruling: bear.** Starting cash is about $245M at Dec-26. That is an **ESTIMATE**: Q4 FCF and Q4 buybacks are unreported. I run $35M/yr of buybacks and $10M/yr of AI investments or M&A at zero value. This gives **$546M** of FY31 net cash, credited at par. I do not apply the bear's further 80% cash credit because there is no evidence of value-destroying M&A.

**5. Exit multiple (re-pulled from yfinance, a secondary source).**
- **Peer EV/EBITDA** (yfinance, 2026-12-09): MAX 9.25x, QNST 15.8x, TREE 7.3x, SLQT 8.4x. The median is ~8.8x, so the bear's number is right.
- **On the same yfinance basis, EVER itself is 9.1x** (basic-share EV of ~$822M).
  - The bull's 10.0x is on **fully diluted** EV ($932M) over GAAP EBITDA without SBC add-back ($93.1M, Stage-1 pack). The bridge uses that same definition.
  - Applying a basic-share peer median (8.8x) to an FD-share bridge mixes bases. Like for like, EVER trades at about the peer median today, not at a premium.
- **The bear's peak-earnings argument also undercuts its own 9x.** Its FY31 earnings are a *post-pullback recovery* year, not peak earnings.
- **Ruling: bull, marginally.** The base uses 10x (~13.7x ex-cash P/E). The 8x and 12x sensitivities are shown. The gap is only about $3.5/share (0.12x of P0).

**6. AI channel (price moves re-pulled from yfinance; the CEO quote is UNVERIFIED as verbatim).**
- **Daily closes** (yfinance): 2026-02-11 **−9.1%** (intraday low −11.5%); 2026-09-22 **−14.4%**; 2026-09-23 **−9.8%** to $17.63. The market has repriced EVER down on agentic-AI news three times in 2026.
- **The other side.** The +19.9% jump on 2026-11-03 followed the Q3 print, including the AI narrative. The CEO's "<1% of traffic from LLMs" comes from a third-party transcript (webull) and is UNVERIFIED as verbatim.
- **Ruling: bear on direction.** No AI revenue is disclosed, and competitors (Insurify, MediaAlpha) were first into agent channels (press; not re-verified). Part of the downside is already inside the volatility factor, so I trim the bear's ×0.8 to **×0.85**.

**7. Calibration, ruled factor by factor** (section 4).
- **Bear wins:** AI (×0.85, not ×1.1) and governance (×0.9, not ×1.0).
- **Bull wins:** share loss to QNST stays (×0.95; QNST auto +42% vs EVER auto +20.8% in the same quarter, per Ex-99.1 and press recaps).
- **In between:** volatility ×1.25 (bull 1.3, bear 1.2).
- **Common to both and verified:** the own-history factor ×0.7 (yfinance monthly, recomputed):
  - 43 sixty-month windows since the IPO; 16.3% touched 5x, but every touching window started at **≤$11.34**.
  - Windows starting ≥$13 (35 of them): best 4.88x.
  - Windows starting ≥$20 (24): best **3.13x**, median terminal **0.61x**.
  - Terminal ≥5x: **0 of 43**.

---

## 2. Errors found

| # | Side | Error | Effect |
|---|---|---|---|
| 1 | Bull | **Internal inconsistency.** It calls a carrier pullback within five years "more likely than not" and weights its Bear at 0.37, yet the 61.5%-weight base has five straight up years to $1,190M. | Base Y5 overstated by about 0.45x (2.10x vs 1.65x resolved). |
| 2 | Bull | **Omitted related-party traffic** with the chairman's affiliates: $41.2M FY25 and 11.4% of Q3-26 ad spend (10-Q Note 10; FY25 10-K Note 13). It also missed the $21.0M buyback from Link Ventures. | Diligence gap. It changes the governance factor, not the base margin. |
| 3 | Bull | **FD share count used the 12/31/25 option count** (1,056,142). The 10-Q equity statement shows 191,935 exercised in 9M-26. FD is 39.24M, not 39.38M. | Immaterial (0.35%). |
| 4 | Bull | **"TTM net income inflated by the $48.5M valuation-allowance release."** The P&L effect in the TTM window was a **$38.19M** Q4-25 tax benefit (XBRL); $48.5M is the gross allowance released (10-K). | Overstates the one-off by about $10M. No effect on the bridge, which taxes at 24%. |
| 5 | Bear | **Exit-multiple basis mismatch.** It uses the yfinance peer median (8.8x, basic-share EV) to cut an FD-share bridge where EVER is 10.0x. On the same yfinance basis EVER is 9.1x, in line with peers. | About −$3.5/share in its corrected base. |
| 6 | Bear | **2026-09-23 move given as −8.2% to $18.01.** The yfinance close was **$17.63 (−9.8%)**, probably an intraday quote versus the close. The 2026-09-22 move is −14.4% at the close, not −15%. | Immaterial. It understates the bear's own point. |
| 7 | Bear | **Cash-credit haircut** ("80% cash credit, −$2.9/share") is listed as a correction but not applied in its $45.46 corrected base. | Presentation only. |

**Verified correct (no error):**
- Bear: VMM table (Q1-23 32.6%, Q3-23 35.3%, Q4-23 37.2%, Q4-25 25.3%, Q3-26 28.7%); owner-FCF tax arithmetic (24% × $93.6M − $5.3M current tax = $17.2M); related-party days (~59); TSM option figure (+534k).
- Bull: TTM VMM 28.1%; EV/Sales 1.17x; EV/EBITDA 10.0x; 9M-26 ETR 24.3%; concentration table.
- Both: 5x/10x price arithmetic.

---

## 3. Resolved base case

**Model.** Python, scratch `/tmp/claude-0/s/834364320345/scratchpad/EVER/resolved_bridge.py`, run 2026-12-10 UTC.

**Assumptions:**
- Bull conventions: tax 24%; interest at 2.5% of opening cash; D&A 0.5%, SBC 2.8% and capex 0.8% of revenue; FCF = NI + SBC + D&A − capex.
- Working capital: −$5M in FY28.
- Capital allocation: buybacks $35M/yr and AI investments/M&A $10M/yr.
- Shares: FD 39.24M falling 0.3%/yr.
- Exit: 10x EV / (EBIT + D&A).

| Line ($M unless noted) | FY27 | FY28 | FY29 (Y3) | FY30 | **FY31 (Y5)** |
|---|---|---|---|---|---|
| Revenue | 913 (consensus) | 840 (−8%) | 905 | 990 | **1,070** |
| GAAP operating margin | 10.5% | 8.0% | 10.5% | 11.5% | **12.0%** |
| EBIT | 96 | 67 | 95 | 114 | **128** |
| Net income (incl. interest, 24% tax) | 78 | 57 | 79 | 94 | **106** |
| FCF | 100 | 73 | 101 | 119 | **133** (12.4%) |
| Net cash, year end (Dec-26 start $245M, an estimate) | 300 | 328 | 384 | 458 | **546** |
| Diluted shares (M) | 39.12 | 39.01 | 38.89 | 38.77 | **38.65** |
| EBITDA (EBIT + D&A) | 100 | 71 | 100 | 119 | **134** |
| Exit multiple | | | 10x | | **10x** EV/EBITDA (~13.7x ex-cash P/E; 17.7x P/E incl. cash) |
| Equity value | | | 1,379 | | **1,883** |
| **Price** | | | **$35.48** | | **$48.72** |
| **Multiple of P0 ($29.57)** | | | **1.20x** | | **1.65x** |

**Sensitivity and scenarios (same model):**
- **Resolved base at other exits:** 8x gives $41.80 (**1.41x**); 9x (bear) $45.26 (1.53x); 12x $55.64 (**1.88x**).
- **Bull base replicated:** $1,190M revenue, 13.5% margin, 10x, $717M cash: $62.06 (2.10x). That matches the bull's 2.10x.
- **Upside (no cycle):** $1,240M revenue (~8.6% CAGR), 13% margin, 10x: $60.86 (**2.06x**).
- **Bear (2023-style FY28 −23%, op loss, 7x):** $21.23 (**0.72x**). Y3 is $13.82 (0.47x). The bear's deep-bear pre-mortem is $12.35 (0.42x).

**Scenario weights:** Bear 0.33 (0.42-0.72x), Base 0.55 (1.65x), Upside 0.112 (2.06x), 10x-bull 0.008. The expected Y5 multiple is **~1.42x**, inside the base-rate median band of 1.1-1.8x.

**What 5x at Y5 needs on resolved inputs:**
- Equity of $5.71B (38.65M × $147.85), or EV of $5.17B after $546M of cash.
- At 10x that is **$517M of EBITDA, 3.9x the resolved FY31 figure**.
- At 15x (QNST's current multiple, the peer high) it is **$345M**, e.g. $1.85B of revenue at an 18% operating margin.
- That means an 18% revenue CAGR for five years with no carrier cycle, plus a GAAP margin about 1.5x the best quarter (12.3%) and about 2x the best full year (8.4%, FY25).
- No combination inside EVER's demonstrated range gets there.

---

## 4. Final probabilities and chain

**Anchor** (`05_calibration/base_rates.json`, start caps $150M-$5B, 7 windows), medians:
- touch ≥5x: **5.8%** (range 2.8-7.9%);
- touch ≥10x: **1.0%** (0.5-2.4%);
- terminal ≥5x: **2.6%** (0.9-5.9%);
- median terminal multiple 1.24x.

The task's typical value of 6% is used as the start.

**P5_touch chain:**

| Step | Factor | Running | Verified evidence |
|---|---|---|---|
| Base rate | | **6.0%** | base_rates.json |
| Survivorship (the sample is survivors only) | ×0.8 | 4.8% | base_rates note; both sides agree |
| Volatility | ×1.25 | 6.0% | IBKR 30-day HV 68.5% and IV 59.5% (2026-12-09); 52-week range $13.88-$31.20 (2.25x) |
| Peak-cycle entry plus a 34% customer | ×0.6 | 3.6% | Top customer 34% in Q3-26 (10-Q). Progressive went from 34% in Q1-23 to ≤$14.7M over Q2-Q4 2023 (Q1-23 10-Q; FY25 10-K). Q4 guide +11.6%, VMM 26.8% (Ex-99.1). Progressive combined ratio 88.7, NWP +4% (web, secondary). |
| Own price history | ×0.7 | 2.52% | yfinance monthly: windows starting ≥$20 max out at 3.13x; ≥$13 at 4.88x; terminal ≥5x 0/43; 5x target = 2.3x the all-time high |
| AI channel (net threat, not optionality) | ×0.85 | 2.14% | Closes of −9.1% (2026-02-11), −14.4% (2026-09-22) and −9.8% (2026-09-23); no AI revenue disclosed |
| Governance (controller paid on both sides; dual class blocks the takeover route) | ×0.9 | 1.93% | 10-Q Note 10: $17.7M Q3-26 related-party traffic, 11.4% of advertising; $21.0M buyback from Link Ventures |
| No share gain vs the closest peer | ×0.95 | **1.83%** | EVER auto +20.8% (Ex-99.1) vs QNST auto +42% (press recaps; secondary) |
| **P5_touch** | | **≈ 1.8%** | |

**Cross-checks on P5_touch.**
- **Scenario consistency.** The touch paths are the 10x-bull fundamental path (0.8%; it crosses 5x around FY29-30 at a 15-20x multiple) plus a 2020-style sentiment spike on base-like fundamentals (~1%). Total ~1.8%. ✓
- **GBM.** A zero-drift GBM at σ = 60-68% gives about 9-11% (both sides computed this). It is an upper bound because EVER's revenue mean-reverts with the carrier cycle.
- **Precision.** The many factors are partly correlated (the own-history windows overlap the 2020 bubble and the cycle), so the honest band is **1-3%**.

**P5_terminal:**
- 2.6% × the net name factor (1.83/6.0 = 0.305) = 0.79%.
- Cap: only the 10x-bull ends at ≥5x at Y5 (P = 0.8%). Upside ends at 2.06x and base at 1.65x.
- EVER's own terminal ≥5x frequency is 0/43.
- **P5_terminal = 0.6%** (≤ P(bull) ✓; ≤ P5_touch ✓).

**P10_touch:**
- 1.03% × 0.305 = 0.31%.
- The 10x-bull reaches 10x only at the very end of the window and only at a 20x multiple, so about half of 0.8% touches.
- **P10_touch = 0.3%** (≤ P5_touch ✓).

| | Bull | Bear | **Resolved** |
|---|---|---|---|
| Base Y5 multiple | 2.10x | 1.54x | **1.65x** |
| Expected Y5 multiple | ~1.8x | ~1.33x | **~1.42x** |
| P(10x-bull) | 1.5% | 0.5% | **0.8%** |
| P5_touch | 2.5% | 1.5% | **1.8%** |
| P5_terminal | 1.0% | 0.5% | **0.6%** |
| P10_touch | 0.6% | 0.3% | **0.3%** |
| CIO bar (P5_touch > 50%) | FAIL | FAIL | **FAIL (~28x short)** |

---

## 5. Verdict: **KILL** (as a 5-10x candidate)

**This is a clean, net-cash, profitable business,** not a fraud short. Revenue recognition, AR and the balance sheet check out. The resolved base case is about **1.65x in five years** (1.4-1.9x across multiples), and the probability-weighted outcome is about 1.4x. Both are respectable, but they are not a 5x.

**It fails the mandate on verified facts:**
1. **Cyclical revenue.** FY26E revenue is 2.85x the FY23 trough and is guided to decelerate to ~12%.
2. **Concentration.** One customer is 34% of revenue on short-term agreements. The last time that was true (Progressive, Q1-23), revenue halved within two quarters.
3. **Margins.** VMM has fallen from 34.8% (FY23) to a guided ~26.8% (Q4-26).
4. **Governance.** The controlling chairman's companies supply 11% of traffic.
5. **The math.** 5x needs ~3.9x the resolved FY31 EBITDA at 10x, or a QNST-level 15x on roughly double the revenue and margin.

**Not Watchlist.** No catalyst in the next 2-4 quarters changes the 5x arithmetic. The bear's three kill tests are the right monitoring list if the desk wants a 1.5-2x value position:
- Q1-27 revenue below $206M;
- VMM below 26% in two 2027 quarters;
- related-party traffic above 15% of advertising.

**Graveyard entry:** EverQuote is a clean, net-cash insurance-lead marketplace, but its revenue is a cyclical rebound (2.85x off the FY23 trough) with a 34% single customer, compressing VMM (26.8% guided) and a controller who supplies 11% of its traffic. The resolved base case is only ~1.65x by 2031, so 5x would need ~3.9x the resolved EBITDA or a 15x multiple on double the revenue through a turning P&C cycle. P5_touch ≈ 1.8%, about 28x short of the >50% bar.

---

## 6. Sources

**SEC EDGAR (CIK 1640428), fetched 2026-12-09/10:**
- XBRL companyfacts: https://data.sec.gov/api/xbrl/companyfacts/CIK0001640428.json
  - Concepts: RevenueFromContractWithCustomerExcludingAssessedTax, AdvertisingExpense, IncomeTaxExpenseBenefit, DeferredIncomeTaxExpenseBenefit, DeferredIncomeTaxAssetsNet, AccountsPayableCurrent, CashAndCashEquivalentsAtCarryingValue, PaymentsForRepurchaseOfCommonStock, InvestmentIncomeInterest, RelatedPartyTransactionExpensesFromTransactionsWithRelatedParty (no post-Q1-23 values).
- 10-Q Q3-26, accn 0001193125-26-445464: https://www.sec.gov/Archives/edgar/data/1640428/000119312526445464/ever-20260930.htm
  - Note 2 (34%/11% Q3-26; 35%/10% 9M-26; AR 31/15/13%); Note 6 (buybacks at $18.59 and $15.82); Note 7 (RSU and pRSU tables); Note 8 ($4.0M termination of the $15.5M commitment); Note 10 (related parties; Link Ventures repurchase); Item 5 (pRSU amendment); Exhibits 10.1/10.2 (Batnac, LLC co-borrower).
- Q3-26 8-K Ex-99.1, accn 0001193125-26-443633: https://www.sec.gov/Archives/edgar/data/1640428/000119312526443633/ever-ex99_1.htm
  - Q4-26 outlook: revenue $213-223M, VMD $57-60M, adj. EBITDA $29-32M. Q3 VMD $62.6M; auto $190.4M (+21%); home $27.7M (+70%).
- FY25 10-K, accn 0001193125-26-066957: https://www.sec.gov/Archives/edgar/data/1640428/000119312526066957/ever-20251231.htm
  - Concentration 38%/11% (FY25), 39% (FY24), 18% (FY23); Note 13 related parties ($41.2M / $14.5M / $3.6M); $48.5M valuation-allowance release; 356 employees.
- 10-Q Q1-23, accn 0000950170-23-019073: https://www.sec.gov/Archives/edgar/data/1640428/000095017023019073/ever-20230331.htm (Progressive 34% Q1-23 / 21% FY22; State Farm 11%).
- Stage-1 pack: `01_screen/data/shortlist_enriched/EVER.json` (TTM revenue $799.3M, op income $89.5M, OCF $121.4M, capex $6.1M, SBC $23.0M, GAAP EBITDA $93.1M, diluted WASO 36.928M).

**Market data:**
- IBKR `get_price_snapshot` conid 324062315 (last, bid_ask, top_status, misc_statistics, historical_vol, implied_vol_underlying): last $29.57, ts 2026-12-09 20:59:50 UTC, fetched about 2026-12-10 00:03 UTC.
- yfinance 1.8 (2026-12-09/10):
  - EVER daily closes (2026-02-11, 2026-09-22/23, 2026-11-03, 2026-12-09 $29.59);
  - monthly prices since IPO (own-history windows; all-time monthly high $63.44, Jul-2020); no splits;
  - revenue_estimate (FY27 $913.2M, +11.0%; Q1-27 +12.75%) and earnings_estimate (FY26 $2.68, FY27 $2.83);
  - short interest 6.20M (25.2% of float);
  - peer EV/EBITDA: MAX 9.25x, QNST 15.8x, TREE 7.3x, SLQT 8.4x, CARG 10.7x; EVER 9.1x.
- `05_calibration/base_rates.json`.

**Web (secondary; search on 2026-12-09):**
- Progressive Q3-26 (combined ratio 88.7; NWP +4% to $22.3B):
  - https://stockanalysis.com/news/pr/36169-progressive-reports-september-2026-results/
  - https://www.insurancebusinessmag.com/us/news/breaking-news/progressives-q3-profit-slips-3-despite-better-underwriting-margin-593580.aspx
- Items taken from the bull/bear files and **not** re-verified here: QNST auto +42%; MAX Q3-26; Insurify agent channels; Triple-I/Milliman NWP −0.6%; S&P GMI combined-ratio forecasts; EVER call quotes (webull and earningswhispers transcripts); DEF 14A ownership (57.1% vote); the 13D/A filings; the 2020 10-K/A material weakness.
