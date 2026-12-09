# PHAT (Phathom Pharmaceuticals, Inc.): Stage-3 Short-Seller Red-Team

| Field | Value |
|---|---|
| Ticker / CIK | PHAT (Nasdaq), CIK 1783183, IBKR conid 389073036 |
| **P0 (red-team reference)** | **$5.18**: IBKR `get_price_snapshot` last, SMART, status REALTIME, ts 1796844473 = **2026-12-09 19:27:53 UTC**. Bid/ask $5.15/$5.18; prior close $5.10; 52-week range $4.585-$18.31; 52-week-ago open $15.03 (IBKR misc_statistics). Cross-check: yfinance currentPrice $5.19 (2026-12-09). The bull used $5.25 (18:22 UTC), so every bull multiple is ~1.4% too low against my P0. |
| 5x / 10x lines | **$25.90 / $51.80.** On ~89.2M fully diluted shares (Section 2) that is $2.31B / $4.62B of equity, or an EV of ~$2.69B / ~$5.0B once $175M term loan + $387.5M RIF carrying value − $184.6M cash are added. |
| Bull verdict being attacked | "NO" on the >50% bar, but with P5_touch 6%, P10_touch 0.5%, a base case Y5 of 1.41x and a probability-weighted Y5 of ~1.0x. |
| **Red-team verdict** | **KILL.** P5_touch **2.5%**, P5_terminal **0.5%**, P10_touch **0.2%**. Corrected base-case Y5 = **~1.0x P0**; probability-weighted Y5 ≈ **0.6x P0**. |

The bull dossier is already honest about the headline answer, so my job is to show that even its residual optimism is overstated. The six biggest problems I found from primary sources:

1. **Q3-26 revenue was flattered by gross-to-net.** Q3 revenue used an implied gross-to-net (GTN) discount of **54.2%**, below the company's own 55-59% guidance and down from 56.1% in Q2. At Q2's GTN rate, Q3 would have been a ~$3.6M operating loss, not "breakeven" (derived from the 10-Q allowance tables, Section 1).
2. **The gross-margin hit is structural, not one-off.** Non-royalty COGS rose to **10.4-11.6% of revenue in every 2026 quarter**, against 2.4-3.6% in every 2025 quarter. That is a lasting ~8-point gross-margin reset.
3. **The market had already de-rated PHAT before the lawsuit.** On 2026-10-22, the day before the lawsuit was disclosed, with exclusivity unchallenged, PHAT traded at an EV of ~$975M, **~2.0x FY27 consensus sales**. That was down from 5.5x forward sales at the Jan-2026 peak. A litigation "win" therefore restores ~$7, not $25.90.
4. **Cash is trapped and the 2028-29 debt wall consumes it.** The RIF minimum-cash covenant locks up $119.3M today and ~$150M from 10/1/2027. The 2028-29 wall needs ~$320-330M of cash in 14 months.
5. **Dilution runs at 4-5%/yr, not the bull's 3%.** Non-offering issuance ran at 4.8%/yr in 2026 while the stock averaged far above today's price.
6. **The legal risk is pricing in a near-term FDA decision.** FDA has reopened its own 2025 decision. Both generic-filer suits are stayed, and FDA said it will update the courts in **February or March 2027** (management at Evercore ISI, 2026-12-01, secondary transcript).

---

## 1. Accounting & quality of earnings

All figures are from SEC filings pulled in this task: the 10-Qs for Q1-26 (accn 0001193125-26-193946), Q2-26 (0001193125-26-324867), Q3-26 (0001193125-26-436961) and Q3-25 (0001193125-25-257390); the FY25 10-K (0001193125-26-073379); XBRL companyfacts (fetched 2026-12-09); and the Q2-26 and Q3-26 Ex-99.1 press releases (0001193125-26-324865, 0001193125-26-436959). "Derived" means computed by me from those figures.

### 1a. Quarterly forensic table ($M; derived from 10-Q/10-K/XBRL)

| Quarter | Net revenue | GM % | Takeda royalty (10-Q Note 3) | Non-royalty COGS % rev | DSO (AR ÷ rev × days) | Opex ex-SBC | Op margin GAAP | Op margin ex-SBC | Implied GTN % | Gross sales |
|---|---|---|---|---|---|---|---|---|---|---|
| Q1-25 | 28.5 | 86.9% | 2.9 | 2.9% | 115 | 98.1 | −276% | −257% | n/a | n/a |
| Q2-25 | 39.5 | 87.2% | 4.0 | 2.6% | 118 | 86.1 | −152% | −131% | n/a | n/a |
| Q3-25 | 49.5 | 87.5% | 5.0 | 2.4% | 104 | 49.3 | −30.8% | −12.1% | (9M-25: 55.8%) | n/a |
| Q4-25 | 57.6 | 86.7% | 5.6 | 3.6% | 125 | 50.3 | −10.3% | −0.6% | **61.4%** | 149.2 |
| Q1-26 | 58.3 | 79.4% | 5.8 | **10.6%** | 125 | 56.2 | −26.5% | −17.1% | 55.1% | 129.9 |
| Q2-26 | 74.3 | 79.7% | 7.4 | **10.4%** | 119 | 56.4 | −5.3% | +3.7% | 56.1% | 169.4 |
| Q3-26 | 84.7 | 78.3% | 8.5 | **11.6%** | 117 | 60.5 | −0.1% | +6.9% | **54.2%** | 185.1 |

How the table is built:
- **Implied GTN** = allowance accruals ÷ (net revenue + accruals). The accruals come from the revenue-allowance roll-forwards (Note 8):
  - 9M-25: $148.4M
  - FY25: $240.0M
  - Q1-26: $71.6M
  - H1-26: $166.7M
  - 9M-26: $267.1M

  Quarterly values are differences of these cumulative figures.
- **Q4-25 figures** are FY25 (10-K) minus 9M-25.
- **The Q4-25 royalty** is FY25 $17.5M minus 9M-25 (10-K/10-Q).

