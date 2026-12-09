# EVER: Stage-3 Short-Seller Red-Team (EverQuote, Inc.)

Mandate: destroy the bull thesis. Every number below was re-pulled in this task from SEC EDGAR (XBRL companyfacts, 10-Q, 10-K, DEF 14A, 13D/A, 10-K/A), IBKR, yfinance or the web. All were fetched on 2026-12-09 and are cited inline. Bull-dossier numbers are used only where I re-verified them.

## Header

| Field | Value |
|---|---|
| Ticker / company | EVER, EverQuote, Inc. (CIK 1640428). Class A on Nasdaq. Class B carries 10 votes per share. |
| **P0** | **$29.57**: IBKR `get_price_snapshot`, conid 324062315, `last`, status REALTIME, ts 1796849990 = **2026-12-09 20:59:50 UTC**. Bid/ask was $28.09/$29.97 (wide; after the close). Cross-check: yfinance `currentPrice` $29.59. The bull used $29.49 (18:02 UTC); the difference is immaterial. |
| 5x / 10x price | **$147.85 / $295.70**. On 39.24M fully diluted shares (section 2a) that is **$5.80B / $11.60B** of equity, against **$1.16B** today. |
| FD market cap / EV | $1,160M FD ($1,049M basic). EV is **$931M** after $229.07M cash (10-Q Q3-26). Debt is zero. |
| Valuation at P0 | EV/TTM revenue 1.17x. EV/GAAP EBITDA 10.0x. EV/adj. EBITDA 7.8x. **EV/owner FCF 13.5x** (section 1d). P/E on FY27 consensus EPS ($2.83, yfinance) 10.5x. |
| IBKR context | 52-week range $13.88-$31.20 (IBKR `misc_statistics`). 30-day historical vol 68.5%; implied vol 59.5% (IBKR). |
| Bull verdict | The bull already says NO: P5_touch ~2.5%, base case 2.10x at Y5. |
| **Red-team verdict** | **KILL** as a 5-10x candidate. Corrected base case: **1.54x at Y5**. **P5_touch 1.5%, P5_terminal 0.5%, P10_touch 0.3%.** |

**What the bull missed or under-weighted (new evidence in this file):**
1. **Related-party traffic.** The controlling shareholder's own companies sell EVER a fast-growing share of its traffic: $3.6M (FY23), $14.5M (FY24), $41.2M (FY25), $42.5M (9M-26). In Q3-26 that was **11.4% of all advertising spend**, and unpaid related-party invoices made up about half of Q3's payables build.
2. **A 2020 material weakness.** EVER filed a **10-K/A** for FY2020 to reverse its ICFR conclusion: material weaknesses in IT general controls over **revenue-related systems**, found after a PwC internal inspection.
3. **The controller has been selling.** He sold under a 10b5-1 plan, then sold **$21.0M of stock to the company** in Aug-2025.
4. **A second AI-disintermediation sell-off.** EVER fell 15% on 2026-09-22 and another 8.2% on 2026-09-23 on Meta "Muse" agent fears. That is on top of the bull-cited −10.9% on the Insurify ChatGPT app (2026-02-11).
5. **The 2023 crash had a name.** It came from the largest customer, Progressive, which was **34% of Q1-23 revenue**. The FY23 largest customer was only 18% of revenue. Today's largest customer is again **34%**.

---

## 1. Accounting & quality of earnings

**Bottom line.** Revenue recognition and receivables are clean. The problems are elsewhere:
- headline FCF overstates owner earnings by about 40%;
- "non-recurring" add-backs recur every year;
- a growing related-party supply relationship with the controlling shareholder;
- an ICFR history that was rewritten after an audit-firm inspection.

### 1a. Revenue recognition, AR and DSO: clean

Revenue is recognized per referral at delivery (FY25 10-K Note 2). Deferred revenue is only $1.81M (XBRL `ContractWithCustomerLiabilityCurrent`, 2026-09-30). There are no contract assets.

PwC's critical audit matter is "Revenue Recognition – Revenue from Certain Referrals". It is a high-effort matter: PwC confirms invoices and uses alternative procedures for "confirmations not returned" (FY25 10-K, auditor's report). This is not a red flag in itself, but it is the account where the 2020 material weakness sat (section 1f).

DSO, computed from XBRL `AccountsReceivableNetCurrent` / quarterly revenue × 91.25:

| Quarter end | Revenue ($M) | AR ($M) | DSO (days) | VMM | GAAP op margin |
|---|---|---|---|---|---|
| 2023-03-31 | 109.2 | 39.2 | 32.7 | 32.6% | −2.2% |
| 2023-09-30 | 55.0 | 22.2 | 36.7 | 35.3% | **−53.5%** |
| 2024-09-30 | 144.5 | 48.2 | 30.5 | 30.4% | 8.1% |
| 2025-09-30 | 173.9 | 68.2 | 35.8 | 28.8% | 10.1% |
| 2025-12-31 | 195.3 | 75.1 | 35.1 | **25.3%** | 9.5% |
| 2026-03-31 | 190.9 | 71.8 | 34.3 | 29.3% | 12.3% |
| 2026-06-30 | 195.1 | 76.0 | 35.6 | 29.2% | 12.0% |
| 2026-09-30 | 218.1 | 79.9 | 33.5 | 28.7% | 11.0% |

- **DSO has stayed in a 30-38 day band since 2023: no AR stretch.** AR grew +17.3% YoY against revenue +25.4%.
- The credit-loss allowance is only $0.1M on $79.9M of AR (XBRL `AllowanceForDoubtfulAccountsReceivable`).
- Three customers hold 31%, 15% and 13% of AR (10-Q Q3-26 Note 2). A single carrier dispute would hit with no reserve cushion. 2023 write-offs were $0.9M (FY25 10-K).
- **VMM is highest in the trough and lowest at the peak** (VMM = revenue minus XBRL `AdvertisingExpense`, divided by revenue). The 2024-26 growth was bought at progressively lower marginal VMM: 37.2% in Q4-23 versus 28.7% in Q3-26.
- Operating margin swings from −53.5% to +12.3% because overhead is fixed. That is the cyclical operating-leverage profile of a peak-cycle business.

**Inventory.** None (asset-light; no inventory tag in XBRL).

**Capitalized costs.** Capitalized software was $19.9M gross / $6.6M net at FY25 (XBRL `CapitalizedComputerSoftwareGross`/`Net`). Capex was 0.76% of TTM revenue. That is immaterial and not aggressive.

