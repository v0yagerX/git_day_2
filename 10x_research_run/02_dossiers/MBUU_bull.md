# MBUU — Malibu Boats, Inc. — Stage-2 Bull Dossier (Archetype B)

## 0. Header

| Field | Value |
|---|---|
| Ticker / Company | MBUU / Malibu Boats, Inc. (Nasdaq; CIK 1590976; Up-C structure with Malibu Boats Holdings, LLC). The fiscal year changed from June-30 to Dec-31 on 2026-11-03, so the six months Jul–Dec 2026 are a transition period and CY2027 is the first full calendar fiscal year (10-Q Part II Item 5, acc. 0001590976-26-000078). |
| Archetype | B (cyclical / depressed-margin recovery) |
| **P0** | **$20.19**: IBKR `get_price_snapshot` conid 143541502 (SMART), status REALTIME, last-trade ts 1796842612 = **2026-12-09 18:56:52 UTC**, bid/ask 19.90/20.11, prior close $20.13. yfinance cross-check $19.957 (`info.currentPrice`, 2026-12-09). |
| 52-week range | $18.41 to $34.97; 52-week-ago open $29.24 (IBKR `misc_statistics`, 2026-12-09) |
| All-time high | $93.00 intraday (Mar-2021); highest monthly close $83.66 (Jul-2021) (yfinance monthly, unadjusted). P0 is **-78%** below the ATH. |
| 5x / 10x price | 5.0 x P0 = **$100.95**, above the all-time high. 10.0 x P0 = **$201.90**. |
| Date | 2026-12-09 |
| One-line thesis | A trough-margin boat builder (TTM adj. EBITDA margin 7.9% against 20.3-20.5% in FY21-23) with Saxdor as a growth leg and a modest balance sheet. Cyclical mean reversion supports a ~2-2.6x base case by 2029-31. But 5x needs record EBITDA **and** a multiple the market has never paid MBUU at peak margins (4.0-4.6x adj. EBITDA in FY22-23), and 10x is out of reach. **Honest answer: NO on 5-10x (P5_touch ~4%).** |

---

## 1. Verified Financial Baseline

TTM = the four quarters Oct-2025 to Sep-2026 (Q2 FY26, Q3 FY26, Q4 FY26 and Q1 of the transition period, "Q1T"). Every cell gives value | source | period/date.