### 1b. Revenue recognition: the GTN estimate is the swing factor
- **Q3 used a GTN below management's own guided range.** Guidance is "Gross-to-net discount 55-59%" (Q3-26 Ex-99.1). My derived Q3 GTN is **54.2%** (Q2 56.1%, Q1 55.1%, Q4-25 61.4%). A 1-point GTN move is worth ~$1.85M of quarterly net revenue (on ~$185M gross), and it falls almost 100% to operating income.
  - At Q2's 56.1% GTN, Q3 revenue would have been **~$81.2M**, not $84.7M, and the operating loss would have been **~−$3.6M**, not −$0.085M.
  - At the 57% guidance midpoint, Q3 revenue would have been ~$79.6M.
  - The 10-Q does not disclose prior-period true-ups, so I cannot tell whether a reserve release helped Q3 (UNVERIFIED).
- **Mitigating fact:** the accrued revenue-allowance liability rose **+123% YoY**, from $44.1M at 9/30/25 to $98.2M at 9/30/26 (10-Q Note 2 and the Q3-25 10-Q), well ahead of revenue (+71%). The balance-sheet reserve itself does not look under-funded. My concern is the rate applied to the quarter's sales, not the size of the reserve.
- **Net revenue per prescription is falling, and is below management's own per-script math:**
  - Prescriptions: Q2 ~325k, of which ~209k covered (Q2 Ex-99.1); Q3 ~380k, of which ~248k covered and ~132k cash-pay (Q3 Ex-99.1).
  - Net revenue per Rx (derived): Q2 **$229**, Q3 **$223**. Gross sales per Rx fell from **$521 to $487** (−6.5% QoQ).
  - Management's math at Evercore (2026-12-01, Investing.com transcript summary, secondary) was "$700 WAC, … somewhere in the $250-$300 net range". Blended realized net per Rx is ~11-26% below that because ~35% of scripts are cash-pay.
  - The BlinkRx "$0 copay" offer for commercially insured patients started at the end of Q3 (Q3 Ex-99.1). It adds co-pay-assistance cost, which is a GTN line item, from Q4-26 onward.
- **Disclosure inconsistency (unresolved):**
  - Q3 Ex-99.1 says cash-pay scripts rose "approximately 6% sequentially".
  - But Q2 figures (~325k total − ~209k covered ≈ 116k) imply cash-pay of ~116k, so Q3's ~132k is **~+14%**.
  - Either Q2 "total" included another category, or the 6% is on a different basis. This is not material by itself, but it shows how hard the KPI set is to reconcile.

### 1c. Gross margin: the "one-time" charge is recurring
- The Takeda royalty runs at a steady **~10.0% of revenue** (Q1-Q3 2026: $5.8M / $7.4M / $8.5M; 10-Q Note 3).
- **Non-royalty COGS went from 2.4-3.6% of revenue in each 2025 quarter to 10.6%, 10.4% and 11.6% in Q1-Q3 2026.** The 10-Q attributes the rise to "increased fulfillment costs" in every quarter.
- The bull's "one-time manufacturing charges" (a finviz call summary) does not fit **three consecutive quarters** at that level.
- My inference, not stated by the company: the cost is tied to the pharmacy-partner and home-delivery channel the 10-K describes. That channel carries the cash-pay scripts, so it scales with volume.
- Q3 gross margin was 78.3% against "~80%" guidance.

### 1d. AR, inventory, cash conversion
- **Receivables are growing faster than revenue:**
  - AR was **+93% YoY** ($55.8M to $107.6M) vs revenue +71%.
  - DSO was 104 days in Q3-25 and **117** in Q3-26 (it was 125 at Q4-25/Q1-26).
  - Three wholesalers account for **80% of AR** (23-30% each) and **67%** of Q3 sales (10-Q Note 1).
  - AR is billed at WAC, while rebates sit in accrued liabilities, so DSO on net revenue is structurally inflated. The YoY rise is still a mild adverse signal.
- **Inventory** is **$35.0M** (vs $26.3M at Dec-25, +33%). $27.3M of it is "non-current" API, "expected to remain on-hand beyond one year" (10-Q Note 2). If generics arrive early (Section 3), this is write-down exposure; the 9M-26 inventory reserve charge was $0.9M.
- **Operating cash flow is accrual-assisted.** The "two quarters of positive operating cash flow" were **−$1.9M (Q2) and +$1.8M (Q3)**, derived from YTD cash-flow statements.
  - They included build-ups of payables and accrued expenses of **+$23.4M (Q2)** and **+$21.0M (Q3)**, mostly rebate accruals. AR consumed −$16.7M and −$10.2M.
  - 9M-26 operating cash flow was **−$15.7M**. Without the +$41.2M payables/accruals build it would have been ~−$57M.

### 1e. Adjusted vs GAAP
- **Q3-26:** the "non-GAAP adjusted net income" of **+$3.0M** compares with a **GAAP net loss of −$13.9M** (Q3 Ex-99.1). The adjustments exclude:
  - (i) SBC of $5.9M;
  - (ii) "interest expense related to … our revenue interest financing liability, which is in excess of the actual interest owed";
  - (iii) term-loan discount amortization.
- **Item (ii) is aggressive.** The RIF minimums ($275M cumulative by 12/31/2028 and $550M by 12/31/2037; 10-Q Note 6) are contractual, so the accretion is a real economic cost. In 9M-26, RIF interest expense was $29.1M against payments of $19.0M. The ~$10.1M gap is a claim the company will pay, not a non-cash curiosity.
- **SBC** was $23.8M TTM (8.6% of revenue; XBRL). On top of that, the **401(k) match is settled in stock**: $4.96M in 9M-26, or 397,944 shares (10-Q Note 7).

