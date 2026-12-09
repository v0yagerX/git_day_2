# PHAT (Phathom Pharmaceuticals, Inc.): Stage-4 Reconciliation (CIO desk)

## Header

| Field | Value |
|---|---|
| Ticker | PHAT (Nasdaq), CIK 1783183, IBKR conid 389073036 |
| **P0** | **$5.23**. Source: IBKR `get_price_snapshot` (SMART), status REALTIME, last-trade ts 1796849994 = **2026-12-09 20:59:54 UTC**. Bid/ask $5.16/$5.27; prior close $5.10; 52-week range $4.585-$18.31; underlying implied volatility 75.7% annualized. Cross-check: yfinance `currentPrice` $5.23. |
| 5x / 10x lines | **$26.15 / $52.30**. On 89.2M fully diluted shares (treasury-stock method, TSM, at P0) that is $2.33B / $4.67B of equity. At those prices, though, the options are in the money (see Errors), so the 5x line needs about **$2.44B of equity and $2.82B of EV, roughly 5.8x FY27 consensus sales**. |
| Scale at P0 | Basic market cap $425.2M (yfinance; 81,291,520 shares). EV is about $844M = fully diluted market cap $466.5M + term loan $175.0M + revenue-interest-financing (RIF) carrying value $387.5M − cash $184.6M (10-Q Q3-26). Undiscounted hard claims are $692M (term loan $178.5M including the final fee, plus $513.6M of RIF still due up to its cap). |
| Date | 2026-12-09 |
| Inputs reconciled | `02_dossiers/PHAT_bull.md` (P5_touch 0.06, base-case Y5 1.41x), `03_redteam/PHAT_bear.md` (P5_touch 0.025, corrected base-case Y5 1.01x, KILL), Stage-1 pack `01_screen/data/shortlist_enriched/PHAT.json` |

**Bottom line.** Both sides already agree PHAT fails the >50% bar by more than an order of magnitude. The real disputes are these:
- whether winning the exclusivity case could re-rate the stock toward 5x;
- the dilution rate;
- whether the gross-margin hit and the Q3 revenue quality are one-offs;
- how to value a single asset with a hard loss-of-exclusivity (LOE) date in May 2032.

On the facts I could verify, the bear wins most of these. I do not accept the bear's higher probability of losing the lawsuit, because the extra evidence behind it comes only from secondary sources. Resolved win-case base Y5 is **1.07x P0**. Probability-weighted Y5 is about **0.7x**. **P5_touch 3.3%. Verdict: Kill.**

---

## Contradictions resolved

