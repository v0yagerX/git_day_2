# GCO: Stage-3 Short-Seller Red-Team (Genesco Inc.)

**Mandate:** destroy the bull thesis. I re-pulled the bull dossier's numbers from primary sources and did not take them on trust. Sources were SEC EDGAR (XBRL companyfacts, 10-K, 10-Q, 8-Ks, S-8), IBKR and yfinance.

## Header

| Field | Value |
|---|---|
| Ticker / CIK | GCO (NYSE), IBKR conid 7490; CIK 18498; fiscal year ends on the Saturday nearest Jan-31 |
| **P0** | **$27.25**. Source: IBKR `get_price_snapshot` last (SMART, status REALTIME), ts 1796849990 = **2026-12-09 20:59:50 UTC**. Prior close $26.91. Bid/ask $26.61/$32.00, which is wide and was taken at the close. Cross-check: yfinance currentPrice $27.16 (2026-12-09), a 0.3% difference. |
| 5x / 10x price | **$136.25 / $272.50**. That is **$1.47B / $2.94B** of market cap on ~10.78M basic shares (re-derived in §2). |
| Market context | IBKR misc_statistics (2026-12-09): 52w high $43.53, 52w low $21.94, 13w high $39.91. yfinance: all-time monthly high $89.58 (Aug-2014, Lids era, 24.0M shares). |
| Bull summary under audit | P0 $26.98. Base 0.58 / Y5 $55.23 (2.05x). Bull 0.07 / Y5 $174.02 (6.45x). P5_touch 3.5%. |
| **Red-team verdict** | **KILL** for the 5-10x mandate. Corrected Base Y5 = **1.6x P0** (range 1.4-1.9x). **P5_touch 2.3%, P5_terminal 0.9%, P10_touch 0.2%.** |

**Bottom line.** Genesco is not a fraud and is not a balance-sheet blow-up. It is a thin-margin, lease-heavy reseller of other companies' sneakers whose 5x arithmetic is broken by four things:

1. **The 5x price needs a market cap of $1.47B.** That is **1.32x the highest market cap GCO reached after selling Lids** ($1.11B: $73.72 2021 high x 15.11M shares, yfinance + SEC dei cover count), and that peak came at stimulus-era margins of 6.4%.
2. **The "buyback compounding" story has stalled.**
   - H1 FY27 restricted-stock issuance was **445K shares, about 4% of the company**. Source: 10-Q Q2 FY27 equity rollforward.
   - The $12.2M Q3 buyback (at ~$34.70, now 21% underwater, funded on the revolver) only offset that issuance.
   - Diluted WASO was 10.836M in FY25 and 10.808M in Q3 FY27, i.e. roughly flat for two years.
3. **Normalized free cash flow is a fraction of the headline.**
   - FY26 operating cash flow included a **$58.7M income-tax refund** (XBRL `ProceedsFromIncomeTaxRefunds`). FY26 FCF ex-refund was **$25.0M**, not $83.7M.
   - FY27 includes $35.9M of tariff-refund and litigation cash.
4. **The direct competitor is recovering on someone else's balance sheet.**
   - Dick's reports **U.S. Foot Locker banner comps "up over 4%"** in the quarter in which Journeys printed +1%.
   - Dick's is absorbing a **$40.9M quarterly Foot Locker operating loss** to fund the turnaround (DKS 8-K Ex-99.1, 2026-11-24).

The bull analyst already says "no" (P5_touch 3.5%). The red-team finding is that **even the bull's ~2x base case is too generous** and the probabilities are still too high.

---

## 1. Accounting & quality of earnings

Pulled from:
- 8-K Q3 FY27 Ex-99.1 (acc. 0001193125-26-485933, 2026-12-03)
- 8-K Q4 FY26 Ex-99.1 (acc. 0001193125-26-094963)
- 10-Q Q2 FY27 (acc. 0001193125-26-387556)
- 10-K FY26 (acc. 0001193125-26-123492)
- SEC XBRL companyfacts CIK0000018498 (fetched 2026-12-09)

### 1a. GAAP is flattered by one-offs, and the adjusted EPS "beat" is mostly tax

| Item ($M) | Value | Source |
|---|---|---|
| 9M FY27 GAAP operating income | +3.7 | Ex-99.1 |
| of which IEEPA tariff refunds booked as a COGS reduction | +21.3 (plus +0.7 interest income) | Ex-99.1 fn (1), (4); 10-Q Note 7 ($21.8M cash received in Q2) |
| of which Visa/Mastercard interchange litigation gain | +13.4 | Ex-99.1 fn (3) |
| of which proxy contest, store restructuring, IT transformation, legal, severance | -7.0, -3.1, -3.2, -1.0, -0.6 | Ex-99.1 fn (2), (3) |
| **9M FY27 adjusted operating income** | **-16.2** (vs -29.3 in 9M FY26) | Ex-99.1 Sched. B |
| TTM GAAP op. income vs TTM adjusted | 55.0 vs 39.7 (GAAP is **above** adjusted by $15.3M) | XBRL + Sched. B (Q4 FY26 adj. $55.9M; FY26 adj. $26.6M) |
| FY26 / FY25 adjusted op. income | **$26.6M (1.1%) / $18.9M (0.8%)** | Q4 FY26 Ex-99.1 Sched. B |
| FY27 guide, adjusted op. income | midpoint of $34-40M (~1.6%) | Q3 FY27 Ex-99.1 |

**Tax-driven EPS.**
- Q3 FY27 adjusted EPS was $1.31 against $0.79 a year earlier. It used an **adjusted tax rate of 6.5%**, versus 28.9% a year earlier. The company attributes this to "the valuation allowance in certain jurisdictions combined with ... OBBBA" (Ex-99.1).
- At last year's 28.9% rate, Q3 adjusted EPS would have been about **$1.00**: adjusted pretax ≈ $14.186M / 0.935 = $15.17M; x 0.711 / 10.808M shares.
- So roughly **60% of the headline YoY EPS gain is tax**, not operations.
- Adjusted operating income rose only $3.1M ($16.0M vs $12.9M). Most of that came from Corporate (-$6.3M vs -$8.3M adjusted) and Johnston & Murphy.
- **Journeys' Q3 operating income actually fell**, to $19.75M from $20.57M (5.3% vs 5.5% margin) (Ex-99.1 segment table).

