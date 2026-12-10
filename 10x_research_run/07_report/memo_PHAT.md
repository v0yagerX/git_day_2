### 4. PHAT - Phathom Pharmaceuticals, Inc. (research memo: Kill, not on the watchlist; does not meet the >50% bar)

**Research memo only (Kill; not on the watchlist), NOT a buy recommendation.** The reconciliation states this is not "Watchlist Only" (`resolve_PHAT.md`). Verdict for the 5-10x mandate: **KILL**. Reconciled P5_touch is **3.3%**, about 15x below the >50% CIO bar. The resolved win-case base is **1.07x P0 at Year 5** (0.89x at Year 3), and the probability-weighted Year 5 is **~0.73x** (`07_report/resolve_PHAT.md`).

**P0 = $5.23:** IBKR `get_price_snapshot`, conid 389073036, SMART, REALTIME; last-trade ts 1796849994 = 2026-12-09 20:59:54 UTC; bid/ask $5.16/$5.27; prior close $5.10. I re-fetched it in this task (2026-12-10 ~00:25 UTC) and got the same print, so it matches resolve_PHAT.md. 5x = **$26.15**; 10x = **$52.30**. EV at P0 is ~$844M: fully diluted market cap $466.5M (89.2M shares, treasury-stock method) + term loan $175.0M + revenue-interest financing (RIF) $387.5M − cash $184.6M (10-Q Q3-26, via the resolve_PHAT.md header).

#### Core variant perception
**What the market may be underestimating.** VOQUEZNA is the only FDA-approved potassium-competitive acid blocker in the US, and the launch has inflected. Q3-26 net revenue was $84.7M (+71% YoY), the Q3 GAAP operating loss was only $0.085M, and FY27 consensus revenue is $488.0M (range $435-543M). At ~1.7x FY27 consensus EV/sales, the price embeds a high probability that the BDR/Saba challenge strips the NCE*GAIN exclusivity (Orange Book: 05/03/2032). Yet even a loss is not a 2027 cliff, because the Orange Book drug-substance and drug-product patents run to 04/10/2030 and 08/11/2030. The positive EoE Phase 2 (8-K 2026-11-30) also opens a route to +6 months of pediatric exclusivity. The stock is −71% from its $18.31 52-week high and back near the $4.69 close on the day before FDA's June-2025 GAIN grant (PHAT_bull.md §1-3, §7; PHAT_bear.md §3).

**Reconciled view: the variant holds only as a trading view on the lawsuit, not as a 5-10x thesis.** The de-rating came *before* the lawsuit. On 2026-10-22, with exclusivity unchallenged, PHAT closed at $7.01: an EV of $974.8M, or **2.0x FY27 consensus sales**. A win therefore restores roughly $7-8 (~1.3-1.5x P0), not $26.15. The 5x line needs ~$2.82B of EV, ~5.8x FY27 consensus once options in the money at that price are counted. That is above the **5.37x** all-time post-launch peak (2026-01-07 close $18.08), which came with ~2 more years of exclusivity runway. Even a win buys only a dated loss of exclusivity (LOE) in May-2032, or Nov-2032 with pediatric exclusivity, so intrinsic value is capped at 0.89x (Y3), 1.07x (Y5) and ~2.3x in the honest bull. The 2026 "inflection" is also less clean than reported. Non-royalty COGS was 11.6% of revenue in Q3-26 vs 2.4% in Q3-25; the 10-Q attributes it to "increased fulfillment costs", which is structural. Q3's gross-to-net (GTN) discount was 54.2% vs 55.7% in H1, and non-offering dilution runs at 4.6%/yr (resolve_PHAT.md rows 1, 3-6).

#### Verified 5x/10x math bridge
Scenarios follow the exclusivity outcome: **Bear** = GAIN lost (P 0.45); **Base** = GAIN upheld, resolved inputs (P 0.473); **Bull** = upheld plus a PRN NERD label, ~$1B FY31 revenue (P 0.077). Y3 = FY2029 (priced end-2029); Y5 = FY2031 (priced 2031-12-09). Figures are $M except per share. Multiples are on P0 $5.23, with file prices restated to P0 in this task. The term loan is repaid by Feb-2029, so net cash means cash less the RIF still owed, deducted either explicitly or inside the DCF.