The legacy health-agency **commissions receivable** (an upfront-recognized renewal-commission asset) was $7.1M at 12/31/24: $3.0M current plus $4.1M non-current. It was **zero at 12/31/25** (FY25 10-K balance sheet), so that estimate risk is gone. Acquired intangibles also went from $2.97M (Q1-25) to $0 (Q2-25) (XBRL `IntangibleAssetsNetExcludingGoodwill`). I could not trace the reason in what I read (UNVERIFIED); the amount is immaterial.

### 1b. Adjusted EBITDA vs GAAP: a 34% gap, and the add-backs recur

| TTM to 2026-09-30 | $M | Source |
|---|---|---|
| Adjusted EBITDA | **120.0** | 9M-26 $94.88M (Q3-26 Ex-99.1) + Q4-25 $25.1M (FY25 $94.6M − 9M-25 $69.53M, Ex-99.1) |
| GAAP operating income | **89.5** | XBRL `OperatingIncomeLoss` |
| Gap | **30.5 (34% of GAAP EBIT)** | SBC $23.0M (2.87% of revenue) + D&A $3.6M + vendor-termination fee $4.0M |

**The "one-offs" recur.** Something large has been excluded in each of the last four years:
- **2023:** restructuring of $3.8M + $19.8M (XBRL `RestructuringCharges`).
- **2025:** legal settlements of $7.9M + $0.3M (XBRL `LitigationSettlementExpense`).
- **2026:** $4.0M to exit an advertising purchase commitment (10-Q Q3-26 Note 8). EVER signed a five-year, $18.5M advertising commitment in June 2025 and paid **26% of the remaining $15.5M** to walk away 14 months later. That suggests the channel underperformed, or that the AI pivot changed the plan.

SBC is a real cost. EVER spends cash buying back shares to offset it (section 2b).

### 1c. Taxes: GAAP EPS is set to fall, and cash taxes will step up

- TTM net income of $113.8M includes a **Q4-25 tax benefit of $38.2M** (XBRL `IncomeTaxExpenseBenefit`: Q4-25 −$38.19M) from the valuation-allowance release.
- Consensus FY26 EPS of **$2.68 is below FY25's $3.49** (yfinance `earnings_estimate`, yearAgoEps). Reported EPS will fall about 23% in a year when revenue grows about 19%.
- 9M-26 tax expense was $17.98M, but **$12.95M of it was non-cash deferred** (XBRL `DeferredIncomeTaxExpenseBenefit`). TTM current tax was about **$5.3M**, against $22.5M at a 24% rate on about $93.6M of pre-tax income.
- The net DTA fell from $38.7M (12/31/25) to $25.7M (9/30/26) (XBRL `DeferredIncomeTaxAssetsNet`), about $4-5M a quarter. At that pace, **cash taxes normalize by ~2028**, costing about $17M a year of FCF.

### 1d. FCF quality: headline $115M, owner FCF about $69M

| TTM to 2026-09-30 | $M |
|---|---|
| OCF (XBRL) | 121.4 |
| − Capex (XBRL `PaymentsToAcquireProductiveAssets`) | −6.1 |
| **Headline FCF** | **115.3** (14.4% of revenue) |
| − SBC (a real cost, offset with buybacks) | −23.0 |
| − Normalized tax (24% × $93.6M pre-tax, less $5.3M current tax) | −17.2 |
| − Working-capital source (AP +$15.8M, AR −$11.8M, accrued +$1.6M, prepaid −$0.4M; XBRL `IncreaseDecreaseIn*`, Q4-25 derived as FY − 9M) | −6.0 |
| **Owner FCF** | **≈ 69.1 (8.6% of revenue)**; EV / owner FCF = **13.5x** |

**Q3-26 cash flow was flattered by unpaid related-party invoices.**
- Q3-26 OCF was $40.5M (9M $94.40M − 6M $53.92M), including a **+$13.4M AP increase**.
- In Q3-26, EVER *expensed* $17.7M of related-party traffic but *paid* only $11.2M (10-Q Note 10). That is **$6.5M of the $13.4M AP build**.
- Related-party payables rose from **$3.7M (12/31/25) to $11.4M (9/30/26)**. That is about 59 days of related-party expense, against about 34 days at year-end and about 49 days for the AP/advertising ratio overall.

**In a downturn this reverses.** In 2023, AP fell from $30.7M (12/31/22) to $17.2M (12/31/23) (XBRL `AccountsPayableCurrent`). AP ($83.6M) currently exceeds AR ($79.9M), so the company is funded by its media vendors.

### 1e. Related parties: the controlling shareholder sells EVER its traffic

The 10-Q Q3-26 Note 10 and FY25 10-K Note 13 say: "related-party affiliates receive payments for providing website visitor referrals."

| Period | Related-party traffic expense | % of total advertising expense |
|---|---|---|
| FY2023 | $3.6M | 1.9% |
| FY2024 | $14.5M | 4.2% |
| FY2025 | $41.2M | 8.2% |
| 9M-2026 | $42.5M | 9.9% |
| Q3-2026 | **$17.7M** (+39% YoY vs advertising +25.6%) | **11.4%** (8.1% of revenue) |