**Valuation allowance.**
- GCO booked a **$26.2M U.S. deferred-tax valuation allowance in FY25** (10-K FY26 MD&A). XBRL `DeferredIncomeTaxAssetsNet` collapsed from $25.3M (Aug-2024) to $0.2M.
- A valuation allowance is an accounting admission of cumulative U.S. losses and uncertain future taxable income.
- The low quarterly adjusted tax rates are a by-product of that allowance, not an earnings driver.

### 1b. "One-time" charges recur every year, and the exclusions are asymmetric

- **Excluded charges by year (Sched. B):** FY25 $5.0M; FY26 $9.3M; 9M FY27 about $14.9M (before netting the $13.4M interchange gain).
  - The items are store restructuring (FY26 $3.9M and FY27 $3.1M), severance, impairments, and now IT transformation and proxy costs.
- **The cost-program contradiction.**
  - Management says the $40-50M cost program is "in connection with its IT Transformation" (Q3 Ex-99.1).
  - Yet **IT-transformation costs ($2.6M in S&A plus $0.65M in other) are excluded from adjusted results**, while the savings flow into adjusted results.
  - Pay-for-savings being excluded while the savings count is an aggressive, though common, adjustment.
- **Adjusted EBITDA does not add back SBC.** It is adjusted op. income plus D&A, so SBC is not double-counted. That is a point in the company's favour.

### 1c. Working capital: receivables are clean; inventory is not

| Metric | Q3 FY27 (2026-10-31) | Q3 FY26 (2025-11-01) | Source / derivation |
|---|---|---|---|
| Accounts receivable | $49.0M | $55.8M | Ex-99.1 balance sheet |
| DSO (TTM revenue) | **7.4 days** | 8.6 days | derived; benign, no channel stuffing (retail model) |
| Inventory | **$595.2M (+6.7%)** | $558.1M | Ex-99.1; sales -3.0% in the quarter |
| DIO (TTM COGS) | **172 days** | 160 days | derived from XBRL GrossProfit + Ex-99.1 |
| Accounts payable | $210.0M (flat) | $212.7M | Ex-99.1 |
| AP / inventory | **35.3%** | 38.1% | derived: the build is financed by the revolver, not by vendors |

- **The inventory is the critical audit matter.** Deloitte's FY26 CAM is "the inventory markdown allowance for the Journeys Group", which requires "a high degree of auditor judgment" (10-K FY26, auditor's report). The +7% inventory build ahead of a guided-down Q4 sits exactly in the area the auditor flags as most judgmental.
- **Management's own wording** (Q3 FY27 Ex-99.1):
  - "October slowed meaningfully".
  - "The fourth quarter started slowly".
  - A "more conservative outlook for the fourth quarter ... given the trends in November and tougher comparisons in December and January, especially for Journeys".

### 1d. Free cash flow: the headline is inflated by tax refunds and one-offs

| Fiscal year | OCF ($M) | Capex ($M) | FCF ($M) | Non-recurring cash inside OCF | FCF ex one-offs |
|---|---|---|---|---|---|
| FY24 (to 2024-02-03) | 94.8 | 60.3 | 34.5 | none identified | **34.5** |
| FY25 (to 2025-02-01) | 87.9 | 41.1 | 46.8 | none identified | **46.8** |
| FY26 (to 2026-01-31) | 145.8 | 62.1 | 83.7 | **$58.7M income-tax refund** (XBRL `ProceedsFromIncomeTaxRefunds`; `IncomeTaxesPaidNet` -$58.7M) | **25.0** |
| H1 FY27 | -26.4 | 31.7 | -58.1 | $21.8M tariff refund + $0.7M interest; $13.4M interchange (XBRL `ProceedsFromLegalSettlements`) | -94.0 (seasonal) |
| Q3 FY27 | n/a (10-Q not filed) | 23 | ≈ **-75** (derived: net debt +$87.2M in Q3, less $12.2M buybacks) | none | ≈ -75 vs -31.5 in Q3 FY26 |

Source: XBRL `NetCashProvidedByUsedInOperatingActivities`, `PaymentsToAcquirePropertyPlantAndEquipment`; Q3 capex from Ex-99.1.

- **Normalized FCF is about $25-47M a year**, roughly 1-2% of sales, and very lumpy.
- The bull dossier cites "FY26: $83.7M" without removing the $58.7M tax refund. It does correctly strip the tariff and interchange items from its TTM figure.
- FY27 FCF will again be flattered by $35.9M of non-recurring cash.

### 1e. Capitalized and fixed costs creeping up

**Leases are being extended, not shrunk.**
- New right-of-use assets obtained (XBRL `RightOfUseAssetObtainedInExchangeForOperatingLeaseLiability`):

| Fiscal year | New ROU assets ($M) |
|---|---|
| FY22 | 80.4 |
| FY23 | 93.1 |
| FY24 | 128.0 |
| FY25 | 156.5 |
| FY26 | **196.7** |

- Operating lease liabilities are **$623.1M at Q3 FY27**, +$99M YoY, while the store count **fell 5%** (Ex-99.1).
- Lease payments due after year five rose from $102.4M (FY24) to **$164.1M** (FY26) (XBRL maturity table).
- Total lease cost was **$184.6M in FY26, +9.2% YoY**, against revenue +4.8% (XBRL `LeaseCost`).
- The 4.0 remodel program locks in roughly 10-year occupancy at the top of a fashion cycle.

**Advertising.**
- Advertising rose from $106.4M (FY22) to **$141.5M (FY26), +33%**, on revenue that was flat ($2,422M to $2,436M) (XBRL `AdvertisingExpense`).
- This is the cost of holding share in a channel where brands sell direct.

**Software.**
- Capitalized internal-use software (gross) went from $100.7M to $107.1M to $117.4M (FY24 to FY26; XBRL `CapitalizedComputerSoftwareGross`), amortized over about 5 years.
- The amounts are modest and run through capex, so this is not a red flag in itself.

### 1f. Governance, control environment and turnover (a pattern)