| Case | Revenue | Op. / EBITDA margin | FCF to equity | Diluted shares (dilution) | Exit multiple / method | Net cash (debt) | Implied price | x P0 | Source |
|---|---|---|---|---|---|---|---|---|---|
| Bear Y3 | 505 | op. 24.5% (EBITDA 125) | 91 | 132.8M (4%/yr + 30M-share raise at $2.50 in 2028) | 1.2x EBITDA (generics ~6 months out) | 0 (cash 109 − PV of RIF 109) | $1.12 | 0.21x | PHAT_bull.md §5b bear |
| Bear Y5 | 110 | op. −56% (EBITDA −61) | −46 | 143.6M | 0.5x revenue (post-LOE tail) | (27) (cash 87 − PV of RIF 113) | $0.20 | 0.04x | PHAT_bull.md §5b; accepted by PHAT_bear.md §5 #14 and resolve_PHAT.md (loss ≈ 0.04-0.2x) |
| **Base Y3 (reconciled)** | **640** | **EBITDA ex-SBC 29.3% (187)** | **−1** (125 before the $126M balloon) | **100.3M (4%/yr from 89.2M)** | **DCF of 2030-32 flows less remaining RIF, at 12% ≈ 324** | **+141** | **$4.63** | **0.89x** | resolve_PHAT.md resolved base case |
| **Base Y5 (reconciled)** | **735** | **36.3% (267)** | **201** | **108.5M (4%/yr)** | **0.8x FY31 EBITDA residual = 214 (5-11 months to LOE)** | **+393 (cash 493 − RIF 99.5)** | **$5.59** | **1.07x** | resolve_PHAT.md resolved base case |
| Bull Y3 | 800 | 36.0% (288) | 80 (206 before the balloon) | 98.9M (3.5%/yr) | Same DCF method ≈ 593 | +275 | $8.78 | 1.68x | judge_model_out.json win-bull; Y3 DCF derived in this task |
| Bull Y5 | 1,000 | 38.5% (385) | 298 | 105.9M (3.5%/yr) | 1.2x FY31 EBITDA residual = 462 | +802 (cash 846 − RIF 44) | $11.93 | 2.28x | resolve_PHAT.md sensitivities; line items from judge_model_out.json |

**Cross-checks at P0 $5.23.** The other two files' base cases bracket the reconciled 1.07x: the bull dossier's is $7.41 (1.42x) and the red-team's is $5.22 (1.00x). The bull's own inputs, run through the resolved model, give 1.54x (resolve_PHAT.md row 6). The highest valuation in any file is the bull dossier's 7x-EBITDA bull Y3 of $20.21 (3.86x). Resolve rejects it because it puts a peer multiple on a drug ~2.3 years from a dated LOE, and it is still below 5x. My bull Y3 assumes a May-2032 LOE, so it slightly understates the Nov-2032 pediatric case; the red-team's bull Y3 was $8.26 (1.58x).

