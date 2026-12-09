# OMDA: Stage-3 Short-Seller Red-Team

## 0. Header

| Field | Value |
|---|---|
| Ticker / company | OMDA, Omada Health, Inc. (CIK 1611115; IBKR conid 789886445) |
| **P0** | **$12.35**. IBKR `get_price_snapshot` last (SMART, status REALTIME), ts 1796849999 = **2026-12-09 20:59:59 UTC**. Prior close $12.35. Cross-check: yfinance 2026-12-09 daily close $12.35. The bull used $12.24 (18:13 UTC); the difference is +0.9% and immaterial. |
| 5x / 10x levels | **$61.75 / $123.50**. $61.75 is **2.31x the all-time-high close** of $26.78 (2025-10-28; yfinance daily history since IPO 2025-06-06). |
| Market cap | $766.2M basic (62,037,725 shares, 10-Q cover as of 2026-11-03) / **$842.2M fully diluted (TSM, 68.20M shares)**. EV is $599.1M (FD cap minus $243.151M cash at 2026-09-30, no debt). |
| Bull summary under attack | Base 57% to $25.13 (2.05x of $12.24); Bull 3% to $122.9 (10.0x); P5_touch 4%. |
| **Red-team verdict** | **KILL** for the 5-10x mandate. |
| **Adjusted P5_touch / P5_terminal / P10_touch** | **2.0% / 1.0% / 0.4%** |
| **Corrected Base-case Y5 multiple of P0** | **1.54x** (bull: 2.05x) |

Primary sources pulled for this report (all fetched 2026-12-09):
- **Q3-26 10-Q**: accn 0001628280-26-071654, filed 2026-11-06 (full text parsed).
- **FY25 10-K**: accn 0001628280-26-015637, filed 2026-03-06 (Item 9A, exhibit index, tax note).
- **DEF 14A**: accn 0001628280-26-027923, filed 2026-04-28 (Cigna/Evernorth commercial terms).
- **8-K 2026-11-23**: accn 0001628280-26-075491 (PAO change).
- **Form 144 filed 2026-12-09**: accn 0001950047-26-012082.
- **SEC XBRL companyfacts** CIK0001611115, and the SEC submissions index.
- **IBKR snapshot** and **yfinance** price history.
- **Web**: evernorth.com EncircleRx consultant page; Q3-26 call transcript (Motley Fool via Webull, secondary); Virta/Hinge/Sword press coverage (secondary).

---

## 1. Accounting and quality of earnings

**Bottom line.** I found no evidence of fraud, and the revenue model is mostly monthly billing in arrears. The "newly profitable" story is still much thinner than the headline. TTM GAAP pre-tax income is $14.0M, and 53% of it is interest on IPO cash. After stock comp, free cash flow is roughly zero. The company is reporting through an **unremediated material weakness** that the bull dossier never mentions.

### 1.1 Material weakness, which the bull dossier omits entirely

- **Q3-26 10-Q, Item 4:** "our disclosure controls and procedures were **not effective** at the reasonable assurance level because of the material weakness in our internal control over financial reporting." The weakness relates to "inadequate formalized processes and control activities to support the financial close and reporting process, including the review of financial information, account analysis, and journal entries."
- **History (FY25 10-K Item 9A; 10-Q risk factors):**
  - Three material weaknesses existed at 12/31/2024: segregation of duties, technical-accounting personnel, and close-process controls.
  - Two were remediated by 12/31/2025. The close-process weakness persists through 9/30/2026, the **third consecutive reporting cycle**.
  - The 10-Q states the weakness "resulted in adjustments to the financial statements for the year ended December 31, 2025, and ... 2023 and 2024." The FY25 10-K cover does not tick the error-correction box, so there was no formal restatement.
- **Upcoming:**
  - The FY26 10-K (~early Mar 2027) will be the **first with a management SOX 404 report** (10-Q risk factor).
  - Omada is an emerging growth company, so there is no auditor 404(b) attestation. The auditor is Deloitte & Touche (DEF 14A), with no auditor change.
- **Finance-team churn during the weakness:** the principal accounting officer (Craig Gracey) moved to VP Investor Relations, and the CFO took over as PAO effective 2026-12-07 (8-K accn 0001628280-26-075491). The company is going into its first 404 assessment without a dedicated chief accounting officer.
- **Why it matters:** the most judgmental line items depend on close-process controls. These are:
  - variable consideration from performance guarantees (listed as a significant estimate in the 10-Q);
  - unbilled receivables;
  - standalone-selling-price allocation between hardware and services;
  - sales-tax reserves.

### 1.2 Receivables: DSO improved, but credit reserves tripled