| Date | Event | Source |
|---|---|---|
| 2025-04-30 | **Auditor change: Ernst & Young dismissed, Deloitte appointed** for FY26. No disagreements or reportable events. FY26 is Deloitte's first audit. | 8-K Item 4.01 (acc. 0000950170-25-064430), 8-K/A (acc. 0000950170-25-072567) |
| 2026-01-27 | CFO C. Harris resigns (effective 2026-03-06) "to pursue opportunities outside the retail industry". | 8-K 5.02 (acc. 0001193125-26-029634) |
| 2026-03-26 | The **CEO, who is also Board Chair, becomes interim CFO *and* principal accounting officer**. | 8-K 5.02 (acc. 0001193125-26-128945) |
| 2026-04-07 | The EVA bonus plan (which carries a capital charge) is **replaced by a discretionary STIP**. It covers financial and "strategic" goals with a payout up to 3x target. | 8-K 1.01/5.02 (acc. 0001193125-26-147591) |
| 2026-04-30 | New Chief Accounting Officer (internal controller). | 8-K 5.02 (acc. 0001193125-26-206565) |
| 2026-08-03 | New CFO J. Collins, who was CFO of America's Car-Mart only since May-2025. | 8-K 5.02 (acc. 0001193125-26-286803) |
| 2026-10-31 | Chief Strategy & Digital Officer retires. | bull dossier, 8-K 5.02 (acc. 0001193125-26-336643; not re-read) |

**What was clean:**
- FY26 ICFR was assessed effective by management and Deloitte (10-K Item 9A).
- No going-concern or material-weakness language was found (10-K text search).
- No Item 404(a) related-party transactions were disclosed for the new officers.
- Legacy environmental accrual of $1.9M (XBRL), immaterial.

**What is a flag:** a new auditor, three different principal financial officers within six months, and an incentive plan moved from EVA to discretion, all in the year the company is asking investors to trust adjusted numbers.

---

## 2. Dilution & capital-structure traps

### 2a. Fully diluted share count, re-derived

| Component | Shares | Source |
|---|---|---|
| Common outstanding, 2026-08-01 | 11,117.5K = 11,606K issued - 488.5K treasury | 10-Q equity rollforward; XBRL `TreasuryStockShares` |
| Cover count, 2026-08-28 | 10,820,152 | 10-Q cover (dei) |
| Q3 FY27 buyback | 351,583 shares, $12.2M. 317,503 were bought by 2026-09-09 at $34.65 (10-Q Note 6). About 297K were already done by the 08-28 cover date (11,117.5K - 10,820.2K). | Ex-99.1; 10-Q |
| **Estimated common at 2026-10-31** (includes unvested RSAs) | **≈10.78M** | derived (Q3 10-Q not yet filed: UNVERIFIED) |
| PSUs (0-200% of target) | 309,417 at target (FY26 10-K Note 14). FY27 grants are UNVERIFIED. | 10-K |
| Employees' Subordinated Convertible Preferred (1:1) | 28,495 | 8-K 5.07 (acc. 0001193125-26-312503) |
| Options, warrants, convertible debt | **None** | 10-K Notes |
| **Fully diluted** | **≈11.1M** (≈11.4M at maximum PSU payout) | derived |
| Q3 FY27 diluted WASO (for EPS) | 10.808M | Ex-99.1 |

**Correction to the bull.** The bull treats 10.82M as an "upper bound" and says the true count is "likely 10.47M-10.82M". That double-counts the buyback: the 2026-08-28 cover count already reflects ~297K of the repurchased shares. The real count is ≈10.78M.

### 2b. No shelf or ATM, but a growing equity-comp tap

- **Shelf / ATM / converts.** No S-3, S-1 or 424B filing appears anywhere in GCO's EDGAR submissions history (1,006 filings listed back to 2013). No ATM, converts, warrants, royalty financing or preferred overhang beyond the 28.5K employee preferred. *This part of the bull's claim is correct.*
- **S-8 filed 2026-09-10 (acc. 0001193125-26-387679).**
  - It registers **1,200,000 additional shares**, about 11% of outstanding.
  - Total plan capacity is now **1,623,147 shares (≈15% of the company)**.
  - Cumulative shares registered under the 2020 plan since 2020 are 1,040,814 + 480,000 + 560,000 + 300,000 + 1,200,000 = **3,580,814**, i.e. 33% of today's count over six years.
  - The plan has been amended and upsized in 2023, 2024, 2025 and 2026.
- **The vote.** The Fourth Amended & Restated plan passed only **5,142,232 for / 4,300,596 against** (45.5% of votes cast against). Source: 8-K 5.07 of 2026-07-22. Shareholders objected to the dilution.
- **Gross issuance is accelerating.** Restricted stock issued (10-Q equity rollforward):

| Period | Issued | Withheld for taxes |
|---|---|---|
| Q1 FY26 | 141K | 36K |
| Q2 FY26 | 45K | 24K |
| **Q1 FY27** | **410K** | 73K |
| Q2 FY27 | 35K | 13K |

  - Net H1 FY27 issuance is ≈ +359K shares (**+3.3% in six months**).
  - Common shares issued rose from 11,277K to 11,606K (+2.9%) in H1 FY27 with **zero buybacks**.
- **Cost in context.** SBC was $12.2M in FY26, 0.5% of revenue. But it is **4.2% of the P0 market cap** ($293.8M). At a $27 stock, the same dollar grant buys ~0.45M shares a year.

### 2c. Buyback record: SBC offset, revolver-funded, bought high

| FY | Buybacks ($M) | SBC ($M) | Diluted WASO (M) |
|---|---|---|---|
| FY22 | 78.1 | 9.1 | 14.509 |
| FY23 | 77.5 | 14.0 | 12.707 |
| FY24 | 32.0 | 14.0 | 11.243 |
| FY25 | 9.8 | 12.9 | 10.836 |
| FY26 | 12.6 | 12.2 | 10.624 |
| 9M FY27 | 12.2 (all in Q3, ~$34.70 average) | ~8.5 (H1 5.6) | 10.808 (Q3) |

Source: XBRL `PaymentsForRepurchaseOfCommonStock`, `ShareBasedCompensation`, `WeightedAverageNumberOfDilutedSharesOutstanding`; Ex-99.1.