**What must be true for 5x** ($26.15, ~$2.44B of equity, ~$2.82B of EV ≈ 5.8x FY27 consensus): NCE*GAIN to 05/03/2032 must be upheld by FDA and the court, which every path requires. On top of that, one of two things: a re-rating above the 5.37x all-time-peak forward EV/sales, with ~2 fewer years of runway, on the bull revenue path (FY27 ≥ ~$520M, FY28 ≥ ~$690M); or a takeout at ≥$2.8B EV, against ~$580M of 2028-31 pre-financing FCF plus a ~$0.2B residual. There must also be no dilutive financing around the 12/31/2028 RIF true-up and the 2/1/2029 balloon. A Y5 *terminal* 5x would need ~$2B of value from assets not yet identified (resolve_PHAT.md row 1, Error #6, P5_terminal chain; PHAT_bull.md §5d).

**What must be true for 10x** ($52.30): an EV of at least ~$5.0B, i.e. 10.3x FY27 consensus ($5.3B and 10.9x counting in-the-money options) and 2.8x the all-time peak EV. That needs either ~$1.7B of 2029 revenue at a ~42% operating margin valued at ~7x EBITDA with ≤2.9 years of exclusivity left, or ≥~$700M of durable post-2032 EBITDA from other assets, i.e. a different company (resolve_PHAT.md P10 chain; PHAT_bull.md §5c).

#### Key bear counterarguments
1. **A legal win does not create a 5x path.** The verified pre-lawsuit price ($7.01, 2.0x FY27 EV/sales) is what a win is worth to the market. 5x needs ~5.8x (resolve_PHAT.md row 1).
2. **The exclusivity itself is at real risk.** FDA opened a public docket on its own 2025 decision (FDA-2026-N-13038; 8-K 2026-10-26). Phathom's own 10-K says FDA treats QIDP designation as covering "a specific dosage form", and the tablets are not the QIDP product. Resolved P(loss) is 0.45 (red-team 0.50). A loss leaves the equity at ~0.04-0.2x under $692M of hard claims (resolve_PHAT.md row 2; PHAT_bear.md §3).
3. **The capital structure traps cash until 2029.** The RIF requires $275M paid cumulatively by 12/31/2028 ($36.4M paid so far) and $550M by 2037. The term loan needs $52.5M in 2028 and $126M on 2/1/2029. Only ~$65M of cash sits above the $119.3M RIF minimum-cash covenant, and a breach accelerates ~$417M. Business development, the only route past the 2032 cliff, therefore needs new equity or debt (resolve_PHAT.md row 7; PHAT_bear.md §2c).
4. **The inflection is lower quality than the headlines.** Non-royalty COGS was ~10-12% of revenue in every 2026 quarter vs 2.4-3.6% in 2025. 9M-26 operating cash flow was −$15.7M even with a +$41.2M payables/accruals build. Non-GAAP net income excludes the contractual RIF accretion, and dilution runs at 4%/yr (resolve_PHAT.md rows 3-5; PHAT_bear.md §1).
5. **Competition is arriving.** Sebela filed the tegoprazan NDA on 2026-01-09 on Phase 3 superiority vs lansoprazole. Payer PPI step-edits already forced the July-2026 guidance cut ($320-345M → $310-325M), and ~35% of scripts are cash-pay (PHAT_bear.md §3).

**Where the red-team overstated** (resolve_PHAT.md Errors #4-5 and row 2): the 55-59% GTN range is *FY2026* guidance, and 9M-26 GTN (55.1%) is inside it. The Jan-2026 peak was 5.37x, not 5.5x. Its extra 5 points of loss probability rest on secondary sources.

**Does the upside justify the risk? Not at the CIO bar** (3.3% vs >50%). **At a 2x bar ($10.46), still no for a 5-year holding:**
- **Fundamentals:** only the win-bull branch (P 0.077) is above 2x at Y5 (2.28x). Win-base is 1.07x and the probability-weighted Y5 is ~0.73x, a negative expected value, so P(terminal ≥ 2x) is roughly ≤8%.
- **Touch:** $10.46 needs ~$1.32B of EV, ~2.7x FY27 consensus including in-the-money options (computed in this task). That compares with 2.0x before the lawsuit and 5.37x at the peak; the stock closed at $9.03 on 2026-07-30 with exclusivity unchallenged. A driftless lognormal at the 75.7% IV caps P(touch ≥ 2x in 5 years) at **43.9%** (computed in this task with the same formula behind resolve's 12.8% 5x bound). Requiring a win (0.55) and then a re-rating above pre-lawsuit levels (my judgement: 0.40-0.50 given a win) gives **~22-28%**.
- **Conclusion:** a 2x touch is plausible but well below even odds, and the 5-year expectation is below 1x. The only defensible exposure is a short-dated event trade on the FDA update to the courts, which is outside this mandate.

#### Three falsifiable kill criteria
Adopted from the red-team's K1-K3 (PHAT_bear.md §7), consistent with resolve_PHAT.md. Breaching any one ends even the residual "litigation-win re-rating" case.

| # | KPI (filing source) | Kill threshold | Window |
|---|---|---|---|
| K1 | Exclusivity of VOQUEZNA tablets, NDA 215151 (8-K, 10-Q Part II Item 1, FDA Orange Book) | Any one of: FDA tells the D.D.C. it will revise, rescind or narrow its 6/6/2025 citizen-petition decision; FDA adopts an H. pylori carve-out; the Orange Book NCE*GAIN 05/03/2032 entry is removed or shortened; or a court rules for BDR/Saba on the merits | Through 2027-06-30. FDA's update is expected Feb-Mar 2027 (UNVERIFIED, secondary source). |
| K2 | Net revenue (Ex-99.1, 10-Q) | FY27 revenue guidance midpoint **< $440M** (consensus $488M), OR Q1-27 net revenue **< $95M**, OR Q2-27 net revenue **< $108M** | Q4-26 release through the Q2-27 10-Q (~Aug-2027), 3 quarters |
| K3 | Unit economics (Ex-99.1 Rx counts; 10-Q Note 8 allowance roll-forward; income statement) | Net revenue per prescription **< $205** (Q3-26: $223), OR implied quarterly GTN **> 59%** (accruals ÷ (net revenue + accruals)), OR GAAP gross margin **< 77%** in two consecutive quarters | Q4-26 through Q2-27 reports, 3 quarters |

**Supplementary tripwire** (not one of the three): any equity issuance (ATM or underwritten), or quarter-end cash below $150M before 10/1/2027. Either would confirm the covenant and debt-wall trap (PHAT_bear.md §7).

#### Catalyst calendar
| Date | Event | KPI to watch |
|---|---|---|
| ~Jan-2027 (UNVERIFIED: Sebela "anticipates" it; a web search on 2026-12-10 found no FDA action) | Tegoprazan FDA decision (EE healing, EE maintenance, NERD) | Label claims vs PPIs; launch pricing; PHAT GTN and net revenue per prescription (K3) |
| Feb-Mar 2027 (UNVERIFIED: secondary Evercore summary) | FDA status update to the D.D.C. in BDR/Saba v. FDA; both cases reportedly stayed | K1. A favourable update is a trading event toward ~$7-8, not a 5x path. |
| 2027-02-25 (yfinance estimate, not company-confirmed: UNVERIFIED) | Q4/FY26 results, FY27 guidance, FY26 10-K | FY27 guidance midpoint vs the $440M kill line (K2); Q4 revenue vs $97.8M consensus; Q4 GTN; any Sec. 382 disclosure |
| 2027-05-03 | Original NCE exclusivity (without GAIN) expires (Orange Book) | Matters only if GAIN is lost: ANDA acceptance and Paragraph IV notices (8-K) |
| ~May-2027 and ~Aug-2027 (UNVERIFIED) | Q1-27 and Q2-27 10-Qs | Revenue ≥ $95M / ≥ $108M (K2); GTN ≤ 59% and gross margin ≥ 77% (K3) |
| 2027-10-01 | RIF minimum-cash covenant steps up from 50% to 75% of (investment − royalties paid); ~$150M per the red-team's estimate | Cash headroom; any ATM or equity use (tripwire) |
| Jan-2028 | Term-loan interest-only period ends; $52.5M amortizes during 2028 | Cash after amortization; refinancing terms |
| Q1-2028 | pHalcon-NERD-302 (as-needed dosing) topline (8-K 2026-09-29) | A PRN NERD label is the only identified driver of the win-bull (~$1B FY31) branch |
| Date UNVERIFIED | EoE: FDA discussions after the positive Phase 2; pediatric written request | Phase 3 design; +6 months of exclusivity (LOE Nov-2032) |
| 2028-12-31, then 2029-02-01 | RIF $275M cumulative-minimum true-up (~$142M in the resolved base), then the $126M term-loan balloon | End-2028 cash (~$141M in the resolved base); whether the balloon is extended, refinanced or met with dilution |

#### Probability
Bull **P5_touch 6% / P5_terminal 1% / P10_touch 0.5%** (PHAT_bull.md §6) | Red-team **2.5% / 0.5% / 0.2%** (PHAT_bear.md §8) | **Reconciled 3.3% / 0.6% / 0.2%** (resolve_PHAT.md, "Final probabilities and chain").

**Reconciled P5_touch chain:** anchor 6.0% (base_rates.json typical; survivors only, so biased up) → ×1.3 = 7.8% (dispersion and a near-term binary: IBKR IV 75.7%; realized vol 76% over 1 year, 92% over 3 months) → ×0.55 = 4.3% (every 5x path needs GAIN upheld) → ×0.78 = **3.3%** (valuation ceiling: 5x needs ~5.8x FY27 EV/sales vs 2.0x before the lawsuit and a 5.37x peak). Scenario-tree cross-check: 0.077 × 0.30 + 0.473 × 0.02 + 0.45 × 0.002 = 3.35%.

**Consistency checks:** P10_touch (0.2%) ≤ P5_terminal (0.6%) ≤ P5_touch (3.3%); P5_terminal ≤ P(win-bull) of 7.7%; no modelled scenario reaches 5x at Y3 or Y5; the CIO bar is missed by ~15x.