**Who the counterparties are** (2026 DEF 14A, "Agreements with Entities Affiliated with Link Ventures LLLP"):
- **Cogo Labs, Inc.**, "a wholly owned subsidiary of Link Equity Partners, LLC, which is wholly owned by David Blundin" (EVER's chairman and co-founder).
- Affiliate Media Network, Reference Advisor, Cognius, Meta42, Nufit Media, Tenizen and Minerva Analytics, "each of which is a direct or indirect subsidiary of Link Ventures".
- EVER "paid an aggregate of approximately **$40.0 million in 2025** to Link Ventures and entities affiliated with Link Ventures".
- Blundin controls **57.1% of the vote** (DEF 14A ownership table, 2026-04-07).

**Why this matters to the bull thesis:**
1. **Price and VMM.** The controller sets both sides of a price that now covers about 11% of EVER's cost of goods sold. The company asserts the terms are "no less favorable … than … arms-length", but that is a management assertion (DEF 14A). A 10% overpayment on about $60M a year (the 9M-26 run-rate) equals about 0.7 pts of VMM.
2. **The trend is the problem.** Related-party traffic grew 11x in two years. EVER also bought $21.0M of stock from Link Ventures at $23.33 (2025-08-11, 10-Q Note 10). So the controlling shareholder is being paid by the company through both supply contracts and buybacks.
3. **Concentration.** If a regulator, auditor or activist forces this channel to be wound down, about 10% of traffic supply has to be replaced at market prices.

### 1f. Auditor, controls, going concern

- **Auditor:** PwC since 2014. FY25 audit fees were $1.47M (DEF 14A). There has been no auditor change (no 8-K Item 4.01 in the EDGAR index since 2020).
- **Restated ICFR conclusion.** On 2021-08-09 EVER filed a **10-K/A for FY2020** and a 10-Q/A (accn 0001193125-21-240620 / -240625). Management "identified material weaknesses in the Company's ICFR related to its information technology general controls for **revenue-related information systems**". It reversed its "effective" conclusion "following an internal inspection by PwC". PwC had originally signed a clean ICFR opinion. The financial statements were not restated.
- **Current status:** Disclosure controls were "effective" (10-Q Q3-26 Item 4), and PwC audited ICFR as effective at FY25. "material weakness" and "going concern" each return 0 hits in the Q3-26 10-Q.
- **Takeaway:** historical, remediated, but it sat in the same revenue-recognition area that is today's critical audit matter.

### 1g. Incentive goalposts

On 2026-11-02 the board amended the 2025 executive outperformance pRSUs to redefine Adjusted EBITDA "as a percentage of the Company's GAAP revenue" (10-Q Q3-26 Item 5). This came one day after management guided margins down for AI spend. Management is protecting its own payout from the 2027 margin reset it is asking shareholders to absorb.

---

## 2. Dilution & capital-structure traps

### 2a. Fully diluted share count, re-derived

| Component | Shares | Source |
|---|---|---|
| Class A outstanding | 31,914,485 | 10-Q Q3-26 cover, 2026-09-30 |
| Class B outstanding | 3,557,646 | same |
| **Basic** | **35,472,131** | |
| Options: 1,056,142 at 12/31/25 (WAEP $10.67, XBRL), less 191,935 exercised in 9M-26 (7,164 + 126,602 + 58,169, 10-Q equity statement) = 864,207. Implied WAEP of the remainder is $11.29 (9M proceeds $1.51M, XBRL `ProceedsFromStockOptionsExercised`). TSM at $29.57 | **+534,175** | derived; forfeitures UNVERIFIED (upper bound) |
| Service RSUs, unvested | +2,148,144 | 10-Q Note 7 |
| pRSUs at maximum (431,129 conditions met; 211,161 2H-26 target; 444,218 2027-29 targets) | +1,086,508 | 10-Q Note 7 |
| **Fully diluted** | **39.24M** | Bull: 39.38M (used the FY25 option count). Immaterial. |
| Warrants / converts / preferred | **None.** 10M preferred authorized, none issued. No 424B prospectus supplement in the EDGAR index since 2020. | 10-Q; submissions JSON |

### 2b. The dilution leak is SBC, and buybacks are spent to stand still

- **2026 equity grants:** 1,181,849 service RSUs at $15.93 plus 422,326 pRSUs at $20.79. That is **1.60M shares, 4.5% of basic shares in nine months**, granted near the cycle lows (10-Q Note 7).
- **Gross issuance in 9M-26:** 680,132 net RSU shares plus 191,935 option shares = **872k shares**. EVER retired 1,646,338 shares for **$29.0M** (XBRL `PaymentsForRepurchaseOfCommonStock`).
- **About 53% of the 2026 buyback simply absorbed SBC issuance.** The remaining unrecognized SBC is $33.7M over 2.6 years (10-Q Note 7).
- **Steady state:** holding the share count flat costs about 1.1-1.2M shares a year. That is about $35M a year at P0, and about $70M a year at $60.
- **Buybacks get more expensive in exactly the scenario the bull needs.** In a 5x run, offsetting SBC alone would cost $150M+ a year, unless grants shrink in share terms, which is the benign case.
- The 2025 program (fully used) retired 2,546,338 shares for $50.0M, an average of $19.65 (10-Q Note 6). A new $50M program started 2026-10-21. The credit agreement's Second Amendment permits **$75M of buybacks and $15M of investments** (8-K 2026-10-21, as summarized in the 10-Q).

### 2c. Shelf, ATM, converts, royalties: no trap

- A **$150M universal shelf** (S-3, filed 2024-02-27; effective 2024-05-06 per EDGAR `EFFECT`) has never been drawn: no 424B5 filings and no ATM. It expires about May-2027. Re-filing it would be a minor signal.
- No converts, warrants, royalty financings or preferred stock.

### 2d. Debt and covenants: no cliff, but a springing control

- The **$60M senior secured revolver** (Western Alliance; +$25M accordion) is **undrawn**. Availability ends **2028-08-01** (10-Q Note 5).
- **Covenant:** if the Adjusted Quick Ratio falls below **1.30x**, the lender can sweep cash receipts. The ratio is (cash at the lender + AR, excluding receivables >90 days or disputed) / current liabilities.
- **Today:** ($229.1M + $79.9M) / about $95M of current liabilities ≈ 3.2x, so not binding. In a 2023-style revenue collapse with buybacks continuing, it is still unlikely to bind.
- A **new subsidiary, Batnac, LLC**, was joined as co-borrower (First Amendment, 2026-08-03; 10-Q Exhibit 10.1). Its purpose is UNVERIFIED.

### 2e. Controller overhang and voting control: a ceiling on touch paths

- **Holdings and voting:** Blundin holds 3,157,501 Class A shares plus 3,556,462 Class B (98.7% of Class B), **57.1% of the vote** (DEF 14A).
- **He has been a seller:**
  - 13D/A (2025-03-25): sales under a 10b5-1 plan adopted 2024-06-14 (e.g., 2025-02-26, 8,321 shares at $26.83). Beneficial ownership was then 7,638,068 shares (21.4%).
  - 13D/A (2025-08-13): **900,000 shares sold to EVER at $23.33 ($21.0M)**, with a 180-day lock-up that expired about Feb-2026. Beneficial ownership fell to 6,713,963 (18.4%).
- **About 6.7M shares (≈19% of shares outstanding) can be sold into any rally.** Under the investors' rights agreement (DEF 14A), those holders can demand that EVER register their shares, so a secondary offering is a ready tool.
- **Other insiders** sold about **$6.4M over the last 12 months, with zero open-market purchases** (yfinance `insider_transactions`, SEC Form 4 feed; 40 Form 144s and 81 Form 4s since 2025-12-09, EDGAR index).
  - The CEO sold at $14.87-15.39 (2026-02-20) while the company was buying back stock at about $18.59.
  - The CFO sold 15,032 shares at $29.71 on 2026-12-04.
- **Takeover path:** dual-class control means any bid needs Blundin's consent. Since he monetizes through traffic contracts as well as equity, his incentive to sell the company is ambiguous.

---

## 3. Competitive & margin-compression risk

### 3a. The revenue base is a cyclical rebound, and the cycle is turning

- **Revenue path:** $418.5M (FY21), $404.1M (FY22), **$287.9M (FY23)**, $500.2M (FY24), $692.5M (FY25), then about $822M FY26E (9M $604.0M + Q4 guide midpoint $218M) (SEC annual XBRL; Ex-99.1). FY23 to FY26E is **2.85x**, and most of it tracks carriers going from underwriting losses back to profit.
- **Industry:** personal-auto combined ratios fell from 112% (2022) to 92% (2025) (BCG 2026, via search summary).
- **Progressive:**
  - Q3-26 combined ratio **88.7 vs a long-run target of 96**. Net premiums written grew only **+4%**. Policies in force grew 6% (Insurance Business, 2026-10-15).
  - Management called September "a softer month for personal auto policy growth, driven primarily by lower new direct applications". It will advertise "as long as that spend remains efficient" (Progressive Q3-26 call, via search summary; not verbatim-verified).
- **Industry forecast:** Triple-I/Milliman forecast **personal-auto net written premium −0.6% in 2026**, "the second-weakest growth in more than 15 years", with a 95.5 combined ratio (Insurance Business, 2026-10-15). The largest auto insurers had cut rates in 40 states by mid-July 2026 (Insurify/S&P data, via search summary).
- **Why this is bad for EVER:** shrinking premium plus rising combined ratios is the setup that precedes budget cuts. Carriers flush with margin spend on marketing now. They cut marketing first when the combined ratio approaches 100.
- **EVER's own guide already decelerates.** Q4-26 revenue growth is guided to **~12%** (from +25% in Q3), FY27 consensus is **+11.0%** (yfinance `revenue_estimate`), and Q1-27 consensus is +12.75%.

### 3b. Customer concentration: the 2023 crash was one customer

| Period | Largest customer share of revenue | Source |
|---|---|---|
| FY2022 | 21% (Progressive) | 10-Q Q1-23 risk factor |
| Q1-2023 | **34% (Progressive)**; State Farm 11% | 10-Q Q1-23 risk factor ("may decrease or cease doing business with us at any time with no notice") |
| FY2023 | 18% (unnamed) | FY25 10-K Note 2 |
| FY2024 / FY2025 | 39% / 38% (unnamed) | FY25 10-K |
| Q3-2026 | **34%**; second customer 11% | 10-Q Q3-26 Note 2 |

- **The 2023 collapse in numbers:** Q1-23 revenue was $109.2M, and Progressive at 34% was about $37M. FY23's largest customer was only 18% of $287.9M ≈ $52M. Whoever the FY23 top customer was, Progressive's FY23 spend was therefore ≤$52M, so its Q2-Q4 2023 spend was **at most ~$15M combined, versus ~$37M in Q1 alone**. Revenue fell from $109.2M (Q1-23) to $55.0M (Q3-23), with a Q3-23 operating margin of −53.5%.
- The identity of today's 34% customer is not disclosed (UNVERIFIED). Either way, one buyer controls a third of revenue on "short-term agreements".
- The FY25 10-K also notes that "one of our largest carrier customers discontinued payment of subsidies to us during 2023" (agent subsidies).

### 3c. Share loss to the closest peer, and margin pressure

**QuinStreet (QNST).**
- Auto-insurance revenue grew **+42% YoY** in the quarter to 2026-09-30, accelerating from −2%, +27% and +37% in the prior quarters. Total revenue was $416.7M (+46%). FY27 guide: $1.5-1.6B revenue and $155-165M adj. EBITDA (Zacks/Coverager/247wallst recaps).
- **EVER auto grew +20.8%** ($190.4M; Ex-99.1). In the same quarter, EVER grew at **half the rate** of its closest public comparable.

**MediaAlpha (MAX).**
- Q3-26 revenue $375.9M (+23%); adj. EBITDA $39.5M (+36%). Its platform "powered over $2.5 billion of annualized P&C advertising spend" (MAX 8-K, via search summary).
- It is the larger auction venue that carriers can use without EVER.

**VMM compression is structural, not one-off.**
- Annual VMM: 31.0% (FY24) to 27.7% (FY25), "primarily due to competitive pricing for advertising spend" (FY25 10-K per the bull; consistent with my XBRL VMM table).
- Q4-26 guide: VMD $57-60M on $213-223M revenue = **~26.8% VMM**. The CFO calls this "a reasonable proxy for next year as sort of a starting point" (Q3-26 call transcript, webull).
- Each 1 pt of VMM on FY27 consensus revenue of $913M is about $9M of EBITDA.

**Home & renters.** Growth was +70% in Q3-26, but only on $27.7M (12.7% of revenue). The CFO: "I would not put that into your model."

### 3d. AI disintermediation: the market has priced it as a threat three times this year

| Date | Event | EVER move | Source |
|---|---|---|---|
| 2026-02-11 | Insurify launches the first insurance app in OpenAI's ChatGPT directory | **−10.9%** intraday | StockStory/Barchart/Insurance Journal |
| 2026-09-22 | Meta's autonomous agent "Muse" adoption | **−15%** | StockStory via FinancialContent, 2026-09-23 |
| 2026-09-23 | Muse fears continue | **−8.2%** to $18.01 | same |

- **Competitors are ahead in agent channels.** Insurify's "AI Agent Gateway" lets agents including Meta's Muse, OpenAI and Anthropic-based assistants pull bindable quotes (insurify.com). MediaAlpha launched a carrier-approved ChatGPT app (Barchart, per the bull).
- **EVER is behind:** "We get **less than 1%** of our traffic from LLMs and even less from agentic shoppers" (CEO Mendal, Q3-26 call, webull transcript). Its app approvals at Meta, OpenAI and Anthropic are pending: "subject to the platforms' review and approval process".
- **Supply side:** EVER rents its demand from Google and Meta. The CEO conceded that "the segment of Google traffic that has been most impacted has been organic traffic". The FY25 10-K risk factors cite search-algorithm changes and third-party publisher supply.
- **The structural squeeze:**
  - If agents send shoppers directly to carriers' quote APIs, the click and lead arbitrage that produces EVER's 28% VMM shrinks.
  - If EVER tries to be the agent layer, it competes against Insurify, MediaAlpha, The Zebra, and carriers' own direct channels.
  - Either way, it is spending VMM to defend share.

### 3e. Regulatory overhang on lead generation

- The FTC took **$45M from MediaAlpha** in Aug-2025 (the combined action with Assurance IQ was $145M) over deceptive lead-generation practices (FTC; Covington InsidePrivacy).
- EVER's own record:
  - $8.2M of legal settlements in 2025 (XBRL).
  - 278 BBB complaints in 3 years and repeated-call complaints (bull, via search; UNVERIFIED by me).
  - A 2026 trademark suit over Google ad keywords (bull, via search).
- TCPA, CAN-SPAM and state privacy laws are standing 10-K risk factors.

---

## 4. Pre-mortem (written December 2031): "EVER closed at $7.40, down 75% from $29.57"

**2027: the margin reset becomes permanent.**
- Q4-26 printed in line, but the FY27 guide implied high-single-digit growth. Management called it "investment-year" VMM of about 26%.
- Luva and the LLM apps went live, but LLM traffic reached only about 3% of visits, monetized at commission rates below the paid-search arbitrage it replaced.
- Insurify and MediaAlpha had signed the large direct carriers into agent-native quoting first. EVER's adj. EBITDA margin settled at about 12-13%, not the 14% "starting point".
- The amended pRSUs still paid out because the metric had been redefined.

**2028: the carrier turn.**
- Personal-auto combined ratios crossed 100 on rate cuts taken in 2026-27 plus severity inflation, as S&P's 97-99 forecasts had foreshadowed.
- The largest customer, a third of revenue on short-term agreements, cut its marketplace budget by more than half in two quarters, exactly as Progressive had in Q2-Q3 2023.
- Revenue fell 27% to about $640M. VMM rose (as in 2023) but overhead did not shrink, so GAAP operating income went negative.
- Working capital reversed: AP to media vendors and to the chairman's affiliates had to be paid while AR shrank, and OCF was roughly zero for the year.

**2029: governance.**
- A short report and then an activist letter quantified about $60-70M a year of traffic bought from entities wholly owned by the chairman. At the same time, the company had bought $21M of his stock in 2025.
- The audit committee commissioned a review. The related-party arrangements were cut back, and about 8-10% of traffic supply had to be replaced at higher market CPCs.
- Credibility was gone. The multiple fell to the SelectQuote/LendingTree band of ~0.4-0.6x sales.

**2030-31: no exit.**
- Agents (Gemini, ChatGPT, Meta Muse) now quote through carrier APIs and two or three AI-native aggregators. EVER is one of several feeds, not the layer.
- Revenue recovered only to about $620M at a low-single-digit operating margin.
- About $250M of the cash went to buybacks at $25-40 to offset SBC and the controller's 10b5-1 sales. Another ~$100M went to AI tuck-ins (Batnac and successors) that were written down.
- Dual-class control blocked any premium takeover.
- **Ending value:** EV ≈ $175M (8x on ~$22M EBITDA, ~0.3x sales) plus ~$335M cash = ~$510M equity / ~41M shares ≈ **$12**. Applying a 2023-style trough multiple to the cash-burn year gives **$7-8**.

**Root causes, in order:**
1. A peak-cycle entry: the multiple looked low only because earnings were at the top.
2. One customer at a third of revenue.
3. The rented-traffic business model being disintermediated by agents.
4. A controller who was paid by the company on both sides.

---

## 5. Bull math audit

The bull's bridge is unusually honest: its own verdict is NO. But the base case (61.5% weight, 2.10x) is still too generous. Its errors and aggressive assumptions:

| # | Bull assumption | Problem | Correction |
|---|---|---|---|
| 1 | **Base exit 10x EV/GAAP EBITDA** ("EVER today 10.0x; peer midpoint") | Today's 10x is applied to near-peak earnings. The insurance lead-gen peer median is ~8.8x (MAX 9.2x, QNST 15.5x, TREE 7.3x, SLQT 8.4x; bull's yfinance table). QNST is the outlier. A controlled company with a related-party supply chain does not deserve a premium. | **9x** (−$4.3/share) |
| 2 | **Base revenue rises every year to $1,190M FY31 (7.7% CAGR) with no carrier down-cycle**, at 61.5% weight | The bull's own cited evidence argues for a turn by 2027-28: S&P GMI combined ratios of 97.1/98.9, personal-auto NWP −0.6% in 2026, Q4 growth guided to 12%. EVER has had a carrier-driven contraction in every cycle since its 2018 IPO (FY22 −3%, FY23 −29%). A zero-downturn path over five years is not the modal outcome. | **One mild pullback year (FY28 −8%)**: 900 / 830 / 900 / 990 / **1,070** (−$4.4/share) |
| 3 | **Base GAAP op margin 11.0% rising to 13.5%** | Best full year is 8.4% (FY25); TTM is 11.2%. Management is guiding VMM down to ~26.8% ("proxy for next year") and adj. EBITDA margin to ~14%, which implies GAAP EBIT of ~10.7% after SBC (2.8%) and D&A (0.5%). The AI build is continuing, not ending. | **10.5 / 8.0 / 10.5 / 11.5 / 12.0%** (−$5.5/share) |
| 4 | **Starting cash $254M** (Q4 FCF $25M estimate); **cash accumulates to $710M and is credited at 100%** (30% of Y5 equity) | Q4 FCF is UNVERIFIED. Cash at a controlled company with $15M of permitted investments, a new co-borrower subsidiary (Batnac) and an AI-M&A agenda should not be valued at par. Credit terms already allow $75M of buybacks. | Start at $250M; **$10M a year of AI investments or M&A**; buybacks $35M a year (−$1.3/share). At an 80% cash credit, a further −$2.9/share. |
| 5 | **Shares −0.5% a year in the base** | 2026 grants were 4.5% of basic shares in nine months, and 53% of 2026 buybacks only absorbed issuance. Buybacks cost more as the price rises. | **−0.3% a year** |
| 6 | **FCF = NI + SBC + D&A − capex, working capital neutral** | In growth, AP (now > AR) funds the business. In the down-year that the base should include, working capital is a cash outflow; 2023 AP fell 44%. Q3-26 OCF included a $6.5M related-party payable build. | Captured qualitatively; no extra haircut taken |
| 7 | **10x-bull at 1.5% probability: 24% CAGR for five years, no cycle, 21% op margin, 20x EBITDA** | Each leg is unprecedented: EVER has never had five straight growth years, its best margin is 8.4%, and no peer trades at 20x. At a QNST-like 15x, the same fundamentals give 7.9x, not 10x. | **P(10x-bull) ≈ 0.5%** |
| 8 | **P5 chain ×1.1 for "AI optionality"** | The market has sold EVER off on three separate AI-agent events in 2026 (−10.9%, −15%, −8.2%). LLM traffic is <1%, and competitors launched first. That is net negative. | **×0.8** |
| 9 | **No governance or related-party factor in the P5 chain** | 57.1% controller vote; $41.2M FY25 related-party traffic (11.4% of Q3-26 advertising); $21M sale of stock to the company; 2020 ICFR material weakness in revenue systems. | **×0.8** |
| 10 | Stage-1 screening ceiling of **9.14x** (25% target op margin, 25x EV/EBIT; shortlist.json) | No support whatsoever. Peak op margin is 8.4% (annual) / 12.3% (quarterly). | Disregard |