- The 27% share shrink that the bull cites (FY22 to FY26) was financed by **stimulus-era cash** ($188M of buybacks in FY22-FY24).
- Since FY25, buybacks have run at ~$10-13M a year, which is roughly equal to SBC. The **net** share count is flat.
- The Q3 FY27 purchases were made at ~$34.70, **27% above P0**, in the quarter when net debt rose $87M. In effect GCO borrowed on the ABL to offset its own equity grants at a price the market has since rejected.
- FY27 guidance assumes "no further share repurchases" (Ex-99.1). Only $17.6M of authorization remains.

### 2d. Debt, covenants, leases

| Item | Detail | Source |
|---|---|---|
| ABL (BofA agent) | Commitments $332.5M; **maturity 2031-01-16**; secured by AR, inventory, payment intangibles and deposits. **Borrowing base = inventory/AR**, so it shrinks when inventory is marked down. | 8-K 1.01 (acc. 0001193125-26-018112); 10-K Note 8 |
| Springing covenant | Fixed-charge coverage ≥1.0x only if excess availability < max($22.5M, 10% of loan cap). Excess availability was $305.7M at FY-end and $316.9M at Q2. | 8-K; 10-K; 10-Q Note 5 |
| Schuh / Lloyds | £19.0M revolver (amended in Q1 FY27). £5.0M drawn at Q2. | 10-K; 10-Q |
| Q3 FY27 debt / cash | $77.6M / $31.7M: **net debt $45.9M** (seasonal peak; Q3 FY26 net debt $62.5M) | Ex-99.1 |
| Operating lease liabilities | **$623.1M = 2.1x the market cap** | Ex-99.1 |
| Lease-adjusted leverage | EV incl. leases $962.8M / EBITDAR $276.3M (TTM adj. EBITDA $91.7M + FY26 lease cost $184.6M) = **3.5x** | derived |

**Refinancing.** There is no near-term cliff: the ABL runs to 2031. The trap is not refinancing. It is that **the equity is only ~31% of lease-inclusive enterprise value**, so a few points of comp decline against $185M of fixed occupancy go straight to the equity. The bull calls this "operating leverage". It is symmetric.

**Seasonal net-cash swing** (XBRL cash minus debt at quarter-ends):

| Quarter-end | Net cash ($M) | Note |
|---|---|---|
| Q1 FY26 | -99.3 | |
| Q2 FY26 | -30.0 | |
| Q3 FY26 | -62.5 | |
| Q4 FY26 | +102.0 | includes the $58.7M tax refund |
| Q1 FY27 | -18.2 | |
| Q2 FY27 | +41.3 | includes the tariff refund |
| Q3 FY27 | -45.9 | |

- The four-quarter average is about **+$20M**, not the fiscal year-end peak.

---

## 3. Competitive & margin-compression risk