### 1f. Other items (clean or minor)
- **Capitalized costs:** nothing material. PP&E is $0.9M; other long-term assets are $3.6M; there are no contract assets or capitalized software. Debt issuance costs ($6.4M) and final fees sit in debt discount, which is normal.
- **One-offs:**
  - 2025 restructuring of $9.2M;
  - Q1-26 loss on debt extinguishment of $0.8M;
  - 2025 operating improvement driven by a **$56.4M cut in advertising** (9M SG&A, 10-Q MD&A). That cut is not repeatable, and advertising rose **+$3.6M YoY again in Q3-26**.
- **Related parties and structural conflicts:**
  - Frazier, whose partner Dr. Topper sits on the board, holds ~19% economic. It bought 3.86M pre-funded warrants, including 1.25M at $15.999 in Jan-2026 (10-Q Note 7).
  - **Hercules is both the senior secured term lender and one of the RIF investors** (10-Q Notes 5-6), so one counterparty sits on both claims in any distress.
  - Takeda, the licensor, takes a ~10% royalty plus up to **$250M of sales milestones**. The tiers are not disclosed and nothing is accrued (10-Q Note 3).
- **Auditor:** Ernst & Young (10-K Item 15). No 8-K Item 4.01 since 2025 (submissions feed).
- **Going concern and controls:** management asserts sufficient liquidity for 12 months, with no substantial-doubt language. Disclosure controls were concluded effective, and no material weakness is disclosed (10-Q Item 4).
- **Accounting-officer turnover:** the principal accounting officer resigned (8-K 2026-11-18, "not the result of any disagreement"), and the CFO took over the PAO role (8-K 2026-12-04). This is a modest control-concentration flag going into a 10-K with litigation disclosures.
- **Insiders:**
  - The last two Form 4s are tax-withholding dispositions (code F): CFO, 13,485 shares at $6.78 on 2026-10-06; PAO, 460 shares at $9.05 on 2026-09-03. **There were no open-market buys** after a −71% drawdown.
  - Invesco's 13G/A (2026-11-10) reports 30,562 shares (0.0%), i.e., an exit.
- **Taxes:** federal NOLs are ~$1.0B (10-K tax note). **No Sec. 382 study has been done**, and the Jan-2026 offering plus turnover in a 89%-institutional register (yfinance) make an ownership-change limit plausible (UNVERIFIED).

**Bottom line for Section 1:** there is no fraud signal. But the "breakeven + positive operating cash flow" narrative rests on three things: a GTN rate below guidance, an accrual build, and a non-GAAP measure that excludes a contractual liability. Underlying Q3 operating income ex-SBC was ~$5.8M (6.9% margin), or ~$2M at Q2's GTN.

---

## 2. Dilution & capital-structure traps

### 2a. Fully diluted share count (re-derived)

| Component | Shares | Source |
|---|---|---|
| Basic shares outstanding | 81,291,520 | 10-Q cover, as of 2026-10-27 |
| Pre-funded warrants ($0.001; none exercised) | 3,859,000 | 10-Q Note 7 |
| RSUs unvested | 2,819,774 | 10-Q Note 7 |
| PSUs unvested (counted 100%) | 393,636 | 10-Q Note 7 |
| Options 7,178,108 @ WAEP $8.58; intrinsic $8.158M at the 9/30/26 close of $7.30 (yfinance) | treasury-stock method at $5.18: **~0.8M** (bounds 0-1.55M; strike distribution UNVERIFIED) | 10-Q Note 7; derived |
| Hercules warrant 74,782 @ $33.43, expires 2028-09-17 | 0 (out of the money) | 10-Q Note 5 |
| Other warrants (16,446; terms UNVERIFIED) | 0 | 10-Q Note 7 reserve table |
| **Fully diluted (treasury-stock method)** | **~89.2M** (range 88.4-89.9M) | derived |

- **Market cap at P0:**
  - Basic: $421.1M.
  - Basic + pre-funded warrants: $441.1M.
  - Fully diluted: **$461.8M**.
- **EV:** $461.8M + term loan $175.0M + RIF carrying value $387.5M − cash $184.6M = **~$840M**. Stage-1's $415M EV omitted the RIF; yfinance shows total debt of $555.4M and EV of $785M.
- **Undiscounted hard claims:** term loan $178.5M (including the $3.5M final fee) + RIF remaining to cap $513.6M = **$692M**, against $184.6M of cash.

### 2b. Equity issuance machinery
- **Shelf:** S-3ASR (automatic shelf) filed 2026-01-07, with 424B5s on 2026-01-07/08 (EDGAR submissions). This was the Jan-2026 deal: 6.875M shares + 1.25M pre-funded warrants at **$16.00**, $130M gross, $122.0M net (10-Q Note 7).
  - At ~$0.42B of market value, PHAT will likely **not qualify as a well-known seasoned issuer (WKSI) at its next 10-K**. WKSI needs ≥$700M of public float; that is an inference from the threshold.
- **ATM:**
  - $150M available and unused under the 2023 Jefferies ATM (10-Q Note 7). **At $5.18 that is ~29M shares, ~36% of basic.**
  - The 2023 S-3 behind it went effective 2023-11-17. Its three-year Rule 415(a)(5) window ended ~2026-11-17, so whether the ATM has been re-papered on the new shelf is UNVERIFIED.
- **Plan evergreens:** the 2019 plan adds 5% of outstanding shares every January through 2029; the ESPP adds 1% (10-Q Note 7). Pools currently available are 4.85M (2019 plan) + 1.71M (ESPP) + 0.41M (inducement) = **6.97M shares**.
- **Run-rate dilution:**
  - 9M-26 non-offering issuance was **2,928,908 shares** (9,803,908 total increase − 6,875,000 offering; balance-sheet share counts), **4.8% annualized**. That occurred while the stock traded mostly at $7-18.
  - At $5.18, ~$24M/yr of SBC equals ~4.6M shares (**~5.4%/yr**) if granted in full-value awards.
  - The 401(k) match (~$6.6M/yr) adds ~1.3M shares/yr.
  - **The bull's 3%/yr (base) and 2.5%/yr (bull) are too low; 4-5%/yr is the honest run-rate.**