| Item (10-Q Note 4; XBRL) | 9/30/2026 | 12/31/2025 | 9/30/2025 |
|---|---|---|---|
| Billed AR | $24.6M | $13.6M | $19.4M |
| Unbilled AR | $27.0M | $22.2M | $23.3M |
| Allowance for credit losses | **$(3.42)M** | $(1.16)M | $(1.29)M |
| Allowance as % of gross AR | **6.6%** | 3.2% | 3.0% |
| AR, net | $48.2M | $34.6M | $41.4M |
| DSO (AR / quarterly revenue x days) | 48.6 days | 42.0 days | 56.0 days |

- **I concede the bull's DSO point.** Q3 DSO improved YoY (48.6 vs 56.0 days), and billed AR grew 27% YoY against revenue growth of 34%.
- **The red flag is the reserve.**
  - The allowance is **2.7x YoY**, and it rose 87% in one quarter, from $1.84M to $3.42M.
  - 9M-26 provision was $2.32M vs $1.49M.
  - Net "other adjustments and write-offs" were only +$0.05M in 9M-26, vs $2.18M of write-offs in 9M-25.
  - Q3-26 shows a **$461K "other adjustment" that increased the allowance** outside the provision line. It is **unexplained** in the 10-Q.
- **Reading:** a growing pool of disputed or uncollectible billings is being reserved but not written off, while the counterparty mix is concentrated. Cigna is 60% of net AR ($29.0M, 10-Q balance-sheet footnote).
- **Unbilled AR** is 56% of net AR. That is revenue recognized before invoicing, under activity-based "billable member" definitions. Members count as billable after "three activities" in a 3-6 month look-back, "such as logging in or interacting with the Omada mobile app" (10-Q MD&A).

### 1.3 Adjusted EBITDA vs GAAP, SBC and one-offs

- **FY26 guidance:** adj. EBITDA of $32-34M (8-K Ex-99.1, 2026-11-05).
- **9M-26 GAAP:** operating income was only **$3.59M**, a 1.4% margin (10-Q).
- **TTM:**

  | Item | TTM ($M) | Comment |
  |---|---|---|
  | GAAP operating income | 6.87 | 2.1% margin |
  | D&A | 6.22 | |
  | SBC | 19.44 | 5.8% of revenue; XBRL AllocatedShareBasedCompensationExpense |

  SBC is the **dominant add-back**, at about 60% of the gap between adj. EBITDA and GAAP operating income.
- **SBC is rising, not falling.**
  - Q3-26 SBC was $5.85M (6.4% of revenue) vs $3.54M a year earlier.
  - Unrecognized SBC is **$62.8M**: $51.6M of RSUs over 3.3 years plus $11.2M of options over 2.0 years (10-Q Note 7).
  - RSU grants in 9M-26 were 3.43M at $14.10 grant-date fair value, or $48.3M.
- **Interest income carries the bottom line.**
  - TTM interest income is $7.47M: Q4-25 $1.89M plus 9M-26 $5.58M (XBRL InvestmentIncomeInterest).
  - TTM pre-tax income is $14.03M, so **53% of TTM pre-tax income is interest on IPO cash**.
  - Tax expense is $0 in every period (NOL shield).
- **One-off in Q3-26:** G&A includes a "**$2.4 million one time charge related to tax obligations**" (10-Q MD&A). The risk factors say "We have not collected sales taxes in all jurisdictions ... we may have exposure for potential sales tax liability, including interest and penalties ... any sales tax exposure may be material."
  - Q3-26 also shows $262K of interest expense with zero debt, "related to other obligations."
  - Excluding the charge, Q3 GAAP operating income would be ~$7.2M. However, the exposure is open-ended, not proven one-time.
- **Free cash flow.**
  - TTM FCF is $22.5M: OCF $28.7M minus PP&E $0.54M minus capitalized software $5.66M (XBRL). **After SBC it is $3.1M.**
  - 9M-26 FCF is **$2.5M**, and **-$13.2M after SBC**. The TTM figure depends on a single seasonal quarter, Q4-25 (OCF $21.4M).
- **Cash build is mostly employee option exercises.** Cash rose $21.1M in 9M-26 ($222.0M to $243.2M). Of that, **$18.7M came from financing**, i.e. option exercise proceeds of $20.0M less $1.3M of tax withholding. Only $2.5M came from FCF.

### 1.4 Capitalized and deferred costs

All of these are immaterial individually, but every one flatters GAAP.
- **Capitalized software:** $4.5M in 9M-26, vs $4.7M added and $3.0M amortized in FY25 (XBRL CapitalizedComputerSoftwareAdditions and Amortization). That is a ~$1.7M/yr EBIT benefit.
- **Deferred commissions:** $12.9M on the balance sheet. 9M-26 capitalized $3.6M vs $2.9M amortized, a +$0.7M benefit.
- **Prepaids and other current assets:** jumped from $8.3M to $14.9M in 9M-26 (+$6.6M), mostly not explained. Contract assets are only $0.8M of this.
- **Revenue-allocation shift.** The MD&A says "a greater portion of revenue allocated to hardware, rather than services, due to incrementally higher device cost." Hardware revenue is recognized **at shipment**, so this pulls revenue forward slightly: +$1.5M in Q3-26 and +$2.9M in 9M-26.
- **Hardware runs at a gross loss**: 9M-26 hardware revenue was $21.8M against cost of $34.2M, a **-$12.4M** loss (10-Q income statement).