| Metric | Value | Source | Period / date |
|---|---|---|---|
| Price (P0) | $20.19 | IBKR snapshot conid 143541502 | 2026-12-09 18:56:52 UTC |
| Class A shares outstanding | 19,653,313 (plus 12 Class B voting-only shares) | 10-Q cover, acc. 0001590976-26-000078 | as of 2026-11-02 |
| Non-controlling LLC units (exchangeable 1:1 into Class A) | 270,419 (1.4% of LLC) | 10-Q Note (Non-controlling interest table) | 2026-09-30 |
| Economic basic shares | 19,923,732 = Class A + LLC units | derived | — |
| Market cap (basic economic) | **$402.3M** (Class A only: $396.8M; yfinance shows $392.2M at $19.957) | derived 19.924M x $20.19; yfinance `marketCap` | 2026-12-09 |
| Vested director RSUs (participating, settled at separation) | ~294,319 (weighted-average count used in basic EPS; point-in-time count UNVERIFIED) | 10-Q Note 16 | Q1T (3M to 2026-09-30) |
| Unvested RSUs + RSAs (incl. performance/market awards at reported count) | 371,900; weighted-avg grant-date FV $33.55 | 10-Q Note 15 | 2026-09-30 |
| Options / warrants / converts | **None.** Options outstanding 0 at 2026-06-30 (the last 17,973 expired or were exercised in FY25). No warrants or convertibles | 10-K FY26 Note (Stock-based comp), acc. 0001590976-26-000037; 10-Q Note 11 | 2026-06-30 / 2026-09-30 |
| Saxdor earnout (cash **or** Class A shares at company's option) | FV liability $29.3M; **maximum $84.2M (EUR 71.3M)**, payable CY2027-29 on CY2026-28 targets. The first set of conditions is already met. Share settlement at P0 would mean 1.45M shares at FV, up to **4.17M shares (20.9%) at the maximum** | 10-Q Note 4, Note 16, MD&A | 2026-09-30 |
| **Fully diluted shares (TSM at P0)** | **20.590M** = 19.653 + 0.270 + 0.294 + 0.372. RSUs have no strike, so TSM counts all. Earnout treated as a debt-like cash liability (see EV) | derived | 2026-12-09 |
| FD market cap | $415.7M | derived | 2026-12-09 |
| Cash (+ ST investments) | $40.3M (no ST investments) | 10-Q balance sheet; XBRL CashAndCashEquivalentsAtCarryingValue | 2026-09-30 |
| Debt | **$173.75M face** = Term Loan A $98.75M (SOFR+1.25-2.00%, $1.25M/qtr amortization) + revolver $75.0M ($250M facility; 5.35% weighted rate). Both mature **2031-07-10**. Carrying value $172.9M net of $0.9M fees. No converts, royalty or synthetic-royalty financing | 10-Q Note 11 (Financing) | 2026-09-30 |
| Other debt-like items (excluded from core EV) | Tax receivable agreement $38.7M, which accelerates to a lump-sum PV on change of control; Saxdor earnout FV $29.3M; operating leases $10.5M; dealer floor-plan repurchase obligations $351.6M (contingent, no reserve) | 10-Q Notes 13, 4, 12, 17 | 2026-09-30 |
| **Enterprise value** | **$549.1M** core (FD mcap + 173.75 - 40.34); **$617.1M** incl. earnout and TRA. yfinance shows $542.7M | derived; yfinance `enterpriseValue` | 2026-12-09 |
| TTM revenue | **$972.8M** (+17.1% YoY). **Mostly acquired:** Saxdor (closed 2026-03-02) contributed $51.1M in Q1T and $61.2M in Q4 FY26. Q1T legacy sales grew only +3.6% ($201.8M vs $194.7M) | XBRL RevenueFromContractWithCustomerExcludingAssessedTax; 8-K Ex-99.1 (acc. 0001590976-26-000075 and -000042) | TTM to 2026-09-30 |
| TTM gross margin | 16.1% (prior TTM 17.3%) | XBRL GrossProfit | TTM to 2026-09-30 |
| TTM operating margin | **1.76% GAAP ($17.1M)**, but this includes a **one-off $15.0M G&A credit in Q1T** (derecognized Starr insurance-proceeds liability). **Ex-credit: $2.1M (0.2%)** | XBRL OperatingIncomeLoss; 10-Q MD&A (G&A) | TTM to 2026-09-30 |
| TTM adjusted EBITDA | $76.5M (7.9%) = Q2 FY26 $8.0M + Q3 FY26 $22.7M (derived as FY26 $73.9M less the other three quarters) + Q4 FY26 $31.4M + Q1T $14.3M | 8-K Ex-99.1 for Q2 FY26 (acc. 0001590976-26-000005), Q4 FY26, Q1T | TTM to 2026-09-30 |
| TTM FCF | **$1.2M** (OCF $29.9M - capex $28.7M). Q1T FCF was -$39.5M on a seasonal inventory rebuild. FY26 (June year) FCF was **$43.2M** by company definition | XBRL NetCashProvidedByUsedInOperatingActivities, PaymentsToAcquirePropertyPlantAndEquipment; 8-K/A Ex-99.1 acc. 0001590976-26-000042 | TTM to 2026-09-30; FY to 2026-06-30 |
| SBC % revenue | 0.55% ($5.36M TTM) | XBRL ShareBasedCompensation | TTM to 2026-09-30 |
| 3-yr share count CAGR | **-1.2%/yr** (diluted WASO 20.684M in the Sep-23 quarter to 19.940M in the Sep-26 quarter). This is net of 1,523,794 shares issued for Saxdor at $27.37 and 1,243,996 shares bought back in FY26 for $33.9M | XBRL WeightedAverageNumberOfDilutedSharesOutstanding; 10-Q Note 4; 10-K Item 5 | 2023-09-30 to 2026-09-30 |
| Net debt / TTM adj. EBITDA | $133.4M / $76.5M = **1.74x**. Liquidity is $213.5M | derived; 8-K Ex-99.1 Q1T | 2026-09-30 |
| Valuation at P0 | EV/Sales 0.56x; EV/TTM adj. EBITDA 7.2x (8.1x incl. TRA and earnout). P/S is at the 0th percentile of its 5-year range (0.41x vs 0.49-1.21x) | derived; Stage-1 `ps_5y_percentile` | 2026-12-09 |
| Ownership / short interest | Insiders 2.8%, institutions 96%. Short interest 1,127,055 shares = 5.8% of float (as-of date UNVERIFIED). Pzena reported 9.0% on its 13G/A (Jan-2026, as of 2025-12-31) | yfinance `info`; web (stocktitan 13G/A summary) | fetched 2026-12-09 |
| Insider activity | **No open-market purchases** in 6 months (yfinance "purchases" are grants). Director M. Lanigan **sold 20,000 shares at $20.46 on 2026-12-03** | yfinance `insider_transactions` (Form 4 feed) | 2026-06 to 2026-12 |

**Guidance (8-K Ex-99.1, 2026-11-05):** Dec-2026 quarter net sales $236-248M and adj. EBITDA $13-15M. Six-month transition period (Jul-Dec 2026) net sales $489-501M and adj. EBITDA $27.3-29.3M. The CY2027 outlook comes in **March 2027**. The prior FY27 (Jul-26 to Jun-27) guide of $1.08-1.12B sales and $101-109M adj. EBITDA was **explicitly superseded**. At the guide midpoints, the original FY27 number would have needed ~$76.7M of adj. EBITDA in Jan-Jun 2027, vs $54.1M in Jan-Jun 2026. Q1T sales came in "modestly below our guided range" ($252.9M vs a $255-265M guide).

---

## 2. SEC Filing & Unit-Economics Forensics

**Documents read:** the Q1T 10-Q (acc. 0001590976-26-000078, filed 2026-11-05); the Q1T 8-K Ex-99.1 (acc. 0001590976-26-000075); the FY2026 10-K (acc. 0001590976-26-000037, filed 2026-08-27); the Q4 FY26 8-K/A Ex-99.1 (acc. 0001590976-26-000042); the Q2 FY26 Ex-99.1 (acc. 0001590976-26-000005); the FY22 and FY23 Q4 Ex-99.1 (acc. 0001590976-22-000048 and 0001590976-23-000064); 8-K 2026-11-04 (acc. 0001193125-26-447215: charter amendments, annual-meeting votes); 8-K 2026-11-27 (acc. 0001590976-26-000081: SEC settlement); and the Q1T call transcript (Motley Fool, 2026-11-05) and Q4 FY26 call transcript (StockAnalysis, 2026-08-27).

| Item | Finding | Source |
|---|---|---|
| **Quality of the "recovery" print** | Stage-1's "operating income recovered from -$3.5M to +$13.2M" is mostly an accounting credit. Q1T G&A fell $9.1M to $11.6M only because of a **$15.0M derecognition** of a liability for Starr insurance proceeds received in July 2023, now free of a reservation of rights. Without it, Q1T operating income was **-$1.85M**. The credit is non-cash in the period ("Other items, net" -$14.2M in OCF), and management excludes it from adj. EBITDA. | 10-Q MD&A; 8-K Ex-99.1 reconciliation note (3) |
| Backlog / RPO | **Not disclosed.** Revenue is recognized on shipment to dealers. Proxy: customer deposits of $40.8M (Sep-26) vs $49.4M (Jun-26) vs $4.2M (Sep-25), almost all from Saxdor's deposit-based European model. Deposits fell 17% QoQ. | 10-Q Note 9 (accrued expenses); Stage-1 XBRL ContractWithCustomerLiability |
| Net dollar retention | N/A (dealer wholesale model) | — |
| Dealer inventory | CFO: dealer inventory fell a "low double-digit" % YoY in the Sep-26 quarter and will keep falling through Dec-2026, "especially in towboat". Floor-plan financing with MBUU repurchase obligations: $351.6M (Sep-26), $378.5M (Jun-26, includes Saxdor), $364.1M (Jun-25). No repurchases in FY26 or Q1T, and no reserve. | Q1T transcript (Fool, 2026-11-05); 10-Q Note 17; 10-K Note 17 |
| **Customer concentration** | OneWater Marine dealers were **22.3%** of FY26 net sales (24.7% FY25, 23.7% FY24); OneWater is 42.0% of Saltwater Fishing. **Top-10 dealers: 62.4% FY26, up from 42.8% FY25 and 40.4% FY24.** Segment top-10 shares: Malibu 49.1%, Saltwater 80.8%, Cobalt 57.5%, Saxdor 63.2%. MarineMax is expected to exceed 10% of Saxdor's FY27 sales. Concentration rose sharply in one year. | 10-K FY26 Item 1 (Dealers) and Note 1 |
| Segment unit economics (Q1T vs Q1 FY26) | **Malibu (wake) segment:** sales -9.1% to $71.5M; units 505 vs 538; net sales/unit -3.2% (dealer incentives); **segment adj. EBITDA $5.8M vs $10.9M (-46%; margin 8.2% vs 13.9%).** Saltwater: $68.9M (+7.1%), seg. EBITDA $4.0M (5.7%). Cobalt: $61.5M (+18.8%), $5.4M (8.7%). Saxdor: $51.1M, 139 units at $368K/unit, $4.1M (8.0%). FY26: Malibu seg. margin 16.2% vs 19.4% FY25. The historical profit engine (wake) is the segment shrinking fastest. | 10-Q Note 18 (Segment Reporting); 10-K Note 18 |
| **Incremental margins** (TTM to Sep-26 vs TTM to Sep-25) | ΔRevenue +$142.1M. ΔGross profit +$12.6M (**8.9% incremental**). ΔGAAP op. income **-$9.4M (-6.6%)**; ex the $15.0M credit **-$24.4M (-17.2%)**. FY26 adj. EBITDA $73.9M vs FY25 $74.8M on +$107M sales, a ~-1% incremental. Revenue growth has been bought (Saxdor plus $10.8M FY26 amortization) and has not produced operating leverage. | XBRL quarterly series; 8-K Ex-99.1 FY26 |
| DSO | 17.3 days (Sep-26) vs 16.2 (Sep-25); 10.3 (Jun-26) vs 10.2 (Jun-25). Stable. Dealers floor-plan finance, so receivables risk is low | derived: XBRL AR / quarterly revenue x 91.25 |
| Inventory (DIO) | $212.4M at Sep-26 (+46% YoY; Saxdor brought $59.8M at acquisition). DIO 90 days vs 79 (Sep-25). Mgmt calls it a "rebuild from unusually lean balances". FY26 finished goods doubled to $40.8M from $20.2M. **Watch item.** | 10-Q balance sheet; 10-K Note 5; 8-K Ex-99.1 |
| Pricing / promotions | Legacy net sales/unit +1% to ~$174K. Promotions and floor-plan support are "elevated relative to historical levels" and expected to stay that way. | Q1T transcript; 10-K Outlook |
| Industry retail | SSI powerboat registrations about **-11% in Jul-Sep 2026**, with ski/wake weaker than the overall market. September was -2%. Mgmt expects a mid-to-high single-digit market decline over the transition period and says Malibu brands outperformed and gained share (no figures given). | Q1T transcript (Fool) |
| Litigation / governance | (a) Agreement in principle to pay the SEC a **$300K penalty** plus a cease-and-desist, over negligent MD&A statements on channel inventory (FY23-Q1 FY24) and non-disclosure of the Tommy's Boats rift (8-K 2026-11-27). (b) The securities class action settled for $7.8M (insurer-funded; approved 2026-02-09). (c) Derivative settlement: $850K plus governance reforms. (d) Borisch claims are still pending; no estimate. (e) **Chubb bad-faith suit** to recover the remainder of the $100M Batchelder settlement: $21.0M received so far. The Georgia Supreme Court denied Chubb certiorari on 2026-09-06. Trial date UNVERIFIED. (f) The Up-C TRA ($38.7M) accelerates on change of control, a drag on any takeover. | 10-Q Note 17; 8-Ks |
| Capital allocation | FY26: bought back 1.244M shares at an average $27.34 ($33.9M). **$70M FY27 authorization (through 2027-06-30) = 17.4% of market cap, but zero shares bought in Q1T.** CFO: buybacks will be "opportunistic", with cash also going to working capital and debt paydown. | 10-K Item 5; Q1T transcript |
| Historical margin context (key bull datum) | Adj. EBITDA margin was **20.5% FY21 ($190.1M), 20.3% FY22 ($246.5M), 20.5% FY23 ($284.0M)**. GAAP EBITDA margin (op. income + D&A) was ~16-17% every year FY16-FY20. FY25 was 9.3% and FY26 8.1%. The current trough is far below the 8-year norm. | 8-K Ex-99.1 FY22 and FY23; XBRL annual |

**Forensic verdict:** the reported numbers are clean (no aggressive revenue recognition, stable DSO, no repurchase reserves needed). But the *narrative* of recovery is weaker than the Stage-1 headline. Organic sales are roughly flat, the highest-margin segment is shrinking with a 46% segment-EBITDA drop, the operating-income turn came from a one-off credit, guidance was withdrawn and reset lower, and dealer concentration is rising.

---

## 3. The Nonlinear 1-5 Year Catalyst(s)

| # | Catalyst | Timing | Why it could be mis-modeled | KPI to track | Source |
|---|---|---|---|---|---|
| 1 | **Marine retail-cycle turn plus end of dealer destocking.** Dealers have destocked since FY24, and mgmt expects "matching retail to wholesale" by end-FY27. Once wholesale stops running below retail, shipments step up even on flat retail. | 1H-2H CY2027 | Trough earnings are capitalized at trough multiples. FY16-23 adj. EBITDA margins were 18-20% vs 7.9% now, so each +1pt of margin on ~$1.1B is ~$11M of EBITDA (+14% vs TTM). | SSI registrations turning positive YoY (Jul-Sep 2026: -11%); wholesale units vs retail; promo cost per unit | Q4 FY26 and Q1T transcripts; 10-K Outlook |
| 2 | **CY2027 outlook** (first calendar fiscal year) | **March 2027**, with transition-period results (10-KT) | Consensus CY2027 is revenue $1.12B and EPS $2.03 (stockanalysis.com, 2026-12-09). A guide at or above it would show the reset is over; a guide below would confirm the downward revision path. | CY2027 net sales / adj. EBITDA guide | 8-K Ex-99.1 2026-11-05 |
| 3 | **Saxdor scale-up plus US production.** Pro forma ~$180M FY26 revenue (CFO), with mid-teens growth guided through 1H CY2027. Serial production at **Fort Pierce, FL** started in July 2026, with a ~200 boats/yr runway before expansion. Segment adj. EBITDA margin is 8% now, with a 10-11% target. MarineMax is the US distribution partner. | CY2027-2029 | A tariff-insulated, high-ASP ($368K/unit) growth leg in a category ("premium adventure dayboat") MBUU did not have before 2026 | Saxdor revenue growth, segment margin, US-built units | Q1T and Q4 FY26 transcripts; 10-Q Note 18 |
| 4 | **Mid-cycle framework** from the Sept-2025 Investor Day: baseline **$1.3B sales at 17.5% adj. EBITDA margin**, outperformance **~$1.5B at 20%**, ">$200M of FCF" (no target year given) | Undated | The market at 7.2x trough EBITDA is not paying for this. At $260-300M EBITDA the current EV is ~2x. | Adj. EBITDA margin path; the "250 bps" self-help program (lean, vertical integration, dual sourcing) | Investing.com 2025-10-30 slide summary; Q4 FY26 transcript (StockAnalysis) |
| 5 | **Buyback** of up to $70M (17% of market cap) | Expires 2027-06-30 | At P0 it could retire ~3.47M shares (17%), but Q1T bought none and FCF is seasonally negative | Shares repurchased per quarter | 10-K Item 5; Q1T transcript |
| 6 | **Chubb bad-faith recovery** of the unrecovered ~$79M of the $100M Batchelder settlement plus expenses | UNVERIFIED (Chubb lost at the GA Court of Appeals 2026-03-12; GA Supreme Court denied cert 2026-09-06) | Not in consensus. Any recovery is pure cash (up to ~20% of market cap), but the outcome and timing are uncertain | Court rulings | 10-Q Note 17 |
| 7 | **Industry consolidation / takeout.** MasterCraft closed its acquisition of Marine Products (Chaparral, Robalo) on 2026-05-15 | Any time | Strategic interest supports a floor, but the TRA acceleration and the price needed make a ≥5x takeout implausible | 13D filings, strategic review | finviz/GlobeNewswire; Trade Only Today |

---

## 4. Moat & Competitive Reality

**Top direct competitors (with evidence):**

1. **MasterCraft Boat Holdings (MCFT).** The direct wake/ski rival and, since 2026-05-15, owner of Chaparral (sterndrive, vs Cobalt) and Robalo (saltwater outboard, vs Pursuit/Maverick). TTM revenue $434M and EV/EBITDA 13.6x (yfinance, 2026-12-09). Deal closed 2026-05-15 per the GlobeNewswire release via finviz.
2. **Correct Craft / Nautique (private).** A wake-boat leader that **licenses Malibu's wake-surf IP**: the 10-K lists royalty income from Nautique, Chaparral, MasterCraft and Tigé.
3. **Brunswick (BC).** Sea Ray and Boston Whaler compete with Cobalt and the saltwater brands. TTM revenue $5.72B and EV/EBITDA 10.5x (yfinance, 2026-12-09). Brunswick also owns the engine (Mercury) and finance infrastructure that MBUU partly depends on.

**Why a larger incumbent hasn't crushed them:**
- Patented wake-surf tech (Surf Gate) is licensed *to* competitors, so rivals pay MBUU royalties (10-K).
- Vertical integration: in-house Monsoon engines for Malibu/Axis, plus trailers and towers (10-Q warranty note).
- MBUU claims a market-leading position in performance sport boats, 20-40' sterndrive (Cobalt) and fiberglass outboard fishing. No share percentages are disclosed in the FY26 10-K or on the Q1T call (UNVERIFIED).
- Brand quality: five 2026 NMMA CSI awards (Malibu, Axis, Cobalt, Pursuit, Pathfinder). CSI is a ≥90% threshold, not a ranking (GlobeNewswire 2026-02-12).

**Where the moat is weak:**
- Boats are discretionary, financed purchases. Competition is on brand, price and dealers, and the 10-K says rivals have "greater financial, marketing and other resources".
- Dealer concentration is rising: OneWater is 22.3% of sales and the top-10 dealers 62.4%. A dealer group with that share has bargaining power, and the Tommy's Boats rupture in 2024 shows the downside.
- The ski/wake category is underperforming the broader powerboat market (Q1T transcript).

**Hiring / supply chain:**
- ~3,000 employees worldwide at 2026-06-30, ~75 under a Finnish CBA (10-K Human Capital). The YoY hiring trend is UNVERIFIED.
- Centralized sourcing; input-cost inflation in the "low to mid-single digit range"; tariffs embedded at enacted rates (Q4 FY26 transcript).
- US-built Saxdor at Fort Pierce reduces EU import-tariff exposure.

---

## 5. Reverse-Engineered Math Bridge (MANDATORY)

**Conventions.** Year 3 = FY ending **Dec-2029** and Year 5 = FY ending **Dec-2031**. Because of the fiscal-year change, these are calendar years.

**Starting point.** CY2026E revenue $1,026M = Jan-Sep 2026 actuals ($235.7M + $295.5M + $252.9M, from XBRL) + the Dec-2026 quarter guide midpoint of $242M. CY2026E adj. EBITDA $82.5M (8.0%). Opening net debt is the Sep-30-2026 actual, $133.4M (Q4 working-capital release ignored, which is conservative).

**Model mechanics** (`/tmp/claude-0/s/834364320345/scratchpad/MBUU/model/bridge.py`):
- D&A $52M/yr (TTM depreciation $33.2M + Q1T amortization run-rate $18.8M).
- SBC 0.6% of revenue, issued as shares at the scenario price.
- Interest 6% on net debt. Tax 25% (mgmt's normalized adjusted rate is 22.7%).
- Capex 3.5% of revenue (FY21-26 average ~3.6%). ΔNWC 12% of Δrevenue.
- TRA payments $1-8M/yr. Earnout paid **in cash** (Bear $5M, Base $29.3M = fair value, Bull $84.2M = maximum).
- Buybacks: Bear 0%, Base 50%, Bull 60% of post-earnout FCF, executed at the scenario's own price path (iterated to a fixed point).
- Equity value = EV - net debt - remaining TRA (and any unpaid earnout).
- No converts, warrants or equity raises exist or are assumed.

**Exit multiple justification (EV / adj. EBITDA):**
- MBUU's own history at fiscal year-ends (EV from the yfinance FY-end month close x SEC diluted WASO + SEC debt - cash):
  - **8.6x** FY21 ($1,643M / $190.1M), early in the boom
  - **4.6x** FY22 ($1,142M / $246.5M)
  - **4.0x** FY23 ($1,132M / $284.0M), at peak margins
  - **8.0x** FY25 ($598M / $74.8M) and **8.4x** FY26 ($621M / $73.9M), at trough margins
- Peers today, on depressed trailing EBITDA: MCFT 13.6x, BC 10.5x (yfinance, 2026-12-09).
- Lesson: **the market pays low multiples at peak margins.** The Bear uses 5.5x, the Base 6.5x and the Bull 9.0x at Y3 (early-boom FY21 analog) and 7.0x at Y5, which is still well above the 4.0-4.6x paid at the last peak.

### Year 3 (FY Dec-2029)

| Row | Bear (p=0.35) | Base (p=0.57) | Bull (p=0.08) |
|---|---|---|---|
| Revenue | $930M (renewed downturn in CY27-28: 960 → 890 → 930) | $1,140M (~3.5% CAGR from CY26E; below consensus CY27 $1.12B) | $1,450M (above the FY23 record of $1,388M; legacy back near peak plus Saxdor ~$250M+) |
| Adj. EBITDA (margin) | $69.8M (7.5%) | $125.4M (11.0%) | $253.7M (17.5% = mgmt "mid-cycle baseline" margin) |
| GAAP operating margin (after D&A $52M, SBC) | 1.3% ($12.2M) | 5.8% ($66.6M) | 13.3% ($193.0M) |
| FCF (margin) | $25.0M (2.7%) | $55.2M (4.8%) | $126.3M (8.7%) |
| Interest / tax | $4.5M / $1.9M | $6.2M / $15.1M | $5.9M / $46.8M |
| Net income | $5.8M | $45.2M | $140.3M |
| Diluted shares (yearly dilution) | 22.17M (+2.5%/yr: SBC issued at $8-15 share prices, no buybacks; +1.58M cumulative) | 19.46M (-1.9%/yr: +0.73M SBC, -1.86M buybacks) | 19.61M (-1.6%/yr: +0.31M SBC, -1.29M buybacks; earnout $84.2M paid in cash) |
| Exit multiple | 5.5x EV/adj. EBITDA (P/E 52x on depressed EPS) | 6.5x (P/E 15.5x) | 9.0x (P/E 15.7x) |
| EV | $384M | $815M | $2,284M |
| Net debt / TRA | -$49.7M / -$35.7M | -$81.0M / -$30.7M | -$59.7M / -$25.7M |
| Equity value | $298M | $703M | $2,198M |
| **Implied price** | **$13.46** | **$36.15** | **$112.09** |
| **Multiple of P0** | **0.67x** | **1.79x** | **5.55x** (4.91x at 8.0x; 4.27x at 7.0x) |

### Year 5 (FY Dec-2031)

| Row | Bear | Base | Bull |
|---|---|---|---|
| Revenue | $1,000M | $1,240M | $1,650M (legacy at the COVID-peak level plus Saxdor ~$300M) |
| Adj. EBITDA (margin) | $85.0M (8.5%) | $155.0M (12.5%) | $330.0M (20.0% = mgmt "outperformance" margin; 16% above the record $284M) |
| GAAP operating margin | 2.7% | 7.7% | 16.2% |
| FCF (margin) | $37.8M (3.8%) | $75.6M (6.1%) | $186.4M (11.3%) |
| Interest / tax | $1.1M / $6.5M | $2.9M / $23.2M | $0 / $67.0M |
| Net income | $19.4M | $69.5M | $201.1M |
| Diluted shares | 22.82M (+2.1%/yr) | 18.31M (-2.3%/yr; cumulative -3.31M bought back, +1.03M SBC) | 18.38M (-2.2%/yr) |
| Exit multiple | 5.5x (P/E 23x) | 6.5x (P/E 14.0x) | **7.0x** (P/E 11.8x). This is above the 4.0-4.6x paid at the FY22-23 peak |
| EV | $468M | $1,008M | $2,310M |
| Net cash (+) / debt (-); TRA | +$18.8M / -$33.7M | -$10.0M / -$22.7M | +$79.0M / -$10.7M |
| Equity value | $453M | $975M | $2,378M |
| **Implied price** | **$19.83** | **$53.24** | **$129.43** |
| **Multiple of P0** | **0.98x** | **2.64x** | **6.41x** |

**Bull Y5 multiple sensitivity** (same fundamentals):

| EV/EBITDA | 4.3x | 5x | 6x | 7x | 8x | 9x | 11x |
|---|---|---|---|---|---|---|---|
| Price | $80.94 | $93.51 | $111.47 | $129.43 | $147.39 | $165.35 | $201.27 |
| Multiple of P0 | 4.0x | 4.6x | 5.5x | 6.4x | 7.3x | 8.2x | **10.0x** |

**What MUST be true for 10x ($201.90; ~$3.7B equity on ~18.4M shares):** all of the following at once.
1. CY2031 revenue ≥ ~$1.65B, +70% vs TTM and 19% above the FY23 record. The legacy brands must regain COVID-peak volumes and Saxdor must reach ~$300M.
2. Adj. EBITDA ≥ $330M (20% margin, above the record $284M), **and**
3. The market pays **≥11x EV/adj. EBITDA at peak margins.** It paid 4.0-4.6x in FY22-23. Alternatively, ~$400M EBITDA at 9x.
4. Buybacks shrink the share count to ≤18.4M; the earnout is cash-settled; there is no dilutive M&A.
5. No consumer recession in 2027-2031.

Each condition is individually unlikely, and conditions 2 and 3 have historically been mutually exclusive.

**Minimum conditions for 5x ($100.95):** either
- (a) Terminal (Y5): adj. EBITDA ≥ ~$255M (mgmt's $1.3B x 17.5% mid-cycle baseline plus a scaled Saxdor) **and** ≥7x EV/EBITDA with net cash ≥$0 and ≤18.5M shares. Or ~$355M at 5x.
- (b) Touch: during the upswing (CY2029-30), the market capitalizes ~$250M of EBITDA at ≥8x, the early-boom FY21 analog. The stock reached $93 in Mar-2021 on TTM adj. EBITDA of ~$190M.

Either way, **5x requires a new all-time high in price and market cap.**

---

## 6. Probabilities

**Scenario probabilities:** Bear 0.35 / Base 0.57 / Bull 0.08 (sum 1.00). Probability-weighted Y5 multiple ≈ 0.35 x 0.98 + 0.57 x 2.64 + 0.08 x 6.41 ≈ **2.4x**. That is attractive in expectation, but it is a left-skewed value case, not a 5-10x case.

**Adjustment chain for P5_touch (base rate → name-specific):**

| Step | Adjustment | Running P | Evidence |
|---|---|---|---|
| Outside view | Base rate for ≥5x touch in 60 months, $150M-5B start caps: 2.8%-7.9%, typical ~6%. Haircut for survivorship bias | **5.0%** | `05_calibration/base_rates.json` |
| Deep cyclical trough | **x1.6.** Price -78% from ATH. P/S at the 0th percentile of 5 years. TTM adj. EBITDA margin 7.9% vs 20.3-20.5% FY21-23, and GAAP EBITDA ~16-17% FY16-20, so mean reversion gives large operating leverage. MBUU's own history: 12.5% of 60-month windows touched ≥5x (2014-16 starts, max 7.7x). BC touched ≥5x from 35% of its ≥60%-drawdown starts (2008-09) | 8.0% | yfinance monthly; 8-K FY22/FY23; XBRL annual |
| Target above all-time high | **x0.6.** $100.95 > $93.00 ATH, requiring a ~$1.85-2.0B market cap (above the COVID-boom peak). The market paid only 4.0-4.6x adj. EBITDA at peak margins | 4.8% | yfinance; derived EV history |
| Near-term fundamentals deteriorating | **x0.8.** Q1T missed its guide range. FY27 guide superseded (H2-CY26 adj. EBITDA guide $27.3-29.3M). Malibu segment EBITDA -46%. SSI -11% (Jul-Sep 2026). PT cuts: B. Riley $30→$22, Baird $30→$24, Truist $34→$26. Director sold at $20.46 with no insider buys | 3.8% | 10-Q; 8-K; Q1T transcript; stockanalysis.com |
| Takeout optionality | **x1.05.** MasterCraft-Marine Products consolidation; 9% Pzena holder. But a ≥5x premium takeout is not credible, and the TRA accelerates on change of control | **4.0%** | finviz/GlobeNewswire; 13G/A |

**Scenario cross-check:**
- P5_touch: P(Bull) 0.08 x P(price ≥$100.95 at some point | Bull) ~0.45 (needs ≥8x on ~$250M of 2029 EBITDA; Bull Y3 is $99.15 at 8x and $112.09 at 9x) ≈ 3.6%, plus a ~0.4% tail from the Base and from M&A ≈ **4.0%**. Consistent.
- P5_terminal: base rate 0.9-5.9% (typical ~3.7%) x 1.6 x 0.6 x 0.8 ≈ 2.8%, then x0.9 because terminal value suffers more from cyclical multiple compression at peak margins ≈ 2.6%. Cross-check: P(Bull) 0.08 x P(Y5 multiple ≥ ~5.6x | Bull) ~0.4 ≈ 3.2%. Set at **3%** (≤ P(Bull) = 8%, as required since only the Bull reaches 5x at Y5).
- P10_touch: base rate 0.5-2.4% (typical ~1%) x 0.5. 10x needs ~$3.7B of equity, ~1.9x the ATH market cap and ~$400M EBITDA at 9x vs the $284M record. Result: **0.5%**.

| Output | Value |
|---|---|
| P5_touch | **0.04** |
| P5_terminal | **0.03** |
| P10_touch | **0.005** |

Ordering checks hold: P10_touch ≤ P5_touch and P5_terminal ≤ P5_touch. **The CIO bar (P5_touch > 50%) is missed by more than 10x.**

---

## 7. Variant Perception

**Consensus** (stockanalysis.com, fetched 2026-12-09):
- 11 analysts. Mixed "Buy" consensus label; individual ratings are a Hold/Buy mix. Average PT **$30.44**, median $28, low $22, high $40. yfinance shows the same $30.44 mean across 9 opinions.
- Recent actions:
  - Roth initiated at Hold (2026-12-07)
  - B. Riley Hold, PT $30→$22 (2026-11-06)
  - Baird Buy, PT $30→$24 (2026-11-06)
  - Truist Hold, PT $34→$26 (2026-10-23)
- Estimates: CY2026E revenue $1.03B and EPS $1.66 (non-GAAP); CY2027E revenue $1.12B and EPS $2.03 (the CY2027 figures are partially paywalled, so their confirmation is UNVERIFIED).

**What the bull says consensus misses:**
1. Consensus anchors on the 2024-26 trough. Adj. EBITDA margins of 18-20% held for eight years (FY16-FY23) before the dealer destock. Even partial reversion to 12.5% doubles EBITDA from TTM.
2. Saxdor is a structurally growing, tariff-advantaged (US-built) leg, still margin-diluted at 8% with a 10-11% target.
3. The Chubb bad-faith claim (up to ~$79M plus expenses) is an unmodeled cash option.
4. Leverage is modest (1.7x), the refinancing runs to 2031, and the $70M buyback authorization is large relative to the $402M market cap.

**What the bull must concede (where consensus may be right or even too high):**
- CY2027 EPS of $2.03 requires ~+20% vs the CY2026 run-rate. The company just withdrew its FY27 guide, and its Dec-quarter guide implies H2-CY26 adj. EBITDA of only ~$28M.
- The wake category (the Malibu segment, about half of segment EBITDA) is the weakest part of the market, with share gains in a shrinking category.
- Even a full margin recovery has historically been capitalized at ~4-5x EBITDA.

The variant view supports "cheap cyclical with ~2-2.6x base upside", **not** a 5-10x outcome.

---

## 8. Data Gaps & UNVERIFIED Items

- **Dealer inventory:** weeks-on-hand and absolute units are not disclosed (only the "low double-digit" YoY decline).
- **Market share:** wake/ski, sterndrive and outboard share percentages are not disclosed (UNVERIFIED).
- **Investor Day:** exact date (described as September 2025) and the official slides were not read. The mid-cycle figures ($1.3B/17.5% baseline; $1.5B/20%/>$200M FCF outperformance) come from third-party transcripts and summaries.
- **Consensus:** CY2027 consensus is partially paywalled; there is no consensus beyond CY2027. CY2027 adj. EBITDA consensus is UNVERIFIED.
- **Chubb litigation:** trial or decision timing and the recoverable amount are UNVERIFIED.
- **Share count detail:** point-in-time vested director RSUs (used the 294,319 weighted average); the RSA vs RSU split inside the 371,900 (RSAs may already be counted in outstanding Class A, so FD may be overstated by up to ~0.37M shares); and maximum payout counts for performance/market awards.
- **Earnout settlement form** (cash vs shares) is at the company's discretion. Share settlement at P0 at the maximum would add up to 4.17M shares (+20%).
- **Missing FY data:** FY24 adj. EBITDA was not retrieved (FY24 is excluded from the EV/EBITDA history). The Saxdor stand-alone CY2025 revenue (~$155M) is derived from the 10-K pro forma ($962.5M FY25 pro forma vs $807.6M reported) and is not separately disclosed.
- **Market data:** short-interest as-of date UNVERIFIED. YoY employee/hiring trend not retrieved.
- **Ownership:** the Twin Lions "activist" stake (2.6% or 5.67% per conflicting aggregators) is UNVERIFIED and not used.
- **Unread document:** the Q1T transcript was read via Motley Fool's rendering; the statementdog (Chinese machine translation) version was not used.
- **Model assumptions:** the Q4-2026 working-capital release is not modeled (opening net debt uses the Sep-30 actual). Recurring "non-recurring" adjustments (litigation, integration; ~$27M gap between FY26 GAAP and adj. EBITDA) are assumed to fade, which modestly flatters the modeled FCF.

---

## 9. Sources

**SEC EDGAR (CIK 1590976)**
- 10-Q, quarter ended 2026-09-30, acc. **0001590976-26-000078** (filed 2026-11-05): https://www.sec.gov/Archives/edgar/data/1590976/000159097626000078/mbuu-20260930.htm
- 8-K Ex-99.1, Q1T results and outlook, acc. **0001590976-26-000075** (2026-11-05): https://www.sec.gov/Archives/edgar/data/1590976/000159097626000075/exhibit991-q12027earningre.htm
- 10-K FY ended 2026-06-30, acc. **0001590976-26-000037** (filed 2026-08-27): https://www.sec.gov/Archives/edgar/data/1590976/000159097626000037/mbuu-20260630.htm
- 8-K/A Ex-99.1, Q4 FY26 results and FY27 guide (since superseded), acc. **0001590976-26-000042** (2026-08-31): https://www.sec.gov/Archives/edgar/data/1590976/000159097626000042/correctedex991-4q2026earni.htm
- 8-K Ex-99.1, Q2 FY26, acc. **0001590976-26-000005** (2026-02-05): https://www.sec.gov/Archives/edgar/data/1590976/000159097626000005/exhibit991-q22026earningre.htm
- 8-K Ex-99.1, Q4 FY22, acc. **0001590976-22-000048**: https://www.sec.gov/Archives/edgar/data/1590976/000159097622000048/exhibit991-4q2022earningre.htm
- 8-K Ex-99.1, Q4 FY23, acc. **0001590976-23-000064**: https://www.sec.gov/Archives/edgar/data/1590976/000159097623000064/exhibit991-4q2023earningre.htm
- 8-K, annual meeting and charter amendments, acc. **0001193125-26-447215** (2026-11-04)
- 8-K, SEC settlement in principle ($300K), acc. **0001590976-26-000081** (2026-11-27)
- XBRL companyfacts https://data.sec.gov/api/xbrl/companyfacts/CIK0001590976.json and submissions https://data.sec.gov/submissions/CIK0001590976.json (fetched 2026-12-09)
- Stage-1 pack: `01_screen/data/shortlist_enriched/MBUU.json`, `MBUU_press_release_scan.json`, `shortlist.json` (fetched 2026-12-09)

**Market data**
- IBKR `get_price_snapshot` conid 143541502, 2026-12-09 18:56:52 UTC (P0, 52-week stats)
- yfinance 1.8 (2026-12-09): MBUU/MCFT/BC `info` (EV/EBITDA, short interest, ownership, analyst mean), monthly price history (ATH, FY-end prices, own-history touch frequencies), `insider_transactions`
- `05_calibration/base_rates.json` (outside-view anchor)

**Web (accessed 2026-12-09)**
- Q1T call transcript (2026-11-05): https://www.fool.com/earnings/call-transcripts/2026/11/05/malibu-boats-mbuu-q1-2027-earnings-call-transcript/
- Q4 FY26 call transcript (2026-08-27): https://stockanalysis.com/stocks/mbuu/transcripts/654848-q4-2026/
- Consensus and analyst actions: https://stockanalysis.com/stocks/mbuu/forecast/
- Mid-cycle scenario summary (2025-10-30): https://www.investing.com/news/company-news/malibu-boats-q1-2026-slides-revenue-jumps-135-despite-market-headwinds-93CH-4320481
- MasterCraft–Marine Products closing (2026-05-15): https://finviz.com/news/354908/mastercraft-boat-holdings-inc-completes-acquisition-of-marine-products-corporation-creating-a-diversified-portfolio-of-leading-recreational-marine-brands and https://tradeonlytoday.com/?p=89388
- NMMA CSI awards (2026-02-12): https://www.globenewswire.com/news-release/2026/02/12/3237625/0/en/Malibu-Boats-Inc-Recognized-with-Five-NMMA-CSI-Awards-Across-Multiple-Brands.html
- Pzena 13G/A summary: https://www.stocktitan.net/sec-filings/MBUU/schedule-13g-a-malibu-boats-inc-amended-passive-investment-disclosure-999263814022.html
- Stage-1 triage sources: https://finviz.com/news/416687/malibu-boats-inc-announces-results-for-the-three-months-ended-september-30-2026 and https://finviz.com/news/386072/malibu-boats-inc-announces-fourth-quarter-and-full-year-fiscal-2026-results