- **No convertibles and no preferred issued.** 40M blank-check preferred shares are authorized (balance sheet).

### 2c. Debt and royalty traps (10-Q Notes 5-6)

**Hercules term loan: $175M**
- Rate is the greater of Prime + 3.10% or **9.85%**.
- Interest-only through Dec-2027, then 2.5%/month amortization (**$52.5M in 2028**), with **$126.0M due 2/1/2029** including the $3.5M final fee.
- Maturity extends to 12/1/2030 only on "a specified revenue milestone" (UNVERIFIED) and a pro forma liquidity test.
- Secured on substantially all assets, **including IP**.
- **Covenants:**
  - (i) Minimum cash of 20% of principal (15% once trailing-3-month revenue reaches ≥$75M).
  - (ii) A performance test that must pass one of three: market cap > **$900M** (currently **failed**: ~$0.42-0.46B), cash ≥ 50/40/30% of principal, or trailing-3-month revenue ≥ 75% (2026) / 70% (2027+) of projected.
  - PHAT is relying on the cash and revenue prongs. A revenue miss and a cash draw together would test this covenant.

**Revenue-interest financing (RIF): $275M funded**
- 10% royalty with undisclosed step-downs. Effective rates were **8.4% in FY25** ($14.7M / $175.1M) and **8.75% in 9M-26** ($19.0M / $217.3M); derived.
- Cap is 200% = **$550M**. Minimum totals: **$275M by 12/31/2028** and **$550M by 12/31/2037**. Paid so far: $36.4M.
- **Default acceleration:** 1.65x the investment (**$453.75M**) less payments until 4/1/2028, and 2.0x ($550M) after.
- **Minimum cash covenant**, measured against (investment − royalties paid):
  - 50% through 9/30/2027, which is **$119.3M from 10/1/2026**;
  - 75% from 10/1/2027 (my estimate **~$150M**, at ~$73M cumulative royalties by then);
  - 100% from 10/1/2028 (~$155M).
- **Free cash above the RIF covenant today: $184.6M − $119.3M = ~$65M.**
- A breach is an event of default that accelerates ~$417M (1.65 × $275M − $36.4M) on a ~$0.44B equity.
- RIF change-of-control terms were not found in the 10-Q/10-K text I read (UNVERIFIED). The term loan's prepayment fee is halved on a change in control.

**The 2028-29 wall:**
- RIF true-up at 12/31/2028: **~$140-150M** (my model: $146M in the corrected base, at 8.5% royalties on near-consensus revenue).
- Term-loan amortization: **$52.5M** in 2028.
- Term-loan balloon: **$126M** on 2/1/2029.
- **Total: ~$320-330M due within ~14 months**, against $184.6M of cash today.
- In my corrected base (exclusivity upheld; scratchpad `bear_model.py`), cash is **$114M at end-2028 and $103M at end-2029**. The company survives, but with **no business-development capacity before 2030 without new capital.**
- A $40M/yr revenue shortfall (my harsher case) leaves **$27M at end-2029**, so it would need the term-loan extension, a refinancing or equity.
- Management's statement that cash "will be sufficient to … satisfy all outstanding debt obligations without requiring additional debt or equity financing" (Q3 Ex-99.1) holds only if revenue stays near consensus and the FDA outcome is favourable.

**Business development needs capital the covenants do not leave.** Management is "actively now starting conversations with multiple parties around in-licensing opportunities", targeting a launch "by 2030, 2031, at the outside date, 2032" (Evercore ISI 2026-12-01, Investing.com, secondary). With ~$65M of unrestricted cash above the covenant, any meaningful in-licensing deal before 2029 implies new equity or debt.

---

## 3. Competitive & margin-compression risk

1. **Generic vonoprazan, the existential threat.**
   - Who: BDR Pharmaceuticals sued FDA (D.D.C., 2026-10-21), and a second purported ANDA filer, **Saba İlaç**, seeks to consolidate a related case (10-Q Part II Item 1).
   - The legal argument appears in Phathom's own 10-K: **"The FDA interprets QIDP designation to apply to a specific drug product, including a specific dosage form of the product."** The tablets are not the QIDP-designated product; the H. pylori Paks are.
   - FDA's June-2025 grant extended GAIN to the tablets through the "umbrella" policy, on Phathom's citizen petition (10-K). That grant moved the stock **+90.2% in one day**: $4.69 to $8.92 on 2025-06-06 (yfinance). Today's $5.18 is only 10% above that pre-grant price.
   - **FDA opened a docket on its own decision** (FDA-2026-N-13038; comments closed 2026-11-23). Per RAPS (2026-12-04), FDA asked "whether it could potentially carve out the H. pylori indications from Voquenza's labeling" and whether that would exclude the tablets from NCE*GAIN.
   - AAM urged FDA to "reaffirm that QIDP designation under section 505E applies to a specific sponsor's drug product". PhRMA said FDA "already has resolved the questions".
   - Management (2026-12-01): "Both of those cases have been stayed for a period of several months"; FDA "will provide an update in February or March to the courts" (secondary transcript).
   - **A carve-out is economically a loss.** The Triple Pak was ~1% of FY25 revenue (10-Q Note 3), so H. pylori is a rounding error and GERD tablets are the business.
   - **If GAIN is lost,** the composition-of-matter patent expires Aug-2028 without its PTE. The PTE's scope for the tablets "can[not] be assured", because the 607-day PTE was granted on the Dual Pak approval. The formulation patent expires Aug-2030 (10-K). Generic entry then plausibly falls in 2028-2030 (the bull's range, which I accept).