### 1.5 Gross margin is seasonal; Q3 is the peak

- **Quarterly GAAP gross margin in 2026:** Q1 62.4%, Q2 72.6%, Q3 75.9% (XBRL GrossProfit/Revenue). Q1 was also an operating loss (-$4.8M) with OCF of -$11.8M.
- **The bull extrapolates the Q3 services GM of 84.5%.** Q1-27 will carry the HCSC launch "phased throughout the entire year" and extra care-team staffing ("all in support of hitting our longer-term gross margin target of 80%", CFO Cook, Q3 call, Motley Fool transcript via Webull). That makes another Q1 GAAP loss likely.

### 1.6 Related party: Cigna is customer, channel, vendor and 5.5% holder

- **Q3-26 Cigna-affiliate revenue:** $57.7M of $91.3M (63.2%). 9M-26: $165.0M (10-Q income-statement footnotes).
- **Omada pays Cigna back.**
  - Related-party S&M expense was **$25.6M in 9M-26 ($8.7M in Q3)**, or **15.5% of Cigna revenue**.
  - Total related-party expenses were $33.5M in 9M-26 (cost of revenue $4.1M, R&D $2.4M, S&M $25.6M, G&A $1.4M).
  - Cash paid to Cigna affiliates was $22.8M in 9M-26 (Note 8).
- **The DEF 14A explains the mechanism.** "Omada pays Evernorth an administrative fee, which is built in to the pricing terms." The renewal therefore has two price levers against Omada: the program price under MFN, and the admin fee.
- **Deferred revenue fell 4.9% YoY** ($25.8M vs $27.2M) while revenue rose 34%. Deferred revenue was 28% of quarterly revenue, vs 40% a year earlier, so forward visibility is weaker. $19.2M of the deferred revenue is Cigna's.

### 1.7 Other checks

| Check | Finding | Source |
|---|---|---|
| Going concern | None. Cash is "sufficient ... for at least the next 12 months." | 10-Q liquidity section |
| Legal | No material litigation. | 10-Q Part II Item 1 |
| Auditor | Deloitte & Touche, no change. | DEF 14A |
| Restatement | No formal restatement, but prior-period adjustments were made (§1.1). | 10-K / 10-Q |
| Inventory | $4.9M vs $3.1M YoY, ~51 days of hardware COGS vs ~28. Immaterial in dollars, but there is **no obsolescence reserve**. | 10-Q Note 4 |
| Section 382 | The IPO and preferred conversion may have caused an "ownership change," which would limit the $358M of federal NOLs. NOL usability is **UNVERIFIED**; the 10-K only warns. | FY25 10-K |

---

## 2. Dilution and capital-structure traps

**Clean on debt; leaky on equity.**

**What is clean (verified):**
- **No debt.** The MidCap term loan and revolver were repaid on 2025-07-31 (principal and interest $31.0M + $0.4M, 10-Q liquidity section). Total liabilities are $75.4M, all current. There are no lease or non-current liabilities.
- **No converts, warrants or preferred.** All warrants were exercised and all 118.2M preferred shares converted into 39.4M common at the IPO (10-Q Note 6). XBRL WarrantsAndRightsOutstanding = 0.
- **No ATM, S-3 or 424B5.** The SEC submissions index (fetched 2026-12-09) shows only the S-1 (2025-05-09), the 424B4 (2025-06-09), and S-8s dated 2025-06-06 and 2026-03-06. There are no royalty or synthetic financings.

**Fully diluted share count (re-derived; 10-Q Note 6 reserved-shares table, 2026-09-30):**

| Component | Shares (M) | Note |
|---|---|---|
| Basic (cover, 2026-11-03) | 62.038 | |
| Options outstanding | 7.631 | WAEP not disclosed in the 10-Q. ~$8.20 is derived (FY25 10-K WAEP $7.69 on 10.874M; 9M-26 exercise proceeds $19.98M). Deep in the money at $12.35. |
| RSUs outstanding | 3.595 | |
| Available under 2025 Plan | 3.479 | |
| Available under ESPP | 1.706 | |
| **TSM fully diluted at P0** | **68.20** | 62.038 + 7.631 x (1 - 8.20/12.35) + 3.595. FD market cap **$842.2M**. |
| **Gross all-in (every reserved share)** | **78.45** | 26.5% above basic; $968.8M at P0 |

**Evergreen.**
- The 2025 Plan adds up to **5% of outstanding shares every 1 January from 2026 through 2035**. The ESPP adds **1%/yr** (10-Q Note 7).
- That is up to ~3.7M new reserved shares on 2027-01-01 alone.
- At $12.35, the 9M-26 RSU dollar grant ($48.3M) would need **3.9M shares = 6.3% of basic**.
- The bull's 3%/yr base dilution assumes the grant budget shrinks in dollar terms or the share price rises. I use **3.5%/yr** in the corrected base.