| Competitor / force | Evidence | What it does to the thesis |
|---|---|---|
| **Foot Locker / Kids Foot Locker / Champs (owned by Dick's Sporting Goods since 2025-09-08)** | DKS Q3 2026 Ex-99.1 (acc. 0001089063-26-000039, 2026-11-24): "The **US Foot Locker banner** was a particular bright spot, with **comps up over 4%**". Foot Locker North America pro-forma comps were +1.3%. Foot Locker segment profit was **-$40.9M for the quarter**. DKS "returned over $900 million of capital to shareholders" in the same quarter. | GCO calls this "outperforming the broader market and winning share", but Journeys' +1% compares with Foot Locker U.S. at >+4% in the same mall-sneaker quarter. A competitor whose parent is willing to fund a $40M-a-quarter loss, and who buys back 3x GCO's market cap in one quarter, has more capacity to compete on allocation, remodels and price. |
| **JD Sports (UK; also Hibbett/Shoe Palace/DTLR in the U.S.)** | JD Q3 FY27 trading statement (2026-11-19, via fashionunited/shopappy): UK like-for-like -2.6%, footwear demand "soft", FY profit narrowed to the lower end. | Schuh comps were -6% (Q3) and -8% (9M). The FY27 Schuh outlook is a "low-double digit percentage decrease" (Ex-99.2). The UK market leader is also struggling, so Schuh has no tailwind. |
| **The brands themselves (direct-to-consumer)** | 10-K FY26 Item 1A: "our own vendors ... are increasingly selling the same or similar products direct-to-consumers". "A material portion of our retail footwear sales consists of products marketed under brands belonging to unaffiliated vendors". The vendor % is not disclosed (UNVERIFIED). | Journeys rents its product edge from Nike, adidas, New Balance, Ugg, etc. Allocation is the moat, and the brands control it. |
| **Teen footwear wallet** | Piper Sandler Fall-2026 teen survey (Retail Dive, 2026-10-21): teen spending **+6% YoY but footwear -1%**. Nike holds 45% share; Nike, adidas and New Balance "all lost percentage points"; On is gaining. | The category is losing wallet share to apparel and specialty fashion. GCO is a single-category, teen-skewed retailer (Journeys = 61% of FY26 sales, 10-K). |
| **Tariffs** | IEEPA tariffs were struck down on 2026-02-20 and Section 122 surcharges expired on 2026-07-24. They were replaced the same day by **Section 301 tariffs on 60 economies**, with Vietnam generally at 12.5% (capped with MFN) (EY Tax News, Morgan Lewis, Steptoe, July 2026). FDRA: ~99% of U.S. footwear is imported (SGB / Modern Retail, Feb-2026). | Part of the FY27 adjusted gross-margin gain (+90bp in Q3, attributed partly to "tariff mitigation") came in a window of reduced duties. Vendor cost pass-through into FY28 ASPs is a risk to units. The footwear-specific rate is UNVERIFIED. |
| **Peak-cycle compare at Journeys** | Q4 FY26 Journeys operating income was **$60.2M on +12% comps**, which is ~100% of Journeys' FY26 profit ($60.5M). Journeys comps by quarter: +12% (Q4 FY26), +2% (Q2 FY27), +1% (Q3 FY27). FY27 Journeys sales are now guided to a "low-single digit % decrease (vs previous low-single digit increase)". | Journeys makes all of its money in one holiday quarter, and FY27's holiday comps against a +12% year. This is a classic pull-forward / fashion-cycle peak. |
| **Cost inflation absorbing savings** | S&A rose from $1,042.1M (FY23) to $1,082.0M, $1,079.7M and **$1,101.5M (FY26)** (XBRL). Lease cost +9.2% and advertising +6.6% in FY26. About 16,000 employees, ~70% part-time (bull, 10-K). | The $40-50M "gross" cost program has to beat wage, rent and marketing inflation before it reaches margin. S&A dollars fell only in FY25 and in Q3 FY27 (-$6.9M on -3% sales). |
| **Consensus momentum** | yfinance (2026-12-09): FY28 EPS **$2.64, down from $2.95 30 days ago (-10.5%)**. Q4 FY27 EPS $3.82, down from $4.24. Q1 FY28 EPS **-$1.57** (a loss). FY27 adj. EPS guide path: $1.90-2.30 (Mar-26), then "high end" of $2.00-2.40 (Sep-26), then **back to the midpoint $2.20 (Dec-26)**; comps from +1-2% to **-1% to -2%**. | Estimates are falling, not inflecting. |

**Margin history (XBRL; GAAP continuing operations):**

| Fiscal year | GAAP op. margin |
|---|---|
| FY17 | 5.3% |
| FY18 | 3.5% |
| FY19 | 3.7% |
| FY20 | 3.8% |
| FY21 | -6.0% |
| FY22 | 6.4% (stimulus) |
| FY23 | 3.9% |
| FY24 | -0.6% |
| FY25 | 0.6% |
| FY26 | 0.7% |
| FY27E | ~1.6% adjusted |

- The pre-COVID 3.5-3.8% band was earned with a different store base and before the brands' DTC push.
- The last three years average **0.2%** GAAP.

---

## 4. Pre-mortem (written as of December 2031): "GCO closed at $6.80, down 75% from $27.25"

1. **The holiday that broke the streak (Q4 FY27, reported March 2027).**
   - Journeys lapped its +12% Q4 FY26 comp with a mid-single-digit decline.
   - The +7% inventory carried into Q4 had to be cleared with markdowns, so adjusted gross margin fell instead of expanding.
   - FY27 landed at the low end of the $2.00-2.40 range.
   - FY28 guidance came in near $1.80-2.20, against a $2.64 consensus that had already been cut.
   - The "ninth consecutive positive comp" headline turned into "Journeys comps negative". The stock fell to the high teens, below the 2025 low of $16.19.
2. **Foot Locker came back (FY28-FY29).**
   - Dick's kept funding Foot Locker's losses. The U.S. banner's +4% comps in late 2026 became the base for an allocation and remodel push.
   - Nike and the other big brands rewarded the bigger, better-capitalized partner with launch allocations.
   - Journeys' differentiated product share shrank. Journeys 4.0 remodels did not deliver the "20% first-year uplift" (a secondary-source claim that was never verified) on a fleet-wide basis.
   - The ~$100M of new 10-year lease liabilities signed in FY26-FY27 had already been committed.
3. **The cost program was absorbed.**
   - Wage, rent and advertising inflation (lease cost had already risen 9% in FY26 and advertising 33% in four years) consumed the $40-50M of gross savings.
   - Adjusted margin stalled at ~1%. After the yearly "one-time" store-restructuring, severance and IT charges, GAAP margin was negative in FY29.
4. **Schuh became a write-off.**
   - The UK footwear market stayed negative, the leader (JD Sports) was itself shrinking, and Schuh's "full-price reset" shrank the business by double digits.
   - Schuh ROU and fixed-asset impairments followed. The valuation allowance was never released.
5. **Capital allocation turned defensive.**
   - Buybacks stopped in FY28 to protect ABL availability. The borrowing base shrank as inventory was marked down.
   - Annual RSA grants at a $15-20 share price issued 4-5% of the company each year, and the share count drifted up to ~11.5M.
   - Q3 seasonal revolver usage passed $150M.
6. **The macro finished it (FY30-FY31).**
   - A consumer slowdown hit teen discretionary spending and mall traffic.
   - With ~$185M of fixed occupancy cost, a -6% comp year produced a ~$40M operating loss.
   - EV/EBITDA "only 3x" turned out to be 3x a shrinking denominator.
7. **No one came to the rescue.**
   - The 2026 activist (Radoff/Jumana) had been crushed (company nominees ~8.4M votes vs ~1.03M) and had disbanded.
   - The CEO-Chair stayed entrenched.
   - No strategic buyer wanted $600M+ of mall leases attached to a reseller with no owned brand except Johnston & Murphy.
   - Equity value of ~$75M ($6.80 x ~11M shares) was the market's price for an option on a fashion cycle.

**Root cause in one line.** GCO's margin was always a function of whether the brands' hot product flowed through its stores during one holiday quarter. Management controlled costs; it did not control the brands' allocations, the teen wallet or Foot Locker's owner.

---

## 5. Bull math audit

| # | Bull assumption | Problem | Correction |
|---|---|---|---|
| 1 | P0 $26.98 (18:21 UTC) | Stale; P0 is the IBKR last price at 20:59:50 UTC. | **P0 $27.25.** 5x = $136.25, 10x = $272.50. The bull's base is 2.03x and its bull case 6.39x on this P0. |
| 2 | Basic shares "likely 10.47M-10.82M" | Double-counts the Q3 buyback. The 08-28 cover count already reflects ~297K repurchased shares (§2a). | ≈10.78M basic; ≈11.1M fully diluted. |
| 3 | "SBC ≈0.5% dilution net of buybacks" and **-3%/yr** share count (base) / -6%/yr (bull) | 0.5% is SBC as a share of *revenue*. SBC is **4.2% of market cap**. H1 FY27 gross RSA issuance was 445K (≈4%). Net diluted WASO was ≈flat from FY25 to Q3 FY27 despite $34.6M of buybacks. -6%/yr needs $40-90M a year of buybacks against $10-13M a year actually spent since FY25. | Model buybacks endogenously: SBC offset plus 50% of post-SBC FCF, at an iterated price path. That gives **≈-1.9%/yr** in the corrected base. |
| 4 | Year-5 net cash **$60M (base) / $100M (bull) "at fiscal year-end, the seasonal peak"**, added to Y5 EV, while P0 EV uses the Q3 trough (net debt $45.9M) | **Timing mismatch.** Peak-season cash is added at Y5 while trough-season debt is used at P0. That favours Y5 by ~$100M (~$9/share, ~0.35x P0). FY26 year-end net cash of $102M included a $58.7M tax refund. The four-quarter average net cash is ≈+$20M. | Start from an average-year net cash of +$15M and accumulate retained FCF (≈$65M by Y5 in the base). |
| 5 | FCF baseline (FY26 $83.7M) | Includes the $58.7M income-tax refund. | FY26 FCF ex-refund is **$25.0M**. FY24-FY26 normalized is $25-47M. |
| 6 | Base revenue **+1.0%/yr** | FY22 to FY27E revenue CAGR is -0.5% ($2,422.1M to ~$2,362M). Net store closures remove ~$30M of sales a year (FY27 outlook). Teen footwear spend is -1%. | **-0.5%/yr** gives FY32 revenue of $2,304M. |
| 7 | Base adj. operating margin **3.0%** by Y5 | Above every year since FY23. Requires the cost program to be retained *net* of inflation, which S&A history (FY23-FY26 up $59M) does not support. Consensus FY28 implies ~1.8-1.9%. "One-time" charges of $5-15M a year recur. | Margin path of **1.8% to 2.25%**, with $8M a year of recurring restructuring cash and +$5M a year of working-capital or capex drag. |
| 8 | Exit 3.5x EV/EBITDA (ex-leases) | Reasonable: P0 is 3.7x TTM and 3.8x FY27E (EV $339.7M / ~$90M). Note the TTM figure includes the +12%-comp Q4 FY26. | Keep 3.5x (sensitivity: 3.0x gives 1.44x; 4.5x gives 2.00x). |
| 9 | Bull case: 7.0% margin, 5.0x, -6%/yr shares, +3.5% growth; **P(bull) = 0.07** | Needs three simultaneous records: margin above the stimulus-year 6.4%, a multiple never paid since at least FY20 (FY22 was 2.9x at peak earnings), and buybacks 4-7x the recent run-rate. Even then it reaches only 6.4x. | **P(bull) = 0.04.** |
| 10 | Bear 0.35 | FY24-FY26 GAAP margins were -0.6% to 0.7%, so the "bear" is the recent reality, not a tail. The holiday compare is +12%. | **Bear 0.38**, base 0.58, bull 0.04. |
| 11 | Q3 "EPS beat" as evidence of an inflection | Adj. EPS of $1.31 used a 6.5% tax rate. At last year's 28.9% it is ≈$1.00. Journeys' operating income fell YoY. | Treat the Q3 inflection as mostly tax and corporate cost. |

**Corrected Base case** (year-by-year model in scratchpad `GCO/bear/model.py`):

| Year | Revenue ($M) | Adj. op. margin | EBIT ($M) | NI ($M) | FCF ($M) | Buybacks ($M) | Shares (M) | Avg net cash ($M) |
|---|---|---|---|---|---|---|---|---|
| FY28 | 2,350 | 1.80% | 42.3 | 22.9 | 23.9 | 15.5 | 10.62 | 23 |
| FY29 | 2,338 | 1.90% | 44.4 | 24.4 | 25.4 | 16.3 | 10.42 | 32 |
| FY30 (Y3) | 2,327 | 2.00% | 46.5 | 25.9 | 26.9 | 17.1 | 10.22 | 42 |
| FY31 | 2,315 | 2.10% | 48.6 | 27.5 | 28.5 | 17.8 | 10.02 | 53 |
| **FY32 (Y5)** | **2,304** | **2.25%** | **51.8** | **29.8** | 30.8 | 19.0 | **9.81** | **65** |

Year-5 valuation:
- EBITDA = $51.8M EBIT + $54M D&A = $105.8M.
- x 3.5 = EV **$370M**, plus $65M net cash = equity **$435M**.
- Divided by 9.81M shares = **$44.36 per share = 1.63x P0**. EPS is $3.04, P/E 14.6x including cash (≈11.7x ex-cash).

**Sensitivity:**
- Terminal margin 1.5% gives 1.37x; 3.0% gives 1.88x.
- With 100% of FCF going to buybacks and the bull's year-end cash convention, the result rises to ~1.9x.

**Corrected scenarios (Y5 multiple of P0):**

| Scenario | Probability | Y5 multiple of P0 | Key assumptions |
|---|---|---|---|
| Bear | 0.38 | ~0.6x ($16) | -2%/yr revenue, 0% margin, 3.0x, no buybacks |
| Base | 0.58 | **1.6x ($44)** | as above |
| Bull (record margins) | 0.04 | 4.6-6.4x | 4.6x needs 5.5% margin, 4.5x and 100% buybacks; 6.4x is the bull's own 7%/5.0x case |
| **Probability-weighted** | | **≈1.4x** | |

**What 5x requires at Y5** ($136.25):
- On 9M shares, equity must be ≈$1.23B. With $60M of net cash, EV ≈ $1.17B. That needs **EBITDA ≈$290M at 4x, or ≈$230M at 5x**.
- That is 2.5-3.2x TTM adjusted EBITDA ($91.7M) and requires a **~7.5-10% EBIT margin**.
- GCO has never achieved that as a footwear-only company. The XBRL series back to FY15 peaks at 6.4% in FY22.

---

## 6. Verdict: **KILL**

**Justification:**
1. **The corrected base case is ~1.6x P0 in five years**, with a ~1.4x probability-weighted outcome. That is inside the outside-view median band (1.1-1.8x) and nowhere near 5x.
2. **5x requires a $1.47B market cap.** That is 32% above GCO's highest post-Lids market cap ($1.11B, 2021, stimulus margins) and 52% above the all-time-high *price* ($89.58) set when the company was twice the size.
3. **GCO's own history:** since 2000, only **1.5%** of rolling 60-month windows touched 5x, and all began at systemic crash lows (Nov-2008 to Feb-2009, Mar-2020 at $13.34 close). Only **0.8%** ended at ≥5x; the median 60-month terminal multiple is **1.13x** (yfinance monthly since 1985). Today's drawdown is company-specific (guide-down, holiday compare), not a market crash.
4. **The buyback engine has stalled** (flat net share count since FY25, 4% gross issuance in H1 FY27, buybacks paused in guidance). FCF is ~$25-47M a year once tax refunds are removed.
5. **Competitive evidence is getting worse, not better:**
   - Foot Locker U.S. comps >+4% vs Journeys +1%.
   - Teen footwear spend -1%.
   - JD UK LFL -2.6%.
   - FY28 consensus cut 10.5% in 30 days.
6. **No forced-catalyst path.** The activist lost decisively in July 2026 (8-K 5.07). A takeout at 5x P0 would be ≈16x TTM adjusted EBITDA, against the ~6.1x Dick's paid for Foot Locker (per the bull dossier, not re-verified).

**Why it is not "Watchlist Only".** GCO is cheap on EV/EBITDA and could plausibly double in a good fashion cycle. That is a value or trading idea, not a 5-10x candidate, and this pipeline's mandate is 5-10x. P5_touch is 2.3% against a bar of 50%.

---

## 7. Three falsifiable kill criteria (next 2-4 quarters)

| # | KPI | Threshold that proves the (already weak) recovery thesis dead | Window |
|---|---|---|---|
| 1 | **FY28 guidance and FY27 delivery** (Q4 FY27 8-K, ~Mar-2027) | FY28 adjusted EPS guidance midpoint **< $2.30** (vs consensus $2.64), **or** FY27 adjusted operating income **< $34M** (below the low end of the $34-40M guide) | Q4 FY27 report (≈Mar-2027) |
| 2 | **Journeys comparable sales** (8-K Ex-99.1 comp table) | Journeys comps **≤ -2% in Q4 FY27** *and* **≤ 0% in Q1 FY28**. That ends the nine-quarter streak and the "winning share" claim while Foot Locker U.S. runs positive. | Q4 FY27 and Q1 FY28 (Mar-Jun 2027) |
| 3 | **Cost-program conversion in the loss-making half** (8-K Sched. B) | H1 FY28 adjusted operating loss **worse than -$25M**, against **-$32.2M in H1 FY27** (derived: 9M -$16.2M less Q3 +$16.0M). That is less than ~$7M of YoY improvement despite the claimed $20-30M of incremental FY28-FY29 savings. Supporting tell: inventory growth exceeding sales growth by >5 points at Q1 or Q2 FY28. | Q1-Q2 FY28 (Jun-Sep 2027) |

---

## 8. Adjusted probabilities

**Outside-view anchor:** `05_calibration/base_rates.json`, start caps $150M-$5B, survivor-biased **upward**.
- P(touch ≥5x in 60m) = 2.8-7.9% (typical ~6%).
- P(touch ≥10x) = 0.5-2.4%.
- P(terminal ≥5x) = 0.9-5.9%.

**P5_touch:**
1. **6.0%** (typical base rate).
2. **x 0.45 = 2.7%. Structural ceiling.**
   - 5x needs a $1.47B market cap, above GCO's post-Lids peak of $1.11B (2021, at a 6.4% stimulus margin).
   - GCO's own 60-month windows since 2000 touched 5x only 1.5% of the time, and only from systemic-crash entries (yfinance monthly).
   - Revenue is ex-growth: $2,422M (FY22) to ~$2,362M (FY27E).
3. **x 0.75 = 2.0%. Verified name-specific negatives** (this report):
   - Corrected base 1.6x, not 2.05x.
   - ≈4% gross H1 FY27 equity issuance absorbing buybacks (10-Q).
   - FY26 FCF ex-tax-refund $25.0M (XBRL).
   - Foot Locker U.S. comps >+4% vs Journeys +1% (DKS / GCO 8-Ks).
   - Teen footwear spend -1% (Piper Sandler via Retail Dive).
   - FY28 consensus -10.5% in 30 days (yfinance).
4. **x 1.15 = 2.3%. Touch optionality:**
   - Beta 1.89, short interest 11.5% of float, float 8.23M shares (yfinance).
   - The 52-week range of $21.94-$43.53 is ~2x (IBKR).
   - Volatility raises the chance of a *touch* relative to a *terminal* outcome.
5. **M&A adds about 0.** A 5x takeout implies ≈16x TTM adjusted EBITDA, and the activist was defeated (8.4M vs 1.03M votes).
6. **Scenario cross-check:** P(bull) 0.04 x P(touch 5x | bull) ~0.5 = 2.0%, plus ~0.3% from squeeze or spike paths in the base regime = 2.3%. **Consistent.**
7. **P5_touch = 2.3%.**

**P5_terminal:**
1. **2.5%** (typical, range 0.9-5.9%).
2. x 0.45 x 0.75 = **0.84%**. No volatility uplift applies to a terminal outcome.
3. GCO's own terminal ≥5x frequency since 2000 is 0.8%.
4. Scenario cross-check: P(bull) 0.04 x P(≥5x on 2031-12-09 | bull) ~0.25 = 1.0%. The corrected bull case at 5.5%/4.5x reaches only 4.6x; ≥5x needs the 7%/5x record case.
5. **P5_terminal = 0.9%** (≤ P(bull) 4%, ≤ P5_touch).

**P10_touch:**
1. **1.5%** (typical, range 0.5-2.4%).
2. x 0.45 x 0.75 = 0.5%.
3. **x 0.4 = 0.2%.** 10x needs a $2.94B market cap (2.6x the post-Lids peak). The bull's own best case tops out at 6.4x. A 10x requires ~8x EBITDA on record margins or a 12-14% EBIT margin, neither of which has any evidence.
4. **P10_touch = 0.2%.**

| Measure | Bull | **Red-team** |
|---|---|---|
| P5_touch | 3.5% | **2.3%** |
| P5_terminal | 2.0% | **0.9%** |
| P10_touch | 0.4% | **0.2%** |
| Base Y5 multiple of P0 | 2.05x | **1.6x** |
| P(bull scenario) | 0.07 | **0.04** |

The CIO bar is P5_touch > 50%. GCO fails it by a factor of ~20.

---

## Data gaps and UNVERIFIED items

- **Q3 FY27 10-Q not yet filed** (latest EDGAR filing is the 2026-12-03 8-K). The following are therefore derived or UNVERIFIED:
  - Q3 cash flow (≈-$75M is derived from the net-debt change).
  - The 10-31 share count (≈10.78M derived).
  - FY27 PSU grants.
- **Vendor concentration** (share of purchases from Nike and other top brands) is not disclosed in the FY26 10-K: UNVERIFIED.
- **Footwear-specific Section 301 tariff rates** by HTS line are UNVERIFIED. Only the general 12.5% Vietnam cap structure is sourced.
- **JD Sports UK LFL -2.6%** comes from secondary coverage (fashionunited, shopappy) of the 2026-11-19 trading statement; the RNS itself was not read.
- Three items are taken from the bull dossier and were **not re-verified** here:
  - Dick's/Foot Locker deal multiple of ~6.1x EBITDA.
  - The Radoff/Jumana disbanding (13D/A).
  - The Chief Strategy & Digital Officer retirement.
- **Journeys 4.0 remodel uplift** ("20% first-year") rests on a secondary source only: UNVERIFIED.
- **The year-by-year model** assumes D&A of $54M, capex of $65M (including working-capital drag), a 27% tax rate, $8M a year of recurring restructuring, and SBC of $12M a year with 20% withheld. These are analyst assumptions, not company guidance.

---

## Sources (all fetched 2026-12-09)

**SEC EDGAR (CIK 18498):**
- XBRL companyfacts: https://data.sec.gov/api/xbrl/companyfacts/CIK0000018498.json
- Submissions: https://data.sec.gov/submissions/CIK0000018498.json
- 8-K Q3 FY27 Ex-99.1 / Ex-99.2 (acc. 0001193125-26-485933): https://www.sec.gov/Archives/edgar/data/18498/000119312526485933/gco-ex99_1.htm and https://www.sec.gov/Archives/edgar/data/18498/000119312526485933/gco-ex99_2.htm
- 8-K Q4 FY26 Ex-99.1 (acc. 0001193125-26-094963): https://www.sec.gov/Archives/edgar/data/18498/000119312526094963/gco-ex99_1.htm
- 10-K FY26 (acc. 0001193125-26-123492): https://www.sec.gov/Archives/edgar/data/18498/000119312526123492/gco-20260131.htm
- 10-Q Q2 FY27 (acc. 0001193125-26-387556): https://www.sec.gov/Archives/edgar/data/18498/000119312526387556/gco-20260801.htm
- S-8 (acc. 0001193125-26-387679): https://www.sec.gov/Archives/edgar/data/18498/000119312526387679/gco-20260910.htm
- 8-K 5.07, 2026 annual meeting (acc. 0001193125-26-312503): https://www.sec.gov/Archives/edgar/data/18498/000119312526312503/d165857d8k.htm
- 8-K 4.01 and 4.01/A, auditor change: https://www.sec.gov/Archives/edgar/data/18498/000095017025064430/gco-20250430.htm and https://www.sec.gov/Archives/edgar/data/18498/000095017025072567/gco-20250430.htm
- 8-K credit agreement amendment (acc. 0001193125-26-018112): https://www.sec.gov/Archives/edgar/data/18498/000119312526018112/gco-20260121.htm
- 8-K officer changes: acc. 0001193125-26-029634, 0001193125-26-128945, 0001193125-26-147591, 0001193125-26-206565, 0001193125-26-286803 (www.sec.gov/Archives/edgar/data/18498/...)
- Dick's Sporting Goods 8-K Ex-99.1, Q3 2026 (acc. 0001089063-26-000039): https://www.sec.gov/Archives/edgar/data/1089063/000108906326000039/dks-20261031xex991earnings.htm

**Market data:**
- IBKR `get_price_snapshot` conid 7490 (last, bid/ask, prior close, misc_statistics), ts 2026-12-09 20:59:50 UTC; `search_contracts` "GCO" (conid 7490 = GENESCO INC, NYSE).
- yfinance (2026-12-09): `info` (shares, float, short interest, beta, targets), `earnings_estimate`, `revenue_estimate`, `eps_trend`, monthly price history since 1985.

**Web:**
- Retail Dive, Piper Sandler Fall-2026 teen survey (2026-10-21): https://retaildive.com/news/teen-spending-grows-trade-athletic-apparel-fashion-piper-sandler/833565
- Bicycle Retailer, DKS Q3 2026 (2026-11-24): https://bicycleretailer.com/industry-news/2026/11/24/dicks-net-sales-increase-23-q3-foot-locker-shows-signs-growth
- JD Sports Q3 FY27 trading statement coverage: https://fashionunited.com/news/business/jd-sports-narrows-fy27-profit-outlook-as-third-quarter-footwear-demand-remains-soft/2026111975844 ; https://shopappy.com/?p=13264 ; https://www.londonstockexchange.com/en/news/article/JD./q3-2026-27-trading-statement/cb57-0d-a9-cf-8d-4fe2a5
- Tariff regime: https://taxnews.ey.com/news/2026-1607-ustr-finalizes-section-301-forced-labor-tariffs-on-60-economies-additional-tariffs-of-10-percent-or-125-percent-take-effect-24-july-2026 ; https://www.morganlewis.com/pubs/2026/07/us-administration-rebuilds-global-tariff-program-under-section-301 ; https://www.steptoe.com/en/news-publications/global-trade-and-investment-law-blog/from-ieepa-to-section-301-ustr-reimplements-trumps-global-tariff-regime.html ; https://sgbonline.com/exec-fdras-matt-priest-talks-scotus-tariff-ruling-fallout/ ; https://www.modernretail.co/operations/footwear-brands-navigate-uncertainty-after-latest-tariffs-flip-flop/
- GCO Q3 coverage (context only): https://www.webull.com/news/16032299817903104 ; https://fashionunited.com/news/business/genesco-grows-third-quarter-profit-despite-lower-sales/2026120376118

**Workspace inputs:**
- `02_dossiers/GCO_bull.md`
- `01_screen/shortlist.json` (GCO entry)
- `01_screen/data/shortlist_enriched/GCO_press_release_scan.json`
- `01_screen/data/triage/web_notes.json`
- `01_screen/screen_report.md`
- `05_calibration/base_rates.json` (via the task brief)

Scratch work: `/tmp/claude-0/s/834364320345/scratchpad/GCO/bear/` (`xbrl.py`, `bridge.py`, `model.py`, cleaned filing texts).