2. **Tegoprazan (Sebela).**
   - NDA submitted 2026-01-09 for EE healing, EE maintenance and NERD. Phase 3 TRIUMpH showed **superiority to lansoprazole** in EE healing across LA grades at weeks 2 and 8 (p<0.0001 / p=0.0083), superior 24-week maintenance vs PPI, and NERD superiority vs placebo. Approved in 21 countries. "Anticipates" US approval in **January 2027** (Sebela PR, 2026-01-12).
   - Approval status as of today is UNVERIFIED: my web-search budget was exhausted before I could confirm a PDUFA action.
   - It targets the same gastroenterologist call point and the same PPI step-edit payers. The 10-K also names **fexuprazan** (Daewoong, seeking a US partner) and **linaprazan glurate** (Cinclus; EU Phase 3, US Phase 3 planned).
   - Management did not mention tegoprazan at Evercore. The "3-year commercial lead" claim cited by the bull is from a secondary source.
3. **Generic PPIs and payer friction.**
   - The 10-K says: "Utilization management for access to VOQUEZNA in the treatment of GERD typically requires a generic PPI step edit via a prior authorization."
   - About 35% of scripts are cash-pay (Q3 Ex-99.1). That share is the structural symptom of access friction, and it is why blended net per Rx ($223) is below management's covered-script $250-300.
   - The July-2026 guidance cut ($320-345M to $310-325M; Q2 Ex-99.1) shows payer friction capping the ramp.
4. **The demand curve after the DTC cut is decelerating.**
   - Revenue growth: QoQ +27.4% (Q2) then +14.1% (Q3); YoY +104% / +88% / +71% (XBRL; derived).
   - Covered scripts grew +24% QoQ in Q2 and +19% in Q3; covered share was flat at 64-65% (Ex-99.1s).
   - Q1 seasonality is real: Q1-26 revenue was +1.2% QoQ, and gross sales fell −13% QoQ while GTN dropped 6 points.
   - 2025's margin leap came from cutting $56.4M of DTC advertising. Advertising is now rising again (+$3.6M YoY in Q3), and management guides a 2027 opex run-rate "just under $260 million" as "a fair expectation" (Evercore, secondary).
   - That compares with a 9M-26 annualized non-GAAP opex of ~$231M, so **incremental margins compress in 2027**.
5. **Margin direction is down, not up.**
   - Gross margin has already reset from ~87% (2025) to ~78-80% (2026) on fulfillment costs.
   - Takeda royalty (~10%) plus RIF royalty (8.5-8.75%) take **~19% of net sales** before opex.
   - Up to $250M of Takeda sales milestones (tiers undisclosed) will hit as sales scale.
   - The $0-copay program and a second PCAB both push GTN up.
   - **There is no "peak margin" to defend, but there is also no path to the 40%+ operating margins a 5x would need** (Section 5).
6. **Customer concentration:** three wholesalers account for 67% of Q3 sales and 80% of AR (10-Q). This is normal for US pharma but leaves no pricing leverage against the channel.

---

## 4. Pre-mortem (written as of December 2031): PHAT trades at ~$1.30, −75% vs $5.18

*This is an illustrative narrative built from the risks documented above, not a forecast of specific dated events.*

**The decisive blow, March 2027.**
- FDA filed its promised status report in the BDR/Saba cases. Its reading echoed the sentence Phathom itself had printed in every 10-K: QIDP status "appl[ies] to a specific drug product."
- FDA announced it would revise the June-2025 citizen-petition response and treat the GAIN extension as attaching to the Paks only. NCE exclusivity for the tablets reverted to the original 5/3/2027 date.
- The stock fell ~55% in two days, back below the pre-grant $4.69 of June 2025, because the business now carried $692M of hard claims.
- Phathom sued under the APA and lost its preliminary-injunction motion.
- BDR, Saba and two more filers had Paragraph IV ANDAs received in 2027. Phathom sued on the '488 and '411 patents, triggering 30-month stays.

**The commercial squeeze, 2027-2028.**
- Tegoprazan launched in early 2027 with head-to-head superiority over lansoprazole in its label claims and aggressive co-pay cards.
- Phathom answered with its BlinkRx $0-copay offer. GTN, already guided 55-59%, went above 60%, and net revenue per script fell below $200.
- FY27 revenue was ~$415M against the $488M consensus of Dec-2026. FY28 was ~$470M.
- The RIF minimum-cash covenant rose to ~$150M on 10/1/2027, which froze in-licensing.

**The debt wall, 2028-2029.**
- At 12/31/2028 Phathom wired a ~$150M RIF true-up, after $52.5M of 2028 term-loan amortization.
- The revenue milestone for the 2030 maturity extension was missed. To meet the $126M Feb-2029 balloon, the company sold ~40M shares at ~$2.50 in late 2028 (+45% share count).

**Generic entry, 2029-2030.**
- A district court held the '488 PTE inapplicable to the tablets and found BDR's formulation did not infringe '411.
- Generic vonoprazan launched in Q1-2030 at a fraction of WAC. Branded GERD scripts fell ~80% within three quarters.
- FY30 revenue was ~$160M and FY31 ~$80M.

**Where it ended.**
- The RIF's $550M minimum still had ~$250M outstanding, due by 2037 regardless of sales.
- By December 2031 the equity was a ~$175M stub (cash less the discounted RIF remainder, plus an authorized-generic tail) over ~135M shares: **~$1.30**.

**The alternative road to −75% even with a legal win.**
- Revenue plateaued at ~$550-650M behind PPI step edits and a second PCAB.
- Opex crept to ~$320M as the company built a GI pipeline.
- In 2029 it in-licensed a Phase 3 GI asset for ~$300M upfront, funded with RIF-free cash after the true-up plus a ~10% equity raise, and the asset failed in 2030.
- By Dec-2031, with VOQUEZNA five months from its May-2032 LOE, the market valued PHAT at net cash less the RIF remainder over ~115M shares: **~$1.50-2.50**.

**The tells that were visible in December 2026:**
- Q3 GTN below the guided range;
- fulfillment COGS tripling;
- net revenue per Rx below management's own arithmetic;
- a 71% drawdown with zero insider buying;
- FDA reopening its own decision and asking about a carve-out;
- a market that had already de-rated the stock to ~2x forward sales *before* the lawsuit.

---

## 5. Bull math audit