**Insider supply.**
- 62 Form 4s in 6 months and 0 open-market buyers (Stage-1 pack `form4_6m`, `insider_open_mkt_buyers_6m`).
- More than 30 Form 144 notices since 2026-06 (SEC submissions index), including one filed today (2026-12-09): 660 shares from RSUs, de minimis.
- Officers have been exercise-and-sell at $20-25 (bull §2.8, yfinance insider feed).

**Capital-allocation trap.**
- Net cash of $243M (29% of FD cap) is the bull's floor. The 10-Q lists "the use of cash to fund potential acquisitions" among future capital requirements.
- Peers are buying: Hinge bought Cylinder for $105M (Hinge release 2026-08-04).
- A defensive acquisition at today's multiples would convert the floor into goodwill. No buyback is authorized (10-Q: zero mentions of "repurchase").

**Verdict on capital structure.** No financing cliff. The trap is slow equity leakage (~3.5-4.5%/yr) plus a cash floor that management controls.

---

## 3. Competitive and margin-compression risk

**3.1 Customer concentration: the decisive fact (verified from primary sources)**

| Measure | Value | Source |
|---|---|---|
| Cigna affiliates' share of revenue | **63%** of Q3-26 revenue (Partner A 30% + Partner B 33%); **64%** of 9M-26 | 10-Q Note 2 |
| Cigna affiliates' share of net AR | **60%** | 10-Q Note 2 |
| Top-5 health-plan/PBM partners | **78%** of revenue, up from 76% | 10-Q MD&A |

**Contract terms (DEF 14A, 2026-04-28, verified verbatim):**
- "The expiration date of the MSA will be **December 31, 2026** ... the expiration date for the Evernorth Deployments of our cardiometabolic programs is December 31, 2026, and the termination date for the Evernorth Deployments of Omada for MSK will be **March 8, 2027**."
- "Evernorth may also terminate any SOW **for convenience**."
- **MFN:** "if we agree to lower pricing for certain third-party customers ... we will prospectively match the lower pricing."

**Renewal status.** The latest filed amendment is Amendment No. 3 (2025-10-29, FY25 10-K exhibit list). I found no later amendment or 8-K Item 1.01. A web search on 2026-12-09 found no renewal announcement. The Q3 call did not mention Cigna or Evernorth. **Status: UNVERIFIED, 22 days before expiry.**

**Repricing arithmetic.**
- The Cigna book runs at ~$231M/yr (Q3-26 x 4).
- Each **5% price concession costs ~$11.5M of revenue at ~100% decremental margin**, more than TTM GAAP operating income of $6.9M.
- A 10% concession costs $23.1M (6.7% of FY26 revenue).
- MFN also means that any discount Omada uses to win HCSC, CVS or employer business **reprices the Cigna book prospectively**. Omada cannot buy growth elsewhere without cutting price at home.

**3.2 Cigna is already routing GLP-1 populations to competitors**

- Evernorth's EncircleRx consultant page (evernorth.com/consultant-encirclerx, fetched 2026-12-09, © 2026) says: "We are currently partnered with the following vendors as part of the EncircleRx Vendor+ program." The listed vendors are **Form Health, Virta, and Vida**, with "Starting January 1, 2026." **Omada is not listed.**
- Omada remains a Digital Health Formulary cardiodiabesity vendor (Evernorth consultant guide, June 2026, per search result). However, Cigna's own GLP-1 cost-management product, the fastest-growing part of the market, partners with Omada's named competitors.

**3.3 Named competitors and evidence**

| Competitor | Evidence | Threat |
|---|---|---|
| **Virta Health** (private) | >$160M annualized revenue, >80% YoY (Business Wire 2025-09-22). CEO said IPO-ready for 2026 (Axios 2025-09-22). Aggregators cite a $3.1-3.5B valuation (UNVERIFIED). | Inside Cigna's EncircleRx Vendor+. A public listing would give it acquisition currency. |
| **Sword Health** (private) | Launched "Pulse," AI cardiometabolic care for prediabetes, T2D, weight, cholesterol and GLP-1 support, 2026-03-11 (Sword newsroom title, via search). | An AI-first cost structure attacks the human-coach model. Analysts on Omada's own call raised competitors offering **100% fees at risk** (Q3 call). |
| **Vida, Form Health** | EncircleRx Vendor+ partners (evernorth.com). | Cigna channel substitutes. |
| **Hinge Health** (HNGE) | Bought Cylinder (GI) for $105M (2026-08-04). It plans a single app for MSK + pelvic + migraine + GI in 2027 (HIT Consultant 2026-08-05). Bull cites HNGE at 12.1x EV/S (yfinance). | Competes directly in MSK, where the Evernorth MSK SOW ends 2027-03-08. Wins "vendor consolidation" budgets, with expensive stock as currency. |
| **Teladoc/Livongo** | 0.67x EV/S, revenue -3.4% (bull, yfinance). | Shows what the market pays once growth stops. |
| GLP-1 makers, Noom, WW | Direct employer channels (Lilly Employer Connect). Omada participates (bull). | The drug makers are gatekeepers to the GLP-1 companion budget. |