| # | Issue | Bull position | Bear position | Ruling | Primary evidence (fetched by me today unless marked) |
|---|---|---|---|---|---|
| 1 | **Can a win on the exclusivity lawsuit re-rate PHAT toward 5x?** (largest driver of P5_touch) | P(touch 5x \| bull scenario) is 0.35 and P(touch \| base) is 0.05. That implies P(touch \| exclusivity upheld) of about 11% (0.0605 / 0.55). A win "is plausibly a 2-4x". | The de-rating came **before** the lawsuit: on 10/22/2026, with exclusivity unchallenged, EV was about $975M, roughly 2.0x FY27 consensus sales. A win restores about $7. P(touch \| win) is about 0.05. | **BEAR** (verified) | **2026-10-22 close $7.01**, falling to $5.74 on 10/23 (yfinance daily history). 10-Q Q3-26: 81,291,520 cover shares, 3,859,000 pre-funded warrants, term loan $175.0M, RIF $387.5M, cash $184.6M. That gives **EV $974.8M = 2.00x FY27 consensus of $488.0M** (yfinance `revenue_estimate`, today; range $435-543M). The 5x line needs EV ≥ $2.71B = **5.55x** FY27 consensus, or 5.8x once option dilution at that price is counted. The all-time post-launch peak was the **2026-01-07 close of $18.08**, an EV of about $1.79B: 74.03M shares, plus FY25 XBRL debt face value $200M, RIF $377.4M and cash $130.0M. That was **5.37x** the then-current FY26 guidance midpoint of $332.5M (that guidance range is from both dossiers; I did not re-fetch the Q2 press release), and the stock then had about 6.3 years of exclusivity left versus about 4.4 by end-2027. A strategic buyer looking at my win-case cash flows (about $580M of pre-financing FCF over 2028-31, plus a residual worth about $0.2B before May 2032) cannot justify a takeout at $2.8B or more. **My ruling: P(touch \| win) is about 6%.** |
| 2 | **Probability that the exclusivity is lost** (BDR/Saba v. FDA, FDA docket FDA-2026-N-13038) | 0.45 | 0.50. FDA reopened its own decision and asked about carving out the H. pylori indication. Both suits are stayed pending an FDA update in Feb/Mar-2027. Loper Bright removes court deference to FDA. | **UNRESOLVED**. I use **0.45**. | Verified from primary sources: the 8-K of 2026-10-23 (BDR suit in D.D.C. against FDA's June-6-2025 grant of Phathom's citizen petition); the 8-K of 2026-10-26 (FDA opened a docket "to solicit comment on legal and regulatory questions" raised by BDR, comments due 11/23, and Saba seeks to consolidate); and the 10-Q Item 1A ("there can be no assurance that the FDA will maintain its determination or that a court will uphold it"). **Not verifiable from primary sources:** the carve-out question (RAPS 2026-12-04, secondary) and the stay plus Feb/Mar-2027 FDA update (Investing.com summary of the Evercore conference, secondary; my search did not confirm it). Market-implied check: a win worth about $7-8 and a loss worth about $1.5-2.5 imply a 30-50% chance of loss at $5.23. The bear's extra 5 points rests on secondary evidence, so I keep 0.45. **The P5 result is insensitive to this split:** both sides put P(5x \| loss) at about 0, so moving from 0.45 to 0.50 changes P5_touch by only about 0.3 points. |
| 3 | **Dilution rate** | 3%/yr (base), 2.5%/yr (bull) | 4-5%/yr, the 2026 run-rate. SBC at the current price works out to about 5.4%/yr, and the 401(k) match is paid in stock. | **BEAR** (verified). I adopt **4%/yr**. | 10-Q Q3-26 balance sheet: shares went from **71,419,025 (12/31/25) to 81,222,933 (9/30/26)**, +9,803,908. The offering accounts for 6,875,000, leaving **2,928,908 non-offering shares in 9M-26** (statement of stockholders' deficit): option exercises 1,039,599; RSU/PSU vests net of tax 1,133,280; 401(k) match 397,944 ($4.96M); ESPP 358,085. Annualized that is 3.9M shares, **4.6% of 85.1M** (basic plus pre-funded warrants). TTM SBC is $23.8M (XBRL), which at $5.23 is 4.5M shares/yr if it is replaced with full-value awards. Option exercises should slow because the WAEP of $8.58 is above P0, which partly offsets the higher share count per dollar at lower prices. The bull's own Section 1 shows 4.8% annualized but its model uses 3%, which is internally inconsistent. Effect: moving from 3% to 4% lowers Y5 per-share value by about 5%. |
| 4 | **Gross margin: one-off or structural?** | "One-time manufacturing charges" (from a finviz call summary). Bull models 79%. | Structural: non-royalty COGS was 10.4-11.6% of revenue in every 2026 quarter, against 2.4-3.6% in 2025. Bear models 78.5%. | **BEAR** (verified). The value impact is small. | 10-Q Note 3: Takeda royalty **$8.5M in Q3-26 and $21.7M in 9M-26**; $5.0M in Q3-25 and $11.8M in 9M-25. COGS was $18.367M in Q3-26 and $45.458M in 9M-26 (XBRL/10-Q). So non-royalty COGS was **11.6% in Q3-26 and 10.9% in 9M-26**, against 2.4% in Q3-25 and 2.7% in 9M-25. In both the 3-month and 9-month comparisons, the MD&A attributes the increase to Takeda royalties "as well as increased fulfillment costs". It does not call them one-time. 9M-26 gross margin was 79.1% against the FY26 guide of "~80%" (Q3 Ex-99.1). I use 78.5%. Against the bull's 79% that is only about $3.7M of EBITDA in FY31. |
| 5 | **Q3 revenue quality (gross-to-net, GTN)** | Q3 revenue was $84.7M, +71% YoY, "breakeven" | Q3 implied GTN of 54.2% was "below management's own guided range" of 55-59%. At Q2's GTN, Q3 revenue would have been about $81.2M and the operating loss about −$3.6M. | **SPLIT** (verified). The bear's arithmetic is right; its framing is overstated. | Q2-26 10-Q Note 8: H1-26 allowance accruals $166.666M. Q3-26 10-Q Note 8: 9M-26 accruals **$267.092M**. So Q3 accruals were $100.426M, and **Q3 GTN = 100.426 / (84.722 + 100.426) = 54.2%**, which confirms the bear's figure. H1 GTN was 55.7%; **9M-26 GTN was 55.1%**. However, the Q3 Ex-99.1 labels the 55-59% range "**FY 2026 Guidance**", and the year-to-date figure is inside it. The reserve also does not look starved: accrued revenue allowances were $98.151M against $65.462M at 12/31/25 (+50%), versus revenue +47% from Q4-25 to Q3-26. My response is to put FY27 revenue below consensus ($470M vs $488M). |
| 6 | **Valuation method and revenue path (Y3/Y5)** | Base case: Y3 at 4.5x EBITDA = $9.13 (1.74x); Y5 $7.41 (1.41x). Revenue $470/575/660/715/770M; opex rising to about $300M; RIF royalty 8.0%. | DCF of the remaining flows: Y3 $3.96 (0.76x), Y5 $5.22 (1.01x). Revenue $460/560/635/685/730M; opex rising to $315M; RIF royalty 8.5%; $50M of Takeda milestones. | **BEAR on method, SPLIT on revenue** | With only about 2.3 years to LOE at Y3, a peer EV/EBITDA multiple treats a dated cliff as if it were a durable franchise. My DCF of the remaining flows gives a Y3 of **0.89x**, against **1.46x** from 4.5x EBITDA applied to the same flows. Verified inputs: FY27 consensus $488.0M (yfinance); realized RIF rate **8.4% in FY25** ($14.719M / $175.110M) and **8.75% in 9M-26** ($19.016M / $217.297M), both from 10-Q Note 6 and XBRL. Note that the RIF royalty rate mostly changes *timing* of payments, because the $550M total is owed by 2037 either way. Up to $250M of Takeda sales milestones is confirmed (10-Q Note 3), but the tiers are undisclosed, so I model $50M as an assumption. The 2027 opex of "just under $260M" comes only from a secondary transcript (UNVERIFIED); I use $258M. Run on the bull's own inputs, my model gives Y5 = 1.54x, so the bull's 1.41x was not arithmetically inflated. The gap comes from the inputs ruled on in rows 3-5 and from revenue. |
| 7 | **RIF cash trap and the 2028-29 debt wall** | Survivable. Cash bottoms at about $121M at end-2028 after a ~$146M RIF true-up (a top-up to the $275M minimum) and $52.5M of term-loan amortization. Management says no new financing is needed. | Cash is $114M at end-2028 and $103M at end-2029. There is no room for business development (BD) before 2030, and refinancing or dilution is likely if revenue falls short. | **SPLIT** (verified). Both sides state the terms correctly; the bear is right on BD capacity. | 10-Q Note 6 terms: $275M invested; 10% royalty with step-downs; total payments capped at 200%. **Minimum Amounts: 100% of the investment by 12/31/2028 and 200% by 12/31/2037.** $36.4M paid to date. On default, Phathom owes 1.65x the investment (to 4/1/2028) or 2.0x (after), less amounts paid. **Minimum cash covenant** is 50%, then 75%, then 100% of (investment − royalties received), stepping up on 10/1/2026, 10/1/2027 and 10/1/2028; "**$119.3M**" as of 10/1/2026. Carrying value $387.5M at a 10.17% effective rate. Term loan $175M (XBRL DebtInstrumentCarryingAmount). In my resolved win-case, cash is **$141M at end-2028 and at end-2029**, so no raise is needed, but free cash above the covenant today is only about $65M ($184.6M − $119.3M). Clarification: because the covenant base is investment minus payments, it falls to about zero once the 12/31/2028 true-up is paid. The covenant and the true-up are the **same dollars**, not additive claims. If the exclusivity case is lost, the wall forces new financing, as both sides assume. |

**Notes on the rulings**
- **Issue 1 decides P5.** Bull and bear both accept that a loss leaves the equity a stub, so every 5x path runs through a win. The verified pre-lawsuit price shows what a win is worth to the market: about 2.0x forward EV/sales for an unchallenged asset, about $7. To get from there to $26 the market would have to pay more than its own January-2026 peak multiple for a shorter remaining runway.
- **Issue 2 is legitimately unresolved.** FDA's own docket is a real negative signal. Against it, FDA granted the citizen petition in June 2025 after a full process, and the market prices roughly a 30-50% chance of loss. I keep the bull's 0.45.
- **Issues 3-5 are small individually, but they all point the same way.** The 2026 "inflection" looks less clean than the headline numbers suggest.

---

## Errors found

1. **Bull: dilution inconsistency.** Section 1 computes 4.8% annualized non-offering issuance, which I verified (2,928,908 shares in 9M-26). The model then uses 3%/yr (base) and 2.5%/yr (bull). That overstates Y5 per-share value by about 5%.
2. **Bull: margin mislabelled.** It calls the gross-margin hit "one-time manufacturing charges", a secondary finviz summary. The 10-Q MD&A says "increased fulfillment costs" for both the 3-month and 9-month periods, and non-royalty COGS was 11.6% in Q3-26 and 10.9% in 9M-26, against 2.4-2.7% in 2025.
3. **Bull: Y3 exit multiple.** It applies 4.5x EBITDA to an asset about 2.3 years from a dated LOE. On identical flows, a DCF of the remaining cash flows gives 0.89x P0, against 1.46x from the multiple. That overstates Y3 by about $3/share, consistent with the bear's estimate.
4. **Bear: GTN framing.** It describes the Q3 GTN of 54.2% as below "management's own guided range". The 55-59% range is FY2026 guidance (Q3 Ex-99.1, "FY 2026 Guidance"), and 9M-26 GTN is 55.1%, inside it. The quarterly arithmetic is correct.
5. **Bear: January-2026 peak EV.** It gives about $1.83B and 5.5x. My recomputation at the 2026-01-07 close of $18.08 (yfinance), using 74.03M shares and the 12/31/25 cash of $130.0M, debt of $200M and RIF of $377.4M (XBRL/10-Q), gives **$1.79B and 5.37x**. At the $18.31 intraday high it is $1.80B and 5.42x. The overstatement is about 2% and does not change any conclusion.
6. **Both: 5x line ignores option dilution at that price.** Both compute the 5x/10x equity using TSM option dilution at P0 (about 0.8M shares). At $26.15, the 7,178,108 options (WAEP $8.58, 10-Q Note 7) add about 4.0M more TSM shares. The 5x line therefore needs about $2.44B of equity, or about $2.82B of EV (≈5.8x FY27 consensus), rather than $2.33B. That makes 5x slightly harder than either side stated.
7. **Stage-1 pack: mis-tagged deferred revenue.** The `defrev` value of $40.52M ("ContractWithCustomerLiabilityCurrent") equals the current portion of the RIF liability in 10-Q Note 6, which I confirmed. Stage-1 EV also omitted the $387.5M RIF. Both dossiers flagged this correctly.
8. **Bull vs bear P0.** The bull's $5.25 (18:22 UTC) and the bear's $5.18 (19:27 UTC) are different intraday prints, not errors. I use $5.23 (20:59:54 UTC).

Arithmetic I spot-checked and found correct:
- **Bull:** EV of $846M; fully diluted shares of 89.16M; net revenue per prescription of $223 and $229; DSO of 116.8 days; 3-year share CAGR of 14.3%; martingale touch probability of 13.4% at 78.9% vol (I reproduce 12.8% at today's 75.7% IV); scenario-tree P5_touch of 6.05%.
- **Bear:** realized volatility of 76% (1-year) and 92% (3-month); EV of $974.8M on 10/22; 5x EV of $2.69B (5.5x); AR +93%; 9M-26 OCF of −$15.7M; free cash above the covenant of about $65M; default acceleration of $417M; P5 chain of 2.5%; probability-weighted Y5 of 0.60x.

---

## Resolved base case

The resolved base case assumes the exclusivity is **upheld** (the case both sides call "base"). All figures are $M; the model is `/tmp/claude-0/s/834364320345/scratchpad/PHAT/judge/judge_model.py`.

**Inputs:**
- Revenue: FY27 $470M (between the bear's $460M and the $488M consensus), then $565M, $640M, $690M and $735M.
- Gross margin 78.5%, with the Takeda royalty inside COGS.
- Opex excluding SBC: $258M, $275M, $290M, $300M and $310M.
- Takeda milestones of $25M in each of 2029 and 2030 (UNVERIFIED tiers).
- RIF royalty 8.5%, with the 12/31/2028 true-up to $275M.
- Term loan: 9.85% interest, $52.5M amortization in 2028 and a $126M balloon on 2/1/2029.
- Cash tax 5% (NOL-shielded); interest income 3.5%; ΔNWC equal to 5% of Δrevenue.
- Starting cash about $185M at end-2026; shares grow from 89.2M at 4%/yr.

| Line | Y3 (FY2029; priced end-2029) | **Y5 (FY2031; priced 2031-12-09)** |
|---|---|---|
| Revenue | 640 | **735** |
| EBITDA ex-SBC (margin) | 187 (29.3%) | **267 (36.3%)** |
| FCF to equity after RIF royalty, tax and debt service | −1 (the $126M balloon is paid this year; before debt service, 125) | **201** (27% of revenue) |
| Diluted shares (M) | 100.3 | **108.5** |
| Valuation of the operating asset | DCF of the 2030-32 flows less the remaining RIF, discounted at 12%: about $324M | **Residual brand value of 0.8x FY31 EBITDA = $214M**. LOE is May-2032, or Nov-2032 with pediatric exclusivity, so only about 5-11 months of protected sales remain. |
| Net cash, less the remaining RIF minimum ($550M − $450.5M paid = $99.5M, due by 2037) | 141 | **493 − 99.5 = 393** |
| Equity value | 465 | **607** |
| Price per share | $4.63 | **$5.59** |
| **Multiple of P0 ($5.23)** | **0.89x** | **1.07x** |

**Sensitivities, as Y5 multiple of P0:**
- 25% of accumulated cash spent on business development that earns nothing back: **0.85x**.
- FY27 at consensus ($488M → $750M in FY31): 1.22x.
- The bull's original inputs: 1.54x.
- Win plus bull scenario (PRN NERD label, revenue about $1.0B in FY31, 3.5% dilution, 1.2x residual): **2.28x**.
- Loss scenario (GAIN exclusivity removed, generics in 2028-2030): about 0.04-0.2x. Both sides model this; I accept it without re-modelling.

**Probability-weighted Y5 ≈ 0.45 × 0.1 + 0.473 × 1.07 + 0.077 × 2.28 ≈ 0.73x.** No modelled scenario reaches 5x at Y3 or Y5.

---

## Final probabilities and chain

**Outside-view anchor** (`05_calibration/base_rates.json`; survivor-biased upward):
- $150M-$5B starting cap: touch-5x within 60 months 2.8-7.9% (typical about 6%); touch-10x 0.48-2.37% (median 1.03%); terminal-5x 0.93-5.85% (median 2.6%).
- The $150M-1B bucket, which fits PHAT's $425M cap, is higher for touch-5x: 3.7-11.3%, median 9.3%.
- I take the 6% typical figure as the anchor and treat the small-cap uplift as offset by survivorship bias.

**Scenario weights:**
- Loss 0.45.
- Win-base 0.473, which is 0.86 of the win branch.
- Win-bull 0.077, which is 0.14 of the win branch. Getting to about $1B of revenue needs roughly double the FY27 consensus trajectory, after the 2026 guidance cut, decelerating quarter-on-quarter growth and a tegoprazan NDA with a decision expected around January 2027 (Sebela, per press coverage; not FDA-confirmed).

**P5_touch = 0.033**
- 6.0% (anchor)
- → ×1.3 = **7.8%** for verified high dispersion and a near-term binary. IBKR implied vol is 75.7%; yfinance realized vol is 76% over 1 year and 92% over 3 months. A driftless lognormal at 75.7% gives a 12.8% touch probability. That is an upper bound, because the volatility is event-driven and value decays toward a dated LOE.
- → ×0.55 = **4.3%** because every 5x path requires the GAIN exclusivity to be upheld (P(win) = 0.55; row 2). Verified from the 8-Ks of 10/23 and 10/26 and the 10-Q Item 1A.
- → ×0.78 = **3.3%** because even after a win, the verified 10/22/2026 valuation of 2.0x FY27 EV/sales for an unchallenged asset means 5x needs about 5.8x. That is above the verified 5.37x all-time peak, which came with about 2 more years of runway. A takeout at $2.8B or more is 2-3x what the protected cash flows support, and there are $692M of hard claims (row 1).
- **Cross-check by scenario tree:** 0.077 × 0.30 + 0.473 × 0.02 + 0.45 × 0.002 = 2.31% + 0.95% + 0.09% = **3.35%**. The 0.30 for the bull case reflects the need for a 30% or larger overshoot above the bull dossier's own bull-case Y3 value of $20.21 (lower after my corrections) at some point in 2027-29. **P5_touch = 0.033.**

**P5_terminal = 0.006**
- 2.6% (terminal-5x median anchor)
- → ×0.55 = 1.4% (a win is required)
- → ×0.45 = **0.64%** because on 2031-12-09 VOQUEZNA is at most 5-11 months from LOE. Terminal value is then cash plus whatever business development has built: the resolved base is 1.07x and the resolved bull is 2.28x, so reaching $26.15 needs about $2B of value from assets not yet identified.
- **Tree:** 0.077 × 0.06 + 0.473 × 0.004 = 0.46% + 0.19% = **0.65%**. This is ≤ P(bull) of 0.077 and ≤ P5_touch. **P5_terminal = 0.006.**

**P10_touch = 0.002**
- 1.03% (anchor)
- → ×1.3 = 1.34% (volatility)
- → ×0.55 = 0.74% (win required)
- → ×0.3 = **0.22%** because $52.30 needs an EV of at least about $5.0B: 10.3x FY27 consensus sales ($5.3B and 10.9x once in-the-money options are counted), and 2.8x the all-time peak EV. No modelled path gets there.
- **Tree:** 0.077 × 0.03 + 0.473 × 0.0005 = **0.25%**. **P10_touch = 0.002.**

**Consistency checks:**
- P10_touch (0.2%) ≤ P5_terminal (0.6%) ≤ P5_touch (3.3%).
- P5_terminal ≤ P(bull) (7.7%).
- Comparison with the two dossiers:

| | Bull | Bear | **Resolved** |
|---|---|---|---|
| P5_touch | 6% | 2.5% | **3.3%** |
| P5_terminal | 1% | 0.5% | **0.6%** |
| P10_touch | 0.5% | 0.2% | **0.2%** |

---

## Verdict

**KILL.**
- **The bar is missed by about 15x.** P5_touch is 3.3% against a CIO bar of >50%. Even the bull dossier's own 6% fails.
- **A legal win does not create a 5x path.** On the evidence, it restores a stock the market valued at $7.01 (2.0x forward sales) with exclusivity intact.
- **Even with a win, value is capped.** The resolved win-case base is 1.07x at Y5 and 0.89x at Y3, and the honest bull case is about 2.3x.
- **The capital structure locks things up until 2029.** The verified RIF minimum ($275M by 12/31/2028), the cash covenant ($119.3M today) and the term-loan amortization and balloon ($178.5M through Feb-2029) leave about $65M of free cash today. Business development, which would be the only route past the 2032 cliff, has to wait or be funded with dilution.
- **This is not "Watchlist Only".** No KPI that is observable in the next 2-4 quarters can lift P5_touch from about 3% to above 50%. A favourable FDA update in early 2027 would be a trading event, roughly back toward $7-8, not a 5-10x thesis.

---

## Sources

**Market data**
- **IBKR** `get_price_snapshot`, conid 389073036 (SMART, REALTIME): last $5.23, ts 2026-12-09 20:59:54 UTC; bid/ask $5.16/$5.27; prior close $5.10; misc_statistics (52-week high $18.31, low $4.585); implied_vol_underlying 0.757.
- **yfinance** (fetched 2026-12-09):
  - PHAT daily history 2025-05-28 → 2026-12-09. Closes: 2025-06-05 $4.69; 2025-06-06 $8.92; 2026-01-07 $18.08 (maximum close); 2026-07-30 $9.03; 2026-10-22 $7.01; 2026-10-23 $5.74. Realized vol 76.0% (1-year) and 92.0% (3-month).
  - `revenue_estimate`: FY26 $315.0M; FY27 $488.0M (range $435.0-543.3M); Q4-26 $97.8M.
  - `analyst_price_targets` (mean $19.65, median $21.50).
  - `info`: sharesOutstanding 81,291,520; totalDebt $555.4M; short interest 9.69M (12.5% of float).

**SEC filings**
- **10-Q Q3-2026**, accn 0001193125-26-436961, filed 2026-10-29: https://www.sec.gov/Archives/edgar/data/1783183/000119312526436961/phat-20260930.htm . Used: balance sheet and share counts (71,419,025 → 81,222,933); statement of stockholders' deficit (all 2026 issuance lines); Note 2 (accrued revenue allowances $98,151K); Note 3 (Takeda royalty $8.5M / $21.7M; up to $250M sales milestones); Note 6 (all RIF terms, the $119.3M minimum cash, the $387.5M carrying value, royalties paid of $19,016K in 9M-26 and $14,719K in FY25); Note 7 (ATM $150M unused; reserve table); Note 8 (9M-26 accruals $267,092K); MD&A ("increased fulfillment costs"); Part II Item 1 and Item 1A (BDR, Saba, FDA docket).
- **10-Q Q2-2026**, accn 0001193125-26-324867: https://www.sec.gov/Archives/edgar/data/1783183/000119312526324867/phat-20260630.htm . Used Note 8: H1-26 accruals $166,666K; H1 net revenue $132.6M.
- **8-K Ex-99.1, Q3-2026 results**, accn 0001193125-26-436959 (2026-10-29): https://www.sec.gov/Archives/edgar/data/1783183/000119312526436959/d180192dex991.htm . Used: "FY 2026 Guidance": net revenue $310-325M, GTN 55-59%, gross margin ~80%, non-GAAP opex $235-245M; Q3 non-GAAP opex $60.5M; BlinkRx $0 copay; the "sufficient ... without requiring additional debt or equity financing" statement.
- **8-K, BDR lawsuit**, accn 0001193125-26-430621 (2026-10-23): https://www.sec.gov/Archives/edgar/data/1783183/000119312526430621/d437998d8k.htm
- **8-K, FDA public docket FDA-2026-N-13038**, accn 0001193125-26-430977 (2026-10-26): https://www.sec.gov/Archives/edgar/data/1783183/000119312526430977/d171570d8k.htm
- **SEC XBRL companyfacts, CIK 1783183** (fetched 2026-12-09): CashAndCashEquivalentsAtCarryingValue ($129.972M at 12/31/25; $184.558M at 9/30/26); DebtInstrumentCarryingAmount ($200M at 12/31/25; $175M at 9/30/26); Revenues and CostOfRevenue (quarterly and FY25).
- **Stage-1 pack** `01_screen/data/shortlist_enriched/PHAT.json`: quarterly series for revenue, COGS, OCF and SBC.

**Secondary sources (web search 2026-12-09; not used as verified figures)**
- RAPS (2026-12-04), carve-out question: https://www.raps.org/resource/brand-name-drugmakers-generic-drugmakers-at-odds-over-voquenza-exclusivity.html
- RTTNews: https://www.rttnews.com/3702802/phathom-defends-voquezna-exclusivity-as-fda-seeks-comments-on-generic-drug-dispute-stock-down.aspx
- Stocktwits, Cantor view: https://stocktwits.com/news-articles/markets/equity/phat-stock-eyes-worst-day-in-nearly-two-years-after-generic-drug-maker-challenges-key-drug-s-exclusivity/cZxynnzRBx6
- Tegoprazan NDA and expected January-2027 decision, not FDA-confirmed: https://www.hcplive.com/view/tegoprazan-nda-seeks-fda-approval-for-3-gerd-indications ; https://www.prnewswire.com/news-releases/sebela-pharmaceuticals-announces-submission-of-new-drug-application-to-fda-for-tegoprazan-for-the-treatment-of-gastroesophageal-reflux-disease-302657918.html
- The Evercore-conference claims (cases stayed, FDA update in Feb/Mar-2027, 2027 opex just under $260M) could not be confirmed: https://quartr.com/events/phathom-pharmaceuticals-inc-phat-9th-annual-evercore-isi-healthconx-conference_oCx3LjuG

**Calibration and models**
- Calibration: `05_calibration/base_rates.json` (computed 2026-12-09).
- Judge model: `/tmp/claude-0/s/834364320345/scratchpad/PHAT/judge/judge_model.py`, with output in `judge_model_out.json` in the same folder.