| # | Bull item | Problem | Correction |
|---|---|---|---|
| 1 | P0 $5.25 (18:22 UTC) | Stale vs my IBKR print | **$5.18** (IBKR 19:27:53 UTC). 5x = $25.90; 10x = $51.80. |
| 2 | Bear-scenario weight 0.45 | Under-weights evidence that FDA is reconsidering: it opened a docket on its own decision and explicitly asked about a carve-out (RAPS 12/4); both suits are stayed pending FDA's Feb/Mar-2027 update (Evercore, secondary); Phathom's 10-K concedes FDA treats QIDP as product- and dosage-form-specific; Loper Bright removes deference | **0.50** |
| 3 | Bull-scenario weight 0.11 | Needs ~$1B revenue by 2030, about 2x the consensus trajectory, after a 2026 guidance cut, with covered-Rx QoQ growth decelerating (+24% to +19%) and a superior-to-lansoprazole PCAB entering | **0.07** |
| 4 | Base revenue $470M / $575M / $660M / $715M / $770M (FY27-31) | No 2027 guidance yet; Q1 seasonality (Q1-26 +1% QoQ); QoQ deceleration; tegoprazan; $0 copay raises GTN | **$460M / $560M / $635M / $685M / $730M** |
| 5 | Gross margin 79% | Every 2026 quarter shows a 10-12% non-royalty COGS run-rate (78.3% in Q3); "one-time" is contradicted | **78.5%** |
| 6 | Opex ex-SBC rising to $300M | Management already accepts a ~$260M 2027 run-rate and is pursuing in-licensing for a 2030-32 launch | **$260M (2027) rising to $315M (2031)** |
| 7 | Takeda sales milestones "as modeled" (undisclosed) | Up to $250M contractual (10-Q Note 3), tiers undisclosed; the bull bridge shows no visible line | **$50M across 2029-31** (assumption, UNVERIFIED tiers) |
| 8 | Dilution 3%/yr (base), 2.5% (bull) | 2026 non-offering issuance ran at 4.8%/yr at much higher prices; SBC at $5.18 ≈ 5.4%/yr; 401(k) paid in stock; 5% + 1% evergreens | **4%/yr (base), 3.5% (bull)** |
| 9 | RIF royalty 8.0% | Realized 8.4% (FY25) and 8.75% (9M-26) | **8.5%** |
| 10 | **Y3 exit 4.5x EBITDA** (EV $954M) for an asset with 2.3 years to LOE | Peer multiples (COLL/SUPN/HRMY/ANIP) are not a single-asset company with a dated cliff. In the bull's own numbers, the PV of the remaining brand cash flows (2030, 2031, Jan-May 2032 + 10% tail, after 5% tax, 12% discount) is only **~$600M ≈ 2.8-2.9x 2029 EBITDA**. The bull's Y3 equity is overstated by **~$300M (~$3/share)**. | Value Y3 on the DCF of the remaining flows |
| 11 | Y5: +$482M net cash counted 1:1 | Accumulated cash is most of base-case Y5 value, but management says it will spend it on in-licensing; small-cap BD rarely returns cost. The 2028-29 wall also leaves cash near ~$100M in 2029 in the corrected base. | Shown both ways: no haircut (central) and a 25% haircut (sensitivity: Y5 0.47x in the harsh case) |
| 12 | Re-rating premise: a win can re-rate PHAT 2-4x toward targets; P(touch \| bull) 0.35 | **The de-rating happened before the lawsuit.** On 2026-10-22, with exclusivity unchallenged, EV was ~$975M (derived: $7.01 × 85.15M basic + PFW, + TL + RIF − cash), **~2.0x FY27 consensus sales**, down from ~5.5x forward sales at the Jan-7-2026 peak (EV ~$1.83B on prior FY26 guidance midpoint $332.5M). A 5x needs EV ~$2.69B ≈ **5.5x FY27 consensus**, i.e. above the all-time post-launch peak multiple with ~1.5 fewer years of exclusivity. The bull's own bull-case Y3 price ($20.21) is still 22% below the 5x line. | P(touch \| win) ≈ **0.05** |
| 13 | Probability-weighted Y5 ≈ 1.0x | Follows from items 2-11 | **≈0.60x** (0.50 × 0.04 + 0.43 × 1.01 + 0.07 × 2.05) |
| 14 | Bear-case Y5 $0.20 | Accepted as directionally right. The 2037 RIF minimum and the 2028 true-up make the equity a stub after generic entry. | unchanged (0.04x) |