**3.4 Pricing is already falling (10-Q MD&A)**
- Q3-26 services revenue grew 35% while **average members grew 41%**, so **services revenue per average member fell ~4.3% YoY**.
- Management attributes -$2.9M in Q3 and -$6.5M in 9M-26 to "lower average service fees per member."
- **Performance guarantees:**
  - Fees at risk reach "**up to 100%** for falling significantly short of benchmarks."
  - GLP-1 and prescribing guarantees measure ROI "calculated by our customers or channel partners using their claims data," and are "affected ... by factors outside our control, such as drug pricing and rebates" (10-Q risk factors).
  - Management called outcome-based terms "more and more prevalent in our negotiations" (Shao, Q3 call).

**3.5 Pull-forward and peak-cycle signals**
- **Revenue growth by quarter:** 58% (Q4-25), 42%, 43%, 34% (Q3-26), then an **implied +14.5% to +17.1% in Q4-26** (FY guide $344-346M minus 9M actual $257.2M = $86.8-88.8M vs $75.8M; XBRL; Ex-99.1 2026-11-05).
- **Members:** 1.025M (Q1-26), 1.091M (Q2), 1.134M (Q3). Net adds fell from +66K to +43K, and Q4 is guided **down**: "we will step down slightly going into the Fourth Quarter on a total member basis" (CFO Cook).
- **Selling season:** "extending the selling season deeper into Q4 ... something that we typically do not see" (Shao).
- **GLP-1 coverage:** employer coverage "seemingly to decrease heading into 2027" (Shao). The 2025 boom in GLP-1-driven weight-program demand (>50% growth, per search coverage of the Q4-25 call) looks like pull-forward, not a durable rate.
- **Gross-margin gains come from "Care Team efficiency" and AI messaging tools** (10-Q MD&A). Competitors can copy these, and MFN and fees-at-risk contracts let buyers claw them back. I treat 84.5% services GM as **near peak**, not a floor.
- **Medicare:** per the bull's secondary sources (Fierce Healthcare, Boston Globe), Omada did not join the CMS ACCESS first cohort. I did not re-verify this.

---

## 4. Pre-mortem, written December 2031: "OMDA -75% ($12.35 to ~$3)"

1. **Jan-Mar 2027: the renewal was a repricing.** Evernorth extended the cardiometabolic SOWs only after a price reset. MFN had already been triggered by the discounts Omada granted to land HCSC's fully insured book and a large CVS-channel employer. Evernorth also raised its built-in administrative fee and kept steering GLP-1 populations to its EncircleRx Vendor+ partners (Virta, Vida, Form Health). The MSK SOW lapsed on 2027-03-08 in favour of Hinge's consolidated platform.
2. **FY26 10-K (Mar 2027).** Management's first SOX 404 assessment concluded that internal control over financial reporting was **not effective**, with the close-process material weakness still open. There was a late-identified true-up of performance-guarantee accruals and the sales-tax reserve. The FY27 guide came in at +9-11% with flat adjusted EBITDA, against consensus of +19.5%. The stock fell to ~$8 and the bull's "net cash floor" became the debate.
3. **2027-2028: commoditization.**
   - Cheaper oral GLP-1s and manufacturer direct-to-employer programs bundled "lifestyle support" for free.
   - Sword's AI-first Pulse and Virta's post-IPO pricing pushed 100%-fees-at-risk to industry standard.
   - Revenue per member fell 6-8%/yr. Members kept growing, so management kept quoting member growth, but revenue grew low single digits.
   - Q1 seasonal losses returned and SBC rose toward 7% of revenue as RSU grants reset at low prices.
   - Dilution ran ~4.5%/yr through the 5%+1% evergreens.
4. **2029: the cliff.** Cigna moved the cardiometabolic SOW to a competitor at the 2029 renewal. Revenue fell ~40%. The company cut the care team, then spent ~$120M on two small acquisitions to "diversify the channel." The goodwill was impaired in 2030.
5. **Dec 2031.** Revenue was ~$230M and roughly break-even. There was ~$170M of cash and ~92M shares. The market valued it like Teladoc/WW (≤0.6x EV/S): **~$3/share**.

**Root cause.** Investors capitalized a distribution arrangement as if it were a moat. The 63% customer owned the channel, the pricing (MFN), the termination right, and a competing vendor program. The "profitability" was interest income and SBC add-backs at a seasonal margin peak.

---

## 5. Bull math audit