**Corrected bridge** (model `/tmp/claude-0/s/834364320345/scratchpad/EVER/py/bridge_bear.py`, run 2026-12-09). Inputs as above; tax 24%, interest 2.5% of opening cash, D&A 0.5%, SBC 2.8%, capex 0.8% (the bull's conventions).

| Step | FY31 revenue | Op margin | EBITDA | Multiple | Net cash | Price | x P0 ($29.57) |
|---|---|---|---|---|---|---|---|
| Bull base replicated | 1,190 | 13.5% | 167 | 10x | 714 | $62.18 | 2.10x |
| (1) 9x exit | 1,190 | 13.5% | 167 | 9x | 714 | $57.83 | 1.96x |
| (2) + FY28 pullback | 1,070 | 13.5% | 150 | 9x | 649 | $52.19 | 1.76x |
| (3) + realistic margin path | 1,070 | 12.0% | 134 | 9x | 584 | $46.72 | 1.58x |
| **(4) + cash/M&A/shares = CORRECTED BASE** | **1,070** | **12.0%** | **134** | **9x** | **554** | **$45.46** | **1.54x** |
| Sensitivity: 7x / 11x exit | | | | | | $38.54 / $52.38 | 1.30x / 1.77x |
| Upside base (no cycle, ~10% CAGR, 14% op margin, 10x) | 1,340 | 14.0% | 194 | 10x | 749 | $69.65 | 2.36x |
| Bear (FY28 −27%, a 2023 replica; 7x) | 820 | 7.0% | 62 | 7x | 373 | $19.98 | 0.68x |
| Deep bear (pre-mortem path) | 620 | 3.0% | 22 | 8x | 336 | $12.35 | 0.42x |

**What 5x at Y5 actually needs** (with ~$600M net cash and 38.7M shares):
- At 15x EBITDA: ~$341M of EBITDA, e.g. $1.85B revenue at 18% op margin (**18% CAGR for five years with no cycle, plus 2x the best-ever margin**).
- At 10x: $2.4B at 21% (24% CAGR).
- No combination within EVER's demonstrated range (peak op margin 12.3% quarterly; peer multiples 7-15x) gets there.

**Corrected scenario weights:** Bear 0.35 (0.42-0.68x) / Base 0.55 (1.54x) / Upside 0.095 (2.36x) / 10x-bull 0.005.
- Expected Y5 multiple ≈ 0.35×0.6 + 0.55×1.54 + 0.095×2.36 + 0.005×10 = **~1.33x**. The bull had ~1.8x.
- **Corrected base-case Y5 multiple of P0: 1.54x** (bull: 2.10x).

---

## 6. Verdict: **KILL** (as a 5-10x candidate)

**This is not a fraud short.** Revenue recognition, DSO, capitalization and the balance sheet are clean, and the company is net cash with an undrawn revolver. It may well return 1.3-1.8x. But it fails the mandate decisively:

1. **The math does not close.** 5x needs about $5.8B of equity: roughly 18-24% revenue CAGR for five years with no carrier pullback, a GAAP margin about 2x its best year, and a multiple no peer earns. The bull's own 10x case needs 20x EBITDA.
2. **Peak-cycle entry.**
   - Progressive's combined ratio of 88.7 vs a 96 target means its marketing budgets are at their most generous; there is only downside from here.
   - Personal-auto premium is shrinking in 2026, and EVER's growth is guided down from 25% to about 12%.
   - Its single largest customer (34%) behaved like this in 2023: about $37M in Q1-23, then at most ~$15M across the next three quarters.
3. **Losing the competitive race in both old and new channels.** QNST's auto growth is 2x EVER's. Insurify and MediaAlpha were first into agent channels. EVER's LLM traffic is <1%, and AI-agent news has knocked 10-15% off the stock three times this year.
4. **Governance discount, not premium.**
   - The chairman controls 57.1% of the vote and sells EVER about 10% of its traffic through wholly owned companies ($40.0M paid in 2025).
   - He sold $21M of stock to the company, and other insiders sold about $6.4M in 12 months with zero buys.
   - Incentive metrics were redefined the day margins were guided down, and there is a past revenue-system ICFR material weakness.
5. **Own-history base rate.** Across 24 monthly 60-month windows that started at ≥$20, the best 5-year max was **3.13x** and the median terminal multiple was **0.61x**. 5x from here is $147.85, **2.3x the all-time high** ($63.44 monthly high, Jul-2020).

The P5_touch of 1.5% is about 33x below the CIO bar of 50%. Not even Watchlist: no plausible catalyst in the next 2-4 quarters changes the 5x arithmetic.

---

## 7. Three falsifiable kill criteria (next 2-4 quarters)

These are written as tests the bull thesis must pass. Failing **any one** confirms the thesis is dead (it is already dead on valuation math; these would also kill the 2x base case).

| # | KPI | Threshold (thesis dead if) | Window | Source to check |
|---|---|---|---|---|
| 1 | **Revenue growth (carrier budget turn)** | Q1-27 revenue **< $206M (< +8% YoY vs $190.85M)**, against consensus $215.2M. **Or** any non-Q4 quarter with sequential revenue decline **> 5%**. **Or** FY27 guidance below +8%. | Q4-26 print (~late Feb-2027) and Q1-27 print (~early May-2027) | 8-K Ex-99.1; XBRL `RevenueFromContractWithCustomerExcludingAssessedTax` |
| 2 | **Margin (AI spend becomes a permanent VMM tax)** | VMM **< 26.0% in any two quarters of Q1-Q3 2027**, **or** adj. EBITDA margin **< 12.5%** in Q1-27 or Q2-27. The Q4-26 guide implies ~26.8% VMM and ~14.0% adj. EBITDA margin. | Q1-Q3 2027 | Ex-99.1 VMD and adj. EBITDA; XBRL `AdvertisingExpense` |
| 3 | **Concentration / related-party drift** | Largest-customer share of quarterly revenue **falls ≥ 8 pts YoY** (e.g. < 26% vs 34% in Q3-26) while total growth is < 10%: the 2023 Progressive pattern. **Or** related-party traffic expense **> 15% of advertising expense**, or related-party payables **> $15M**, in any 10-Q. | Next 2-4 10-Qs (Q4-26 10-K, Q1-27, Q2-27, Q3-27) | 10-Q Note 2 (concentration); Note 10 (related parties) |

---

## 8. Adjusted probabilities

### Anchor (05_calibration/base_rates.json, $150M-$5B start caps, 7 windows 2011-2021)

- P(touch ≥5x within 60 months): median **5.8%** (range 2.8-7.9%). The task-stated typical value is ~6%.
- P(touch ≥10x): median **1.0%** (range 0.5-2.4%).
- P(terminal ≥5x): median **2.6%** (range 0.9-5.9%).
- Median terminal multiple: 1.24x.

### P5_touch (≥ $147.85 at any time 2026-12-09 → 2031-12-09, or a deal at ≥ $147.85)

| Step | Factor | Running | Evidence |
|---|---|---|---|
| Base rate | | **6.0%** | base_rates.json, typical |
| Survivorship (sample is survivors only) | ×0.8 | 4.8% | base_rates.json note |
| Volatility above the typical small cap | ×1.2 | 5.76% | IBKR 30-day historical vol 68.5%, IV 59.5%; 1-year realized 77% (yfinance daily) |
| Peak-cycle starting point | ×0.6 | 3.46% | Progressive combined ratio 88.7 vs 96 target; personal-auto NWP −0.6% in 2026 (Triple-I/Milliman); Q4-26 growth guided ~12%; FY27 consensus +11%; largest customer 34% (2023: Progressive went from ~$37M in Q1-23 to ≤~$5M per quarter in Q2-Q4) |
| Own price history | ×0.7 | 2.42% | 24 windows starting ≥$20: best 5-year max 3.13x, median terminal 0.61x; no window starting ≥$13 ever touched 5x (best 4.88x); target = 2.3x the all-time high |
| AI disintermediation (net negative, not optionality) | ×0.8 | 1.94% | −10.9% (2026-02-11), −15% (2026-09-22), −8.2% (2026-09-23); LLM traffic <1%; Insurify and MAX first into agent channels |
| Controlled company + related-party supply + controller selling | ×0.8 | **1.55%** | 57.1% controller vote; $41.2M FY25 related-party traffic (11.4% of Q3-26 advertising); $21M sale to the company; dual class blocks a premium deal |
| **P5_touch** | | **≈ 1.5%** | |

**Cross-checks:**
- **GBM with zero expected price return** (log drift −σ²/2), computed: σ=50% gives 6.1%; σ=60% gives 9.0%; σ=68% gives 11.1%. GBM ignores that EVER's revenue mean-reverts with the carrier cycle and that the controller supplies stock into rallies, so it is an upper bound, not an estimate.
- **Scenario consistency.** Touch paths are the 10x-bull (0.5%; it crosses 5x by about FY29) plus a 2020-style sentiment spike to ~5x EV/sales on ~$1.1B revenue (~1%). EVER traded near ~5x TTM sales at its mid-2020 peak (bull's approximation). Total ~1.5%. ✓

### P5_terminal (split-adjusted, dividends reinvested, ≥ $147.85 on 2031-12-09)

- 2.6% (base median) × the same name-specific net factor (1.55/6.0 = 0.26) = 0.67%.
- **Cap:** only the 10x-bull scenario ends ≥5x at Y5; Upside ends at 2.36x and Base at 1.54x. So P5_terminal ≤ P(10x-bull) = 0.5%.
- EVER's own terminal ≥5x frequency is 0% across 43 windows; 2020-22 fully round-tripped ($63.44 monthly high in Jul-2020 to a $5.54 close in 2022).
- **P5_terminal = 0.5%.** ✓ (≤ P5_touch)

### P10_touch (≥ $295.70; about $11.6B of FD equity)

- 1.0% (base median) × 0.26 = 0.27%. The 10x-bull scenario (0.5%) reaches 10x only at the very end of the window, so about half of it touches.
- **P10_touch = 0.3%.** ✓ (≤ P5_touch)

| | Bull | **Red-team** |
|---|---|---|
| Base Y5 multiple | 2.10x | **1.54x** |
| Expected Y5 multiple | ~1.8x | **~1.33x** |
| P(10x-bull) | 1.5% | **0.5%** |
| P5_touch | 2.5% | **1.5%** |
| P5_terminal | 1.0% | **0.5%** |
| P10_touch | 0.6% | **0.3%** |
| CIO bar (P5_touch > 50%) | FAIL | **FAIL (~33x short)** |

---

## Data gaps & UNVERIFIED items

- **Identity of the 34% / 11% customers (2024-26):** not named since 2023. Progressive and State Farm are named only through the Q1-23 10-Q.
- **Option forfeitures in 2026:** not disclosed in the 10-Q. The FD count uses an upper bound (864,207 remaining options).
- **Q4-26 FCF and Dec-26 cash** (~$250M) are estimates.
- **Terms of the related-party traffic contracts** (CPC or CPA rates, quality metrics) are not disclosed. The "arms-length" claim is management's.
- **Batnac, LLC purpose:** UNVERIFIED.
- **Reason intangibles went to $0 in Q2-25:** UNVERIFIED (immaterial, ~$3M).
- **Third-party summaries:**
  - Progressive Q3-26 call quotes ("softer month", "as long as that spend remains efficient") come from search summaries, not the verbatim transcript.
  - EVER call quotes come from a webull-hosted transcript (third party).
  - QNST, MAX, Insurify, BCG and Triple-I figures come from press recaps or search summaries of those sources, not filings fetched in this task (except the MAX and QNST figures cited via their own releases in recaps).
- **Consumer complaint counts and the trademark suit:** taken from the bull dossier, not re-verified.

## Sources (all fetched 2026-12-09)

**SEC EDGAR (CIK 1640428):**
- XBRL companyfacts: https://data.sec.gov/api/xbrl/companyfacts/CIK0001640428.json. Concepts used: AR, AP, AccruedAdvertising, AdvertisingExpense, AllocatedShareBasedCompensationExpense, IncomeTaxExpenseBenefit, DeferredIncomeTaxExpenseBenefit, DeferredIncomeTaxAssetsNet, IncreaseDecreaseIn*, PaymentsForRepurchaseOfCommonStock, ProceedsFromStockOptionsExercised, RestructuringCharges, LitigationSettlementExpense, CapitalizedComputerSoftware*, IntangibleAssetsNetExcludingGoodwill, AllowanceForDoubtfulAccountsReceivable, options outstanding/WAEP, unrecognized SBC.
- Submissions: https://data.sec.gov/submissions/CIK0001640428.json (form counts; S-3 / EFFECT / 13D/A / 10-K/A dates).
- 10-Q Q3-26, accn 0001193125-26-445464: https://www.sec.gov/Archives/edgar/data/1640428/000119312526445464/ever-20260930.htm. Cover shares; Notes 2, 5, 6, 7, 8, 10, 12, 14; Item 4; Item 5; exhibits.
- Q3-26 8-K Ex-99.1, accn 0001193125-26-443633: https://www.sec.gov/Archives/edgar/data/1640428/000119312526443633/ever-ex99_1.htm. Vertical revenue, VMD, adj. EBITDA (9M-26 / 9M-25).
- 10-K FY2025, accn 0001193125-26-066957: https://www.sec.gov/Archives/edgar/data/1640428/000119312526066957/ever-20251231.htm. CAM, PwC tenure, Note 13 related parties, concentration, balance sheet, risk factors.
- DEF 14A 2026, accn 0001193125-26-173669: https://www.sec.gov/Archives/edgar/data/1640428/000119312526173669/d60575ddef14a.htm. Link Ventures / Cogo Labs agreements, $40.0M paid in 2025, ownership table (57.1% vote), audit fees.
- 10-K/A FY2020, accn 0001193125-21-240620: https://www.sec.gov/Archives/edgar/data/1640428/000119312521240620/d207580d10ka.htm (material weakness, revenue-system ITGCs).
- S-3 (2024-02-27), accn 0001193125-24-047994: https://www.sec.gov/Archives/edgar/data/1640428/000119312524047994/d770739ds3.htm ($150M universal shelf).
- 10-Q Q1-23, accn 0000950170-23-019073: https://www.sec.gov/Archives/edgar/data/1640428/000095017023019073/ever-20230331.htm (Progressive 34%, State Farm 11%).
- Schedule 13D/A, 2025-03-25 (accn 0000950170-25-044657) and 2025-08-13 (accn 0001193125-25-180044) (Blundin 10b5-1 sales; $21.0M repurchase; lock-up).

**Market data:**
- IBKR `get_price_snapshot` conid 324062315 (last, bid_ask, top_status, misc_statistics, historical_vol, implied_vol_underlying), 2026-12-09 20:59:50 UTC.
- yfinance 1.8: EVER info (short interest 6.20M = 25.2% of float as of 2026-11-13; targets $30-35, mean $32.33); revenue_estimate, earnings_estimate, eps_trend; insider_transactions; monthly and daily prices since IPO (own-history windows, realized vol); splits (none).
- `05_calibration/base_rates.json`; Stage-1 files `01_screen/shortlist.json`, `01_screen/data/shortlist_enriched/EVER.json`, `EVER_press_release_scan.json`, `01_screen/data/triage/web_notes.json`, `01_screen/screen_report.md`.

**Web:**
- EVER Q3-26 call transcript: https://www.webull.com/news/15857967517375488
- Progressive Q3-26: https://www.insurancebusinessmag.com/us/news/breaking-news/progressives-q3-profit-slips-3-despite-better-underwriting-margin-593580.aspx ; https://www.nasdaq.com/articles/progressive-q3-earnings-call-highlights (via search summary; the page returned 503 on fetch)
- Triple-I/Milliman personal auto: https://www.insurancebusinessmag.com/us/news/breaking-news/pandc-industry-on-track-for-94-combined-ratio-in-2026-triplei-and-milliman-593744.aspx
- Rate cuts: https://insurify.com/homeowners-insurance/news/insurers-cut-rates ; BCG: https://www.bcg.com/publications/2026/soft-rates-and-big-risks-reshape-the-us-p-and-c-market
- QuinStreet FQ1-27: https://coverager.com/quinstreet-auto-insurance-revenue-grows-42/ ; https://www.zacks.com/stock/news/3026489/qnst-q1-earnings-call-highlights-higher-outlook-and-ai-strategy ; https://247wallst.com/cards/quinstreet-q1-2027-earnings-qnst-01m6m76qc0x0sg3gm5dcay0nnp
- MediaAlpha Q3-26: https://www.sec.gov/Archives/edgar/data/0001818383/000181838326000263/maxq32026-earningsreleasex.htm ; https://stockstory.org/us/stocks/nyse/max/news/earnings/mediaalpha-nysemax-beats-expectations-in-strong-q3-2026-stock-jumps-18percent
- MediaAlpha FTC settlement: https://www.insideprivacy.com/advertising-marketing/ftc-takes-aim-at-online-lead-generator/ ; https://search.ftc.gov/legal-library/browse/cases-proceedings/mediaalpha
- AI sell-offs:
  - https://finviz.com/news/307890/why-everquote-ever-stock-is-down-today (2026-02-11)
  - https://www.insurancejournal.com/news/national/2026/02/10/857525.htm
  - https://www.financialcontent.com/article/stockstory-2026-9-23-etsy-cargurus-carscom-and-everquote-shares-are-falling-what-you-need-to-know (2026-09-22/23)
- Insurify agent channels: https://insurify.com/ai-agents/ ; https://insurify.com/press/news/insurify-chatgpt-app/