**Corrected bridge** (`bear_model.py`; same structure as the bull's: Q4-26 at the guidance midpoint, the term-loan schedule, the RIF true-up, 5% cash tax, ΔNWC at 5% of Δrevenue, 3.5% interest income). This is conditional on exclusivity being upheld.

| Case | Cash end-2028 | Cash end-2029 | Cash end-2031 | Y3 price (multiple of P0) | **Y5 price (multiple of P0)** |
|---|---|---|---|---|---|
| Bull-base replica (my reconstruction of the bull's inputs) | $147M | $188M | $629M | $6.14 on DCF (bull's 4.5x multiple gives ~$9) | $8.06 (1.56x) |
| **Red-team corrected base** (items 4-9; central) | $114M | $103M | $434M | **$3.96 (0.76x)** | **$5.22 (1.01x)** |
| Harsh correction (rev $450M / $540M / $610M / $655M / $690M, GM 78%, $100M milestones, 4.5% dilution) | $64M | $27M (needs refinancing) | $256M | $2.08 (0.40x) | $3.02 (0.58x) |
| Red-team bull (win + PRN NERD; rev to $980M) | $174M | $247M | $779M | $8.26 (1.60x) | $10.63 (2.05x) |

Single-factor sensitivities on the bull replica, as Y5 multiple of P0: Takeda $100M milestones → 1.32x; dilution 4.5% → 1.45x; opex per management plus BD → 1.40x; GM 78% → 1.48x.

**Corrected base-case Y5 multiple of P0: ~1.0x** (range 0.6-1.0x). **No modelled scenario reaches 5x at Y3 or Y5.** The red-team bull tops out at ~2.0x. A 5x can only come from a speculative overshoot or a takeout during 2027-2029.

---

## 6. Verdict: **KILL**

1. **The mandate fails by an order of magnitude.** The CIO bar is P5_touch > 50%; my estimate is **2.5%**. Even the bull's own figure (6%) fails by 8x.
2. **Every 5x path runs through a coin-flip regulatory event that resolves within ~3-4 months.** FDA's update to the courts is expected Feb/Mar-2027. A loss (or a carve-out) leaves the equity a stub under $692M of hard claims.
3. **A win does not create a 5x path either.**
   - On 10/22/2026, with exclusivity intact, the market paid only ~2.0x forward EV/sales. A win restores roughly $7-9.
   - VOQUEZNA's May-2032 LOE wall caps intrinsic value. The corrected win-case base is ~1.0x at Y5 and ~0.8x at Y3; the best realistic bull case is ~2x.
4. **The quality of the "inflection" is weaker than headlines suggest:**
   - a GTN below the guided range;
   - recurring fulfillment costs;
   - operating cash flow propped up by accrual build;
   - a non-GAAP net income that excludes a contractual liability.
5. **The capital structure (RIF + Hercules) traps cash** through 2028, blocks business development and creates refinancing or dilution risk in exactly the window when a re-rating would have to happen.

This is not "Watchlist Only": no observable KPI over the next 2-4 quarters can turn a 2-3% touch probability into >50%. A favourable FDA update would be a trading event (possibly +40-80%), not a 5-10x thesis.

---

## 7. Three falsifiable kill criteria (next 2-4 quarters)

Any one of these proves the thesis dead. Today the thesis already fails the 5x bar; these criteria would also kill any residual "litigation-win re-rating" trade.

| # | KPI | Kill threshold | Window |
|---|---|---|---|
| 1 | **FDA/court exclusivity outcome** for VOQUEZNA tablets (NDA 215151) | FDA tells the D.D.C. that it will revise or vacate its 6/6/2025 citizen-petition decision, OR adopts an H. pylori carve-out, OR the Orange Book NCE*GAIN 05/03/2032 entry for the tablets is removed or changed, OR the court rules for BDR/Saba on the merits | FDA status update expected Feb-Mar 2027; window through 2027-06-30 |
| 2 | **Revenue trajectory** | FY27 revenue guidance midpoint (Feb-2027 Q4 call) **< $440M** (vs $488M consensus), OR Q1-27 net revenue **< $95M**, OR Q2-27 net revenue **< $108M** (≈ < +45% YoY) | Q4-26 report (Feb-2027) through Q2-27 report (Jul/Aug-2027) |
| 3 | **Unit economics / pricing** | Net revenue per filled prescription **< $205** (Q3-26: $223; Q2-26: $229), OR implied GTN **> 59%** in any quarter, OR gross margin **< 77%** in two consecutive quarters (any one = price war or channel-cost spiral from tegoprazan / $0 copay) | Q4-26 through Q2-27 reports |

A supplementary tripwire is not one of the three. Any equity issuance (ATM or underwritten) or a cash balance below $150M before 10/1/2027 would confirm the RIF covenant and debt-wall trap.

---

## 8. Adjusted probabilities

**Outside-view anchor** (`05_calibration/base_rates.json`, computed 2026-12-09; survivor-biased upward):
- $150M-$5B starting cap: P(touch ≥5x in 60 months) = 2.8%-7.9% (typical ~6%); P(touch ≥10x) = 0.5%-2.4%; P(terminal ≥5x) = 0.9%-5.9%.
- $150M-$1B bucket: touch ≥5x = 3.7%-11.3%.
- **Anchor used: 6%.**

**P5_touch: 6.0% → 2.5%.**

| Step | Multiplier | Result | Reason |
|---|---|---|---|
| Start | | 6.0% | Typical base rate |
| 1 | ×1.3 | 7.8% | High dispersion and a near-term binary. Realized volatility is **76% (1-year) / 92% (3-month)**, from yfinance daily closes. A driftless lognormal at 60-80% vol gives a 9-14% 5-year touch-5x probability; that is an upper bound because value decays toward a dated LOE. |
| 2 | ×0.5 | 3.9% | **≈50% probability of an adverse FDA/court outcome (or carve-out) that eliminates every 5x path.** Evidence: FDA opened a docket on its own June-2025 decision and asked about a carve-out (RAPS 2026-12-04); both suits are stayed pending FDA's Feb/Mar-2027 update (Evercore, secondary); Phathom's 10-K says FDA treats QIDP designation as dosage-form-specific. |
| 3 | ×0.65 | ≈2.5% | **Even with a win, a 5x needs ~5.5x FY27 consensus EV/sales (EV ~$2.69B).** That compares with ~2.0x paid on 10/22/2026 with exclusivity unchallenged, and is above the ~5.5x all-time post-launch peak (Jan-2026) with ~1.5 fewer years of runway. LOE is May/Nov-2032 at best. A takeout ≥$25.90 means ~$2.7B EV for ≤5 years of protected cash flow; no precedent was verified. Capital structure is treated as neutral: leverage raises equity volatility, but covenant-trapped cash and the 2028-29 wall raise dilution risk. |

- **Cross-check by scenario tree:** P(win) 0.50 × P(touch | win) 0.05 + P(loss) 0.50 × ~0 = **2.5%**.
- **P5_touch = 0.025.**

**P5_terminal** (price ≥ $25.90 on 2031-12-09): **0.5%.**

| Step | Multiplier | Result | Reason |
|---|---|---|---|
| Start | | ~2.5% | Terminal ≥5x base rate (0.9-5.9%), mid-range |
| 1 | ×0.5 | 1.25% | Exclusivity binary |
| 2 | ×0.4 | **0.5%** | On 12/9/2031 VOQUEZNA is ≤5 months from LOE (≤11 with pediatric exclusivity), so terminal value is cash plus whatever business development has built. $25.90 × ~115M diluted shares ≈ $3.0B needs ~$2.5B of value from as-yet-unidentified in-licensed assets. |

- **Tree:** 0.50 × 0.01 = **0.5%**, which is ≤ P(red-team bull) of 0.07 and ≤ P5_touch.
- **P5_terminal = 0.005.**

**P10_touch** ($51.80; ~$4.6B fully diluted equity, ~$5B EV ≈ 10x FY27 consensus sales, ~2.7x the all-time post-launch peak EV): **0.2%.**

| Step | Multiplier | Result | Reason |
|---|---|---|---|
| Start | | 1.2% | 10x-touch base rate (0.5-2.4%) |
| 1 | ×1.3 | 1.56% | Volatility |
| 2 | ×0.5 | 0.78% | Exclusivity binary |
| 3 | ×0.25 | ≈0.2% | Valuation unreachable on any modelled revenue path; the red-team bull is ~2x |

- **Tree:** 0.50 × 0.004 = 0.2%.
- **P10_touch = 0.002**, which is ≤ P5_touch.

**Consistency checks:**
- P10_touch (0.2%) ≤ P5_terminal (0.5%) ≤ P5_touch (2.5%).
- No scenario reaches 5x at Y5 (bull 2.05x), so P5_terminal is driven only by business development or overshoot and stays below P(bull) = 0.07.
- Scenario weights are bear 0.50 / base 0.43 / bull 0.07 (sum 1.00).

**Comparison with the bull:** P5_touch 0.06 → **0.025**; P5_terminal 0.01 → **0.005**; P10_touch 0.005 → **0.002**. The CIO bar (P5_touch > 50%) is **not met by ~20x**.

---

## Sources (all fetched 2026-12-09 unless stated)
- IBKR `get_price_snapshot`, conid 389073036: last $5.18 at 2026-12-09 19:27:53 UTC (REALTIME); misc_statistics. IBKR `get_option_parameters`/`get_option_data` and snapshots for the PHAT Jan-21-2028 chain: quotes bid $0.10-1.00 against a placeholder $5.00 ask, with stale lasts, so no usable implied tail.
- SEC 10-Q Q3-26, accn 0001193125-26-436961: https://www.sec.gov/Archives/edgar/data/1783183/000119312526436961/phat-20260930.htm (balance sheet, cash flow, Notes 1-10, MD&A, Part II Items 1/1A, Item 4).
- SEC 10-Q Q2-26, accn 0001193125-26-324867; Q1-26, accn 0001193125-26-193946; Q3-25, accn 0001193125-25-257390 (revenue-allowance roll-forwards, Takeda royalty, cash flows).
- SEC 10-K FY25, accn 0001193125-26-073379: https://www.sec.gov/Archives/edgar/data/1783183/000119312526073379/phat-20251231.htm (competition, PTE/GAIN/QIDP language, NOL and Sec. 382, auditor EY, FY25 allowance table, prior debt schedule).
- SEC 8-K Ex-99.1 Q3-26, accn 0001193125-26-436959, and Q2-26, accn 0001193125-26-324865 (Rx counts, guidance, non-GAAP definitions, BlinkRx $0 copay, previous FY26 guidance $320-345M).
- SEC submissions JSON, CIK 1783183 (S-3ASR and 424B5s Jan-2026; 8-Ks of 2026-10-23, 10-26, 11-18, 11-30, 12-04); Form 4s accn 0001193125-26-418114 and 0001193125-26-385250; Schedule 13G/A accn 0000914208-26-000448 (Invesco 0.0%).
- SEC XBRL companyfacts, CIK 1783183 (quarterly revenue, COGS, AR, inventory, accrued liabilities, SG&A, R&D, SBC, interest).
- yfinance: PHAT `info` (short interest 9.69M, 12.5% of float; total debt $555.4M; analyst targets), `revenue_estimate` (FY27 $488.0M, range $435-543M), daily history 2025-06-01 → 2026-12-09 and full history (event-day closes; 1-year realized vol 76%).
- RAPS, "Brand-name drugmakers, generic drugmakers at odds over Voquenza exclusivity" (2026-12-04): https://www.raps.org/resource/brand-name-drugmakers-generic-drugmakers-at-odds-over-voquenza-exclusivity.html
- Investing.com, "Phathom at Evercore ISI HealthCONx: VOQUEZNA growth offsets legal risk" (2026-12-01; secondary transcript summary): https://za.investing.com/news/stock-market-news/phathom-at-evercore-isi-healthconx-voquezna-growth-offsets-legal-risk-93CH-4604450
- Stocktitan, Phathom "Provides Update on FDA Litigation" press release (2026-10-26): https://www.stocktitan.net/news/PHAT/phathom-pharmaceuticals-provides-update-on-fda-hl7zzhuy7gy8.html
- Sebela tegoprazan NDA submission (PR Newswire, 2026-01-12): https://www.prnewswire.com/news-releases/sebela-pharmaceuticals-announces-submission-of-new-drug-application-to-fda-for-tegoprazan-for-the-treatment-of-gastroesophageal-reflux-disease-302657918.html
- Web search results (2026-12-09) for the BDR lawsuit coverage (GlobeNewswire / Investing.com / RTTNews listings). My search budget was exhausted before I could check tegoprazan's PDUFA status and the cause of the +22.4% move on 2026-11-24, so both remain UNVERIFIED.
- Stage-1 inputs: `01_screen/shortlist.json` (PHAT), `01_screen/data/shortlist_enriched/PHAT.json`, `PHAT_press_release_scan.json`, `01_screen/data/triage/web_notes.json`, `01_screen/screen_report.md`; calibration `05_calibration/base_rates.json`.
- Red-team model: `/tmp/claude-0/s/834364320345/scratchpad/PHAT/bear_model.py` with output `bear_model_out.json`.