**Arithmetic.** I re-ran the bull's bridge: same inputs, 73.26M gross shares, 2-4% annual dilution, net cash plus 3.5% interest (scratch `rt_model.py`). It reproduces the bull's Base Y5 ($25.45 vs $25.13) and 10x-Bull Y5 ($123.6 vs $122.9) within rounding. **The bull's arithmetic is internally consistent. The errors are in the assumptions and in what was left out.**

| # | Bull assumption | Problem (evidence) | Correction |
|---|---|---|---|
| 1 | P0 $12.24 | Stale intraday; close was $12.35 (IBKR 20:59:59 UTC) | All multiples about 1% lower |
| 2 | Base FY27 growth +19% (= consensus $412.5M) | Q4-26 exit run-rate is +14.5-17.1%. Members are down QoQ in Q4. The selling season ran late. Employer GLP-1 coverage is falling. Services price per member is -4.3% YoY. Cigna renewal under MFN. | **FY27 +13%**, then +12/+11/+10/+9% (FY31 revenue $581M vs bull $675M) |
| 3 | Base GAAP operating margin 10% (FY29) / 15% (FY31) with no repricing | Each 5% Cigna price cut costs ~$11.5M at ~100% decremental margin. SBC rising (6.4% in Q3, $62.8M unrecognized). Hardware sold at a loss. Q1 seasonal losses. | **8% (FY29) / 12% (FY31)** |
| 4 | Base exit multiple 2.0x / 2.2x EV/S | At 9% growth and 12% margin, a 15x EV/EBIT exit = 1.8x EV/S. At the bull's 2.2x, my corrected path would give 1.76x, so most of the correction comes from fundamentals, not the multiple. | **15x EV/EBIT = 1.8x EV/S** (Y5); 18x EBIT (Y3) |
| 5 | Base dilution 3%/yr from 73.26M | The 2026 RSU dollar grant at today's price = 6.3% of basic. Evergreen capacity is 6%/yr through 2035. | **3.5%/yr**, giving 87.0M shares at FY31 (bull 84.9M) |
| 6 | Net cash compounds to $650M | 9M-26 FCF was only $2.5M; 88% of 2026 cash growth came from option exercises. M&A use of cash is disclosed. | Corrected cash flows give $611M of net cash at FY31 (no M&A assumed) |
| 7 | 10x-Bull: 28%/yr growth for 5 years, 26% operating margin, 7.5x EV/S | Needs ~4M members, 3.5x today, at a stable ~$300 price, while price per member falls, the largest channel partners competitors in EncircleRx Vendor+, and Q4-26 members decline. The bull concedes there is "no verified support." | P(bull) **1.5%** (bull: 3%) |
| 8 | Scenario weights 0.40 / 0.57 / 0.03 | Base assumes a clean Cigna renewal. Evidence (MFN, admin-fee lever, EncircleRx exclusion, termination for convenience) argues for more bear weight. | **0.45 / 0.535 / 0.015** |
| 9 | P5 chain: x1.2 for volatility | Double counts: the base-rate sample is already volatile small caps, and the bull admits volatility should fall. | x1.1 |
| 10 | P5 chain: x1.5 for the inflection | Growth is decelerating fast (58% to ~16%). No haircut was applied for the MW or for interest-carried earnings. | x1.4, plus a separate x0.85 for accounting quality |
| 11 | Rounding | 3.8% was rounded up to "≈4%". | Not material, but directionally generous |
| 12 | **Omissions** | No mention of: the MW and ineffective disclosure controls; the allowance at 2.7x; the $461K unexplained adjustment; interest = 53% of pre-tax; SBC-adjusted FCF of ~$3M; the $2.4M tax charge and open sales-tax exposure; $25.6M of related-party S&M paid to Cigna; the EncircleRx Vendor+ exclusion; the PAO change. | Folded into §1-3 and the probability chain |

**Corrected base case** (scratch `/tmp/claude-0/s/834364320345/scratchpad/OMDA/rt_model.py`):

| Line | Y3 (FY29) | Y5 (FY31) |
|---|---|---|
| Revenue | $485M | $581M |
| EBIT (margin) | $39M (8%) | $70M (12%) |
| EV | $698M (18x EBIT) | $1,046M (15x EBIT) |
| Net cash | $443M | $611M |
| Shares | 81.2M | 87.0M |
| **Price** | **$14.05** | **$19.05** |
| **Multiple of P0 ($12.35)** | **1.14x** | **1.54x** |

**Other scenarios.**
- **Corrected bear (repricing):** a 2027 Cigna price reset, revenue growth of 2-4%, and a 0.9x EV/S exit give **$8.65 (0.70x)**.
- **Non-renewal tail:** the bull's own estimate is $4-6 (0.35-0.5x).
- **Probability-weighted Y5:** 0.35 x 0.70 + 0.10 x 0.40 + 0.535 x 1.54 + 0.015 x 10.0 ≈ **1.26x**. The bull's figure was 1.78x. Mine sits in the lower half of the base-rate median range (1.1-1.8x).

---

## 6. Verdict: **KILL** (for the 5-10x mandate)

1. **Required vs available growth.** 5x needs a ~$5.3B FD market cap, 2.3x the all-time-high price. That requires roughly 21-28% compound growth for five years and a premium multiple. Every verified leading indicator points the other way:
   - Q4-26 implied growth of +14.5-17.1%;
   - Q4 member decline;
   - a late selling season;
   - falling GLP-1 coverage;
   - services price per member -4.3% YoY.
2. **Counterparty control.** 63% of revenue sits with one counterparty that has:
   - an MSA expiring in 22 days;
   - a for-convenience exit;
   - MFN pricing protection;
   - an admin-fee lever;
   - its own vendor program listing Virta, Vida and Form Health, not Omada.

   The best realistic renewal outcome is a re-rating toward $19-25 (1.5-2x). The likely outcome is a price concession that erases most of the GAAP operating income.
3. **Earnings quality.** Earnings quality is weaker than presented: an unremediated material weakness heading into the first 404 report, reserves at 2.7x, interest income at 53% of pre-tax, and SBC-adjusted FCF near zero.

**Why not "Watchlist Only".** Even a clean multi-year renewal plus a 20% FY27 guide would only lift P5_touch to roughly 4-5%, an order of magnitude below the CIO bar of >50%. **No plausible near-term event makes this a 5-10x candidate.**

The net-cash floor (~29% of FD cap) makes OMDA a reasonable *value/event* idea for a different mandate. It is not a 10x idea.

---

## 7. Three falsifiable kill criteria (next 2-4 quarters)

| # | KPI | Threshold that kills the bull thesis | Window / source |
|---|---|---|---|
| K1 | **Evernorth/Cigna renewal and Cigna revenue** | Any of: (a) no filed MSA extension covering the cardiometabolic SOWs beyond 2027-12-31 by the FY26 10-K exhibit index; (b) any disclosed price, fee or MFN concession; (c) **Cigna-affiliate revenue (10-Q related-party footnotes) down YoY in Q1-27 or Q2-27**. | FY26 10-K (~early Mar 2027) through Q2-27 10-Q (~Aug 2027) |
| K2 | **Revenue growth** | FY27 revenue guidance midpoint **below +15%** (< ~$397M on FY26 ≈ $345M) at the Q4-26 release (scheduled 2027-03-04 per Benzinga calendar); or reported **Q2-27 revenue below $98.4M** (+12% YoY vs $87.8M). | Mar 2027 / Aug 2027, 8-K Ex-99.1 |
| K3 | **Members and unit price** | Total members at 2027-06-30 **below 1.20M** (under +10% YoY vs 1.091M); or services revenue per average member down **more than 5% YoY** in two consecutive quarters (10-Q MD&A "lower average service fees per member"). | Q1-27 and Q2-27 reports |

If K1-K3 are all passed cleanly, P5_touch rises only to roughly 4-5% (§6). That is a reason to re-underwrite, not to invest under this mandate.

---

## 8. Adjusted probabilities

**P5_touch adjustment chain** (base rates from `05_calibration/base_rates.json`; 5-year ≥5x touch for $150M-$5B starting caps is 2.8-7.9%, e.g. 2.79% for 2013-18 and 7.92% for 2015-20):

| Step | Factor | Result | Reason (cited) |
|---|---|---|---|
| 0 | start | 6.0% | Typical 5-year touch rate |
| 1 | x0.75 | 4.5% | Survivorship bias: the base rate covers survivors only |
| 2 | x1.4 | 6.3% | Verified inflection: TTM revenue +43.4% (XBRL); GAAP operating income positive in 3 of the last 4 quarters; net cash $243M (29% of FD cap); EV/S ~1.8x |
| 3 | x1.1 | 6.9% | Realized volatility 64% over 1 year and 77% over 3 months (yfinance), above the typical sample stock. A zero-drift GBM at σ=0.55 gives a 7.6% touch. I do not apply the bull's x1.2 because that double counts. |
| 4 | x0.5 | 3.5% | Concentration and renewal: Cigna 63% of revenue and 60% of AR; MSA expires 2026-12-31 with for-convenience termination and MFN (DEF 14A); EncircleRx Vendor+ lists Virta/Vida/Form Health, not Omada (evernorth.com) |
| 5 | x0.75 | 2.6% | Deceleration and pricing: Q4 implied +14.5-17.1%; members down QoQ; selling season extended; GLP-1 coverage falling; services price per member -4.3% YoY; fees at risk up to 100% (10-Q, Q3 call) |
| 6 | x0.85 | 2.2% | Earnings quality: unremediated MW and ineffective disclosure controls; PAO consolidated into CFO; allowance 2.7x; 53% of pre-tax is interest income; SBC-adjusted FCF ~$3M (10-Q, 10-K, 8-K, XBRL) |
| 7 | x0.9 | **2.0%** | Target distance: $61.75 is 2.31x the ATH close. A take-out at a normal 30-80% premium ($16-22) does not get there. |

- **P5_touch = 2.0%.** This is consistent with P(bull) = 1.5% plus ~0.5% for partial paths, e.g. a 2028-29 multiple overshoot to 6x+ EV/S on $600M+ revenue.
- **P5_terminal = 1.0%.** Touch of 2.0% times a base-rate terminal/touch ratio of ~0.5 (the range is 0.3-0.75). This is ≤ P(bull) = 1.5%, as required, because only the bull path is above 5x at Y5.
- **P10_touch = 0.4%.** Touch of 2.0% times a base-rate 10x/5x ratio of ~0.2 (range 0.1-0.3). 10x needs a ~$10.8B FD market cap and the full 28% CAGR plus 7.5x EV/S at Y5.

**Consistency checks:**
- P10_touch (0.4%) ≤ P5_terminal (1.0%) ≤ P5_touch (2.0%).
- P5_terminal (1.0%) ≤ P(bull) (1.5%).
- **Versus the CIO bar (P5_touch > 50%): fails by ~25x.**

---

## 9. Data gaps and UNVERIFIED items

- **Evernorth MSA status after 2026-12-31:** UNVERIFIED. No amendment or 8-K was found as of 2026-12-09.
- **Option WAEP at 2026-09-30:** derived at ~$8.20, not disclosed.
- **Nature of the $461K Q3 "other adjustment" and the $6.6M prepaid build:** not explained in the 10-Q.
- **Sales-tax exposure:** total size UNVERIFIED. The reserve amount is not disclosed beyond the $2.4M Q3 charge.
- **Section 382 limits on the $358M of NOLs:** UNVERIFIED.
- **Competitor data:**
  - Virta's valuation and IPO status (aggregators) and Sword Pulse details (newsroom title via search; direct fetch returned 429) are secondary.
  - EncircleRx Vendor+ membership was read directly from evernorth.com on 2026-12-09. Whether Omada participates through another EncircleRx tier is UNVERIFIED.
- **Q3 call quotes** come from a Motley Fool auto-transcript on Webull, a secondary source.
- **Q4-26 earnings date (2027-03-04)** comes from an aggregator search result, a secondary source.

## 10. Sources

**SEC EDGAR (CIK 1611115), fetched 2026-12-09:**
- 10-Q Q3-26 (accn 0001628280-26-071654): https://www.sec.gov/Archives/edgar/data/1611115/000162828026071654/omda-20260930.htm. Used: balance sheet, income statement and footnotes; Notes 2, 4, 5, 6, 7, 8, 9, 11; MD&A; Item 4; risk factors.
- 10-K FY25 (accn 0001628280-26-015637): Item 9A, exhibit index (Evernorth MSA Amendment No. 3 dated 2025-10-29), NOL/§382, single CGM supplier.
- DEF 14A (accn 0001628280-26-027923): Cigna/Evernorth MSA expiry, for-convenience termination, MFN, admin fee; Deloitte.
- 8-K 2026-11-23 (accn 0001628280-26-075491): PAO change.
- Form 144 2026-12-09 (accn 0001950047-26-012082).
- 8-K Ex-99.1 2026-11-05 (accn 0001628280-26-070989): FY26 guide.
- XBRL companyfacts https://data.sec.gov/api/xbrl/companyfacts/CIK0001611115.json and submissions https://data.sec.gov/submissions/CIK0001611115.json.

**Market data:**
- IBKR `get_price_snapshot` conid 789886445, 2026-12-09 20:59:59 UTC: last $12.35, 30-day historical volatility 80.7%, implied volatility 77.1%, 52-week range $10.28-$25.45.
- yfinance (2026-12-09): daily history since 2025-06-06; shares short 8.87M (14.6% of float); 12 analysts with a $26.5 mean target.

**Web (accessed 2026-12-09):**
- https://www.evernorth.com/consultant-encirclerx (EncircleRx Vendor+ partners).
- https://www.webull.com/news/15878139511282688 (Q3-26 call transcript).
- https://secure.businesswire.com/news/home/20250922820925/en/ (Virta).
- https://www.axios.com/pro/health-tech-deals/2025/09/22/virta-health-ipo-ready-2026
- https://swordhealth.com/newsroom/sword-health-launches-pulse-ai-cardiometabolic-care (title and summary via search).
- https://hitconsultant.net/2026/08/05/hinge-health-acquires-cylinder-health/
- https://www.healthcaredive.com/news/hinge-health-cylinder-acquisition-expands-gi-care/827184/
- https://finviz.com/news/418058/ (Q3 whisper and 2027 commentary).

**Calibration:** `/home/user/git_day_2/10x_research_run/05_calibration/base_rates.json`.

**Stage-1/2 inputs:** `01_screen/shortlist.json`, `01_screen/data/shortlist_enriched/OMDA.json`, `02_dossiers/OMDA_bull.md`.
