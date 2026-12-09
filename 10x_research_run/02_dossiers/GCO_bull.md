# GCO — Genesco Inc. — Stage-2 Bull Dossier (Archetype B)

## 0. Header

| Field | Value |
|---|---|
| Ticker / Company | GCO / Genesco Inc. (NYSE; CIK 18498; SIC 5661 Retail-Shoe Stores; fiscal year ends on the Saturday nearest Jan-31) |
| Archetype | B (depressed-margin recovery / re-rating) |
| **P0** | **$26.98**. Source: IBKR `get_price_snapshot` conid 7490 (SMART), status REALTIME, last-trade ts 1796840465 = **2026-12-09 18:21:05 UTC**. Bid/ask 26.85/26.92; prior close 26.91. yfinance cross-check: $26.89 (2026-12-09). |
| Price context | 52-week range $21.94 to $43.53; 13-week range $25.71 to $39.91 (IBKR misc_statistics, 2026-12-09). Close of $39.30 on 2026-11-04, so the stock is -31% in five weeks (yfinance daily). All-time monthly high $89.58 (Aug-2014, Lids era, ~24M shares). 2021 high $73.72 (yfinance, unadjusted; GCO pays no dividend). |
| 5x / 10x price | 5.0 x P0 = **$134.90**, which is 1.5x the all-time high. 10.0 x P0 = **$269.80**. |
| Date | 2026-12-09 |
| One-line thesis | A footwear retailer with $2.4B of sales valued at 0.14x EV/sales and 3.7x EV/adj. EBITDA (ex-leases), with a $40-50M cost program and a Journeys store-remodel program that could double the margin. That is a credible ~2x base case. A 5x needs margins above the 2021 stimulus-year record, a 25% shrink in the share count, and a multiple GCO has never been paid at peak earnings. **Honest answer: NO on 5-10x (P5_touch ≈ 3.5%).** |

---

## 1. Verified Financial Baseline

TTM = the four quarters ended 2026-10-31 (Q4 FY26 + Q1-Q3 FY27). The Q3 FY27 10-Q was **not yet filed** as of 2026-12-09 (latest EDGAR filing is the 8-K of 2026-12-03). Q3 balance-sheet and P&L figures therefore come from the 8-K Ex-99.1, and cash-flow figures stop at Q2.

| Metric | Value | Source | Period / date |
|---|---|---|---|
| Price (P0) | $26.98 | IBKR snapshot conid 7490 | 2026-12-09 18:21:05 UTC |
| Basic shares outstanding | **10,820,152** (cover count, which includes unvested restricted stock awards). In Q3 the company repurchased 351,583 shares (317,503 of them by 2026-09-09), part of it after the cover date, so the true count is likely 10.47M-10.82M. The upper bound is used here (conservative). | 10-Q Q2 FY27 cover, acc. 0001193125-26-387556; 8-K Ex-99.1, acc. 0001193125-26-485933 | 2026-08-28 / Q3 FY27 |
| Q3 weighted shares | Basic 10.311M / diluted 10.808M | 8-K Ex-99.1 (acc. 0001193125-26-485933) | 13 weeks to 2026-10-31 |
| Unvested RSAs (in the outstanding count) | 443,970 | 10-K FY26 Note 14, acc. 0001193125-26-123492 | 2026-01-31 |
| PSUs (unissued; range 0-200% of target) | 309,417 at target. FY27 grants are UNVERIFIED (Q3 10-Q pending). | 10-K FY26 Note 14 | 2026-01-31 |
| Employees' Subordinated Convertible Preferred | 28,495 shares, each convertible 1:1 into common (27,830 at FY-end) | 8-K Item 5.07, acc. 0001193125-26-312503; 10-K Note 10 | record date 2026-06-11 |
| Options / warrants / convertible debt / royalty financing | **None.** The 10-K equity note lists RSAs, RSUs and PSUs only. Debt is ABL revolver borrowings only. | 10-K Notes 8, 10, 14; 10-Q Note 5 | 2026-01-31 / 2026-08-01 |
| **Fully diluted shares (TSM at P0)** | **11.158M** = 10.820 + 0.309 PSU + 0.028 preferred. There are no options, so the treasury-stock method adds nothing further. | derived | 2026-12-09 |
| Market cap (basic / FD) | **$291.9M** / $301.0M | derived at P0 | 2026-12-09 |
| Cash (+ST investments) | **$31.7M** (no ST investments). FY-end seasonal peak was $105.4M on 2026-01-31. | 8-K Ex-99.1 balance sheet; 10-K | 2026-10-31 |
| Debt | **$77.6M** ($20.1M current + $57.6M LT). These are revolver borrowings under the BofA ABL "Credit Facility" (amended 2026-01-16) and the Schuh/Lloyds facility. No term loans, converts, royalty or synthetic-royalty financing. At Q2 the balance was only $15.8M (CAD revolver $9.1M + £5.0M UK revolver $6.7M); the jump is a seasonal inventory build plus buybacks. | 8-K Ex-99.1; 10-Q Note 5 | 2026-10-31 |
| Liquidity | ~$307M (cash + availability). ABL excess availability was $316.9M at Q2. | 8-K Ex-99.2 slide; 10-Q Note 5 | 2026-10-31 / 2026-08-01 |
| Operating lease liabilities (excluded from EV below) | **$623.1M** ($106.3M current + $516.8M LT), up from $524.2M a year earlier | 8-K Ex-99.1 balance sheet | 2026-10-31 |
| **Enterprise value (ex-leases)** | **$337.9M** basic / $347.0M FD = mkt cap + 77.6 - 31.7. Stage-1's $248.9M used the Q2 balance sheet and is stale. | derived | 2026-12-09 |
| EV incl. operating leases | $961.0M (yfinance `enterpriseValue` $946.5M) | derived; yfinance | 2026-12-09 |
| TTM revenue | **$2,414.6M** (+1.4% vs $2,382.1M prior TTM). FY27 guide is total sales about -3% (≈$2,362M; consensus $2,361.7M). | XBRL RevenueFromContractWithCustomerExcludingAssessedTax (Q4 FY26-Q2 FY27) + 8-K Q3 | TTM to 2026-10-31 |
| Q3 FY27 revenue | $597.8M (-3.0% YoY): Journeys $374.3M (-0.6%), Schuh $114.2M (-7.7%), J&M $82.1M (+1.2%), Genesco Brands $27.1M (-21.6%) | 8-K Ex-99.1 | Q3 FY27 |
| TTM gross margin | 47.7% GAAP; **46.9% adjusted**, which excludes $21.3M of IEEPA tariff refunds booked in COGS | XBRL GrossProfit + 8-K Sched. B | TTM to 2026-10-31 |
| TTM operating margin | GAAP **2.28%** ($55.0M). This includes +$21.3M tariff refunds, +$13.4M interchange-litigation gain and -$7.0M proxy-contest cost. **Adjusted 1.64% ($39.7M)** = Q4 FY26 adj. $55.9M + 9M FY27 adj. -$16.2M. | XBRL OperatingIncomeLoss; 8-K Sched. B (Q4 FY26 acc. 0001193125-26-094963; Q3 FY27) | TTM to 2026-10-31 |
| TTM adj. EBITDA | $91.7M (3.8%) = Q4 FY26 $69.0M + 9M FY27 $22.7M | 8-K Sched. B | TTM to 2026-10-31 |
| FY27 guidance | Adj. EPS $2.00-$2.40, "now expects mid-point" ($2.20). **Adj. operating income at the midpoint of $34-40M (≈$37M, ≈1.6% margin).** Comps -1% to -2%, cut from roughly flat. Tax 30%. | 8-K Ex-99.1 (2026-12-03) | FY ending 2027-01-30 |
| FCF | TTM to 2026-08-01: **$73.8M** (OCF $134.1M - capex $60.2M). This includes ≈$21.8M of tariff-refund cash and $13.4M of interchange-settlement cash, so **≈$39M ex one-offs**. FY26: $83.7M (OCF $145.8M - capex $62.1M). Q3 FY27: UNVERIFIED (10-Q pending). Net debt rose $87.3M in Q3 with $12.2M of buybacks, which implies Q3 FCF of ≈ -$75M vs -$31.5M in Q3 FY26 (derived estimate). | XBRL NetCashProvidedByUsedInOperatingActivities, PaymentsToAcquirePropertyPlantAndEquipment; 10-Q Note 7 | as stated |
| SBC % revenue | 0.49% ($11.9M TTM) | XBRL ShareBasedCompensation | TTM to 2026-08-01 |
| 3-yr share count CAGR | **-0.5%/yr** on diluted WASO (10.972M Q3 FY24 to 10.808M Q3 FY27). **-2.2%/yr** on cover counts (11,489,017 on 2023-11-24 to 10,820,152 on 2026-08-28). Longer view: diluted WASO fell from 14.509M (FY22) to 10.624M (FY26), -27%. | XBRL WeightedAverageNumberOfDilutedSharesOutstanding; dei:EntityCommonStockSharesOutstanding | 2023-2026 |
| Buyback capacity | $17.6M left on the June-2023 authorization; Q3 FY27 repurchases were 351,583 shares for $12.2M (≈$34.70/sh) | 8-K Ex-99.1 | 2026-10-31 |
| Valuation at P0 | EV/sales 0.14x; EV/TTM adj. EBITDA **3.7x**; EV/FY27E adj. EBIT 9.1x; P/E 12.3x on FY27 adj. EPS guide $2.20 and **10.2x** on FY28 consensus $2.64 | derived; consensus from yfinance `earnings_estimate` (3 analysts) | 2026-12-09 |
| Short interest | 1,131,948 shares = 11.5% of float (as of 2026-11-13) | yfinance `info` | fetched 2026-12-09 |
| Dividend | None (IBKR dividend yield 0.0%) | IBKR snapshot | 2026-12-09 |

---

## 2. SEC Filing & Unit-Economics Forensics

**Documents read:** the Q3 FY27 8-K Ex-99.1 and Ex-99.2 (acc. 0001193125-26-485933, 2026-12-03); the Q2 FY27 10-Q (acc. 0001193125-26-387556, filed 2026-09-10); the FY26 10-K (acc. 0001193125-26-123492, filed 2026-03-25); the Q4 FY26 8-K Ex-99.1/99.2 (acc. 0001193125-26-094963, 2026-03-06); the 2026 annual-meeting 8-K Item 5.07 (acc. 0001193125-26-312503); the Radoff/Jumana 13D/A (acc. 0000921895-26-001927, 2026-08-03); and the 8-K Item 5.02 of 2026-08-06 (acc. 0001193125-26-336643). Full transcript: **not obtained**. I used secondary call summaries: Motley Fool via Webull, and Panabee, which is AI-generated and flagged.

| Item | Finding | Source |
|---|---|---|
| Backlog / RPO / NRR | Not applicable (store and e-commerce retailer). There is no deferred-revenue or RPO disclosure of relevance. | n/a |
| Customer concentration | Retail sales go to consumers, with no customer ≥10% of revenue. Wholesale trade receivables only: one customer is 22%, one 13% and two 10% each of the trade AR balance. AR is $49.0M, so this is immaterial. | 10-K FY26 Item 7A |
| **Vendor concentration (the real concentration risk)** | Journeys and Schuh "sell primarily branded products from other companies". The FY26 10-K text I searched gives **no % of purchases from the top vendor**: UNVERIFIED. The 10-K names "our vendors with their own direct-to-consumer channels" as competitors. | 10-Q Note 8; 10-K Item 1 "Competition" |
| Segment mix (FY26) | Journeys $1,494.6M (61%), op. margin 4.0%. Schuh $500.0M, -0.9%. J&M $320.2M, 1.4%. Genesco Brands $121.2M, -0.1%. Corporate -$43.2M. | 10-K FY26 MD&A |
| Segment 9M FY27 (GAAP) | Journeys +$7.5M (0.8%). Schuh -$6.5M. J&M +$15.1M, of which $12.8M is tariff refund (adj. $2.4M). Brands +$10.3M, of which $8.5M is tariff refund (adj. $1.7M). Corporate -$22.7M. | 8-K Ex-99.1 |
| **Incremental margin** (last 4Q vs prior 4Q) | Revenue +$32.5M ($2,414.6M vs $2,382.1M). **Adjusted** op. income +$21.1M ($39.7M vs $18.6M), an incremental margin of **65%**. GAAP: +$42.9M, or 132%, inflated by $34.7M of tariff-refund and interchange one-offs. The adjusted gain comes from cost cuts and gross margin, not volume: S&A fell $6.9M YoY in Q3 on lower sales. | derived from XBRL + 8-K Sched. B |
| Quality of the 9M FY27 GAAP profit | 9M GAAP op. income of $3.7M includes $21.3M of tariff refunds and a $13.4M interchange gain, offset by $7.0M of proxy-contest costs and other items. **Adjusted 9M op. loss is -$16.2M** (vs -$29.3M). The adjusted tax rate is 6.5-6.9% for Q1-Q3 because of a valuation allowance; the full year trues up to ≈30%. | 8-K Ex-99.1 Sched. B |
| DSO | 7.5 days in Q3 FY27 vs 8.2 days in Q3 FY26 (AR $49.0M vs $55.8M). Benign. | derived, 8-K balance sheet |
| **Inventory** (red flag) | $595.2M, **+6.7% YoY**, against sales -3.0%. DIO on TTM COGS is **172 days vs 160 days** a year ago. Management says the increase is "primarily ... increased inventory at Journeys". Q4 now carries markdown risk, and Q4 guidance already implies lower Journeys sales. | 8-K Ex-99.1; derived |
| Comps trajectory (decelerating) | Journeys comps by quarter: Q4 FY26 +12%; Q2 FY27 +2%; Q3 FY27 +1%. 9M FY27 +2% (9M FY26 +8%). The FY27 Journeys sales outlook moved to a "low-single digit percentage decrease (vs previous low-single digit increase)". Schuh comps were -9% in Q2 and -6% in Q3, and the FY27 Schuh outlook is a "low-double digit % decrease". | 8-K Ex-99.1 / Ex-99.2 (Q3 FY27, Q4 FY26); 10-Q MD&A |
| Implied Q4 FY27 | FY adj. op. income $37M minus 9M -$16.2M gives ≈ **$53.2M** for Q4, vs **$55.9M** in Q4 FY26. A YoY decline is guided for the holiday quarter. | derived |
| Store base | 1,183 stores (-5% YoY), square footage -4%. 9M FY27: 9 opened, 62 closed. Journeys 919 / Schuh 109 / J&M 155. | 8-K Ex-99.1 |
| Journeys 4.0 remodels | 84 at the end of FY26. **156 to date** after Q3 FY27, with 26 in Q3 including 4 Kidz 4.0. The plan is to "double 4.0 store count" (≈180 by FY-end, ≈20% of fleet). Secondary source: a "20% first-year sales uplift". Remodel capex and payback are UNVERIFIED. Q3 capex was $23M, ≈95% of it on stores. | Ex-99.2 slides (Q4 FY26, Q3 FY27); Webull/Motley Fool summary |
| Cost program | $40-50M of savings between FY27 and FY29, "up to $20 million realized this year" (IT transformation, automation, AI) | 8-K Ex-99.1 (Q3 FY27) |
| Tariffs | The Supreme Court struck down IEEPA tariffs on 2026-02-20. GCO received $21.8M of refunds plus $0.7M of interest in Q2 FY27 (branded businesses only). **No further refunds are in guidance.** | 10-Q Note 7 |
| Leases | Operating lease liabilities are $623.1M, more than 2x the market cap, and up $99M YoY as remodels and relocations sign new terms. Occupancy is the main fixed cost behind both the upside (operating leverage) and the downside. | 8-K balance sheet |
| Governance | The Radoff/Jumana group (≈9.1%) lost its proxy contest on 2026-07-21: its nominees received ≈1.03M votes vs ≈8.4M for the company's nominees. The group disbanded on 2026-08-03, with Radoff holding 480,000 shares and Jumana 535,000. The equity-plan amendment passed only 5.14M to 4.30M. The CEO is also Board Chair. The proxy contest cost $7.0M. | 8-K 5.07; 13D/A acc. 0000921895-26-001927; 8-K Sched. B |
| Insider buying | Director G. Sandfort bought 2,958 shares at $33.80 on 2026-07-09 ($99,980). CFO J. Collins bought 295 shares at $33.84 on 2026-09-21 ($9,983). Both were token sizes and above P0. | yfinance insider_transactions (SEC Form 4 feed) |
| Management turnover | The Chief Strategy & Digital Officer moved to part-time on 2026-08-07 and retired on 2026-10-31. | 8-K 5.02, acc. 0001193125-26-336643 |

**Forensic verdict.** GCO's balance sheet is clean and seasonal, with no term debt or dilutive instruments. Its earnings quality is weak in FY27: GAAP is flattered by ≈$35M of one-offs, and the adjusted tax rate is artificially low until the Q4 true-up. Profit improvement is cost-driven, and the top line is decelerating. Inventory growth ahead of a guided-down Q4 is the most important near-term red flag.

---

## 3. The Nonlinear 1-5 Year Catalyst

GCO has no single binary catalyst. The upside is **operating leverage on a thin margin**: 1 point of operating margin on ≈$2.4B of sales is ≈$24M of EBIT, or ≈$1.60/share after 28% tax on 10.8M shares, which is ~6% of P0. The trackable inflections:

| # | Catalyst | Timing | KPI to track | Source / status |
|---|---|---|---|---|
| 1 | Q4 FY27 (holiday) results and **first FY28 guidance** | ~early Mar-2027 (Q4 FY26 was reported 2026-03-06; the 2027 date is UNVERIFIED) | FY27 adj. EPS vs $2.20 midpoint; FY28 EPS guide vs consensus $2.64 (down from $2.95 30 days ago); year-end inventory vs $434M at FY26 | 8-K Q3 FY27; yfinance eps_trend |
| 2 | $40-50M cost program (FY27-FY29) | FY27 up to $20M; balance in FY28-FY29 | S&A dollars YoY (Q3: -$6.9M); adj. op. margin toward 3% | 8-K Ex-99.1 Q3 FY27 |
| 3 | Journeys 4.0 fleet conversion (≈180 stores, ≈20% of fleet by FY27-end) and Kidz 4.0 test | FY28-FY29 cadence (UNVERIFIED) | Journeys comps (now +1%); sales per sq. ft.; remodel uplift ("20% first-year", secondary source) | Ex-99.2 slides |
| 4 | Schuh promotional reset | Lapping in H2 FY28 (Schuh comps -9%/-6% in Q2/Q3 FY27) | Schuh gross margin and op. margin (FY26 -0.9%; 9M FY27 -2.0%) | 8-K Ex-99.1 |
| 5 | Genesco Brands: Levi's license exit (expired May-2026) replaced by the Wrangler footwear license (Kontoor; first collection Fall-2026) | FY28 | Brands sales (Q3 -22%) returning to growth | 10-K FY26 Item 1 |
| 6 | Capital return | Ongoing; $17.6M authorization left | New authorization; share count below 10.0M | 8-K Ex-99.1 |
| 7 | Strategic / activist | 2027 annual meeting (mid-2027, UNVERIFIED) | Renewed activism (Radoff/Jumana still hold ≈9% combined, uncoordinated) or a sale process | 13D/A 2026-08-03 |

**What the market may be under-modeling.** Consensus FY28 EPS of $2.64 (3 analysts) implies EBIT of only ≈1.8% of sales ($2.64 × 10.8M shares ≈ $28.5M net income at 30% tax, ≈$43M EBIT on $2.41B). That gives little credit to the remaining $20-30M of cost-program savings from FY28 onward, or to Schuh lapping its promotional reset. If management keeps ~half of the program and Journeys comps hold low-single-digit positive, FY29-FY30 adj. EBIT of ≈$60-75M (2.5-3.0%) is plausible. That is the base case below, roughly 1.7-2.0x the stock. It is **not** a 5x catalyst.

**Mergers & acquisitions (checked, and it does not create 5x).** Recent sector deals: Dick's/Foot Locker closed 2025-09-08 at $24/share in cash or stock, EV ≈$2.5B, ≈6.1x FY2024 adjusted EBITDA per Dick's (finviz/PYMNTS). JD Sports/Hibbett closed 2024-07-25 at $87.50/share, EV $1,109M, a 21% premium (Hibbett 8-K/LSE RNS). A takeout of GCO at 5x P0 ($1.46B equity) would be ≈16x TTM adj. EBITDA. That is not credible against these comparables.

---

## 4. Moat & Competitive Reality

| Competitor | Overlap | Evidence |
|---|---|---|
| **Foot Locker / Kids Foot Locker / Champs (now part of Dick's Sporting Goods)** | Mall-based teen and kids sneaker retail in the U.S., the direct Journeys and Journeys Kidz overlap | DKS completed the acquisition on 2025-09-08 (finviz press release). DKS has a ~$11.6B market cap, 7.4% op. margin and EV/EBITDA 8.9x (yfinance, 2026-12-09). A far larger buyer now owns the most direct teen sneaker rival. |
| **JD Sports (incl. Hibbett in the U.S.)** | Schuh's main U.K. rival, plus U.S. athletic footwear through Hibbett | JD acquired Hibbett (2024-07-25, EV $1,109M). JD.L has a 7.0% op. margin and EV/EBITDA 5.8x (yfinance). |
| **Zumiez / vendors' DTC / family footwear (Caleres' Famous Footwear)** | Teen mall specialty; brand DTC; footwear chains | ZUMZ: op. margin 1.8%, EV/revenue 0.33x. CAL: op. margin 2.3%, fwd P/E 4.2x (yfinance). The 10-K names "our vendors with their own direct-to-consumer channels" as competitors. |

**Why a larger incumbent cannot crush them: honestly, it can.** Genesco mostly resells third-party brands. Its edge is curation for a specific teen (and increasingly female) customer, store experience (the 4.0 format) and allocation relationships with brands. Evidence that the edge is real today: Journeys comps of +9% in FY26 and nine straight positive quarters, plus management's claim of "outperforming the broader market and winning share" (Q3 FY27 release). Evidence that it is cyclical and not a moat: Journeys has a boom/bust history tied to fashion cycles. Company operating margin was -0.6% in FY24 against 6.4% in FY22 (XBRL). Comps have decelerated from +12% to +1% within three quarters.

**Teen brand data (context only).** Fall-2026 Piper Sandler teen-survey coverage (Retail Dive, SGB) reports Nike/Adidas/New Balance losing share of teen footwear mindshare while On, Birkenstock and Asics gain. Dating and figures are not fully verified. A fragmenting brand landscape modestly helps a multi-brand curator like Journeys.

**Supply chain.** Branded products are sourced by vendors, mostly overseas. J&M and Brands source from Bangladesh, Brazil, Cambodia, China, India, Italy, Pakistan, Peru, Portugal, Sri Lanka, Turkey and Vietnam (10-K). Tariff exposure is mainly through vendor pricing.

**Hiring trends / customer reviews:** UNVERIFIED (not researched). Headcount was ≈16,000 at 2026-01-31, about 70% part-time (10-K).

---

## 5. Reverse-Engineered Math Bridge (MANDATORY)

**Conventions:**
- Year 3 = FY ending ~2030-01-31 ("FY30", nearest Dec-2029). Year 5 = FY ending ~2032-01-31 ("FY32", nearest Dec-2031).
- Starting point: FY27E revenue $2,362M (guidance ≈-3% vs FY26 $2,436.1M; consensus $2,361.7M) and 10.82M shares.
- Margins are adjusted operating margins.
- EV excludes operating leases. Rent is expensed in EBIT/EBITDA, so EV/EBITDA ex-leases is internally consistent.
- Net cash is at fiscal year-end, the seasonal peak (FY26 year-end net cash was $102M; Q3 FY27 was net debt $46M).

**Exit-multiple justification: GCO's own history of EV/EBITDA ex-leases at fiscal year-end** (XBRL cash, debt, operating income and D&A; yfinance prices):

| Point | EV/EBITDA | Context |
|---|---|---|
| FY20 | 3.8x | 3.8% margin |
| FY22 | 2.9x | 6.4% stimulus-peak margin |
| 2021 high ($73.72) | 3.9x on FY22 EBITDA | P/E 9.3x on FY22 EPS of $7.92 |
| FY26 | 3.0x | |
| P0 | 3.7x on TTM adj. EBITDA | |

The market has **never** paid GCO more than ≈4x EBITDA or ≈9-10x earnings on good earnings. For peers, see the yfinance EV/EBITDA figures in section 4 (which include leases): DKS 8.9x, ASO 7.9x, JD 5.8x, CAL 9.2x. The Dick's/Foot Locker deal was ≈6.1x.

| Row | Bear Y3 (FY30) | Bear Y5 (FY32) | Base Y3 | Base Y5 | 10x-Bull Y3 | 10x-Bull Y5 |
|---|---|---|---|---|---|---|
| Revenue growth p.a. from FY27E | -1.5% | -1.5% | +1.0% | +1.0% | +3.5% | +3.5% |
| **Revenue ($M)** | 2,257 | 2,190 | 2,434 | 2,482 | 2,619 | 2,805 |
| Adj. operating margin | 0.5% | 0.0% | 2.5% | 3.0% | 5.5% | **7.0%** (above the 6.4% FY22 record) |
| EBIT / EBITDA ($M) | 11 / 63 | 0 / 52 | 61 / 116 | 74 / 129 | 144 / 204 | 196 / 256 |
| Interest / tax rate | $5M / 28% | $5M / 28% | $3M / 28% | $3M / 28% | $2M / 27% | $2M / 27% |
| **Net income ($M)** | 4.5 | -5.0 | 41.6 | 51.5 | 103.7 | 141.9 |
| FCF ($M) (NI + D&A - capex) / FCF margin | 11.5 / 0.5% | 2.0 / 0.1% | 36.6 / 1.5% | 46.5 / 1.9% | 93.7 / 3.6% | 131.9 / 4.7% |
| Share-count change p.a. (SBC ≈0.5% dilution net of buybacks; no converts/warrants; no raise assumed) | -0.5% | -0.5% | -3% | -3% | -6% (≈$40-90M/yr of buybacks) | -6% |
| **Diluted shares (M)** | 10.66 | 10.55 | 9.88 | 9.29 | 8.99 | 7.94 |
| EPS | $0.42 | -$0.47 | $4.22 | $5.54 | $11.54 | $17.87 |
| Exit EV/EBITDA (ex-leases) | 3.0x (FY26 trough) | 3.0x | 3.5x (own mid-range) | 3.5x | 5.0x (above any level GCO has been paid since at least FY20) | 5.0x |
| EV ($M) | 190 | 156 | 405 | 453 | 1,020 | 1,282 |
| + Net cash at FY-end ($M) | 20 | 0 | 60 | 60 | 100 | 100 |
| **Equity value ($M)** | 210 | 156 | 465 | 513 | 1,120 | 1,382 |
| **Implied share price** | **$19.69** | **$14.78** | **$47.13** | **$55.23** | **$124.64** | **$174.02** |
| Implied P/E (sanity check) | n.m. | n.m. | 11.2x | 10.0x | 10.8x | 9.7x |
| **Multiple of P0 ($26.98)** | **0.73x** | **0.55x** | **1.75x** | **2.05x** | **4.62x** | **6.45x** |

**Scenario assumptions in words:**
- **Bear.** Journeys' fashion cycle rolls over (comps already slowing to +1%), Schuh and Brands keep shrinking, and wage and occupancy inflation absorbs the cost program. Margins return to the FY24-FY26 range of -0.6% to 1.1%.
- **Base.** About half of the $40-50M cost program is retained. Low-single-digit comps offset store closures. Margin recovers to 2.5-3.0%, still below FY20 (3.8%) and FY23 (3.9%). Buybacks run about 3%/yr.
- **Bull.** The 4.0 fleet drives mid-single-digit comps, Schuh recovers to full-price margins, Wrangler scales, the cost program is fully retained, and gross margin rises ~100bp. Margin reaches 7%, a new record without stimulus. Aggressive buybacks retire 6%/yr, and the market pays a record 5x EBITDA.

**Even the "10x-bull" does not reach 10x.** It reaches ≈4.6x at Y3 and ≈6.5x at Y5.

**What MUST be true for 10x ($269.80; ≈$2.14B equity on ≈7.9M shares, EV ≈$2.04B):** one of the following.
- (a) Adj. EBITDA of ≈$255M (7% EBIT margin on $2.8B) **and** an 8x EV/EBITDA multiple, about 2x the highest GCO has been paid.
- (b) A 12-14% EBIT margin at 5x, which is Buckle/Boot Barn-type economics (BKE op. margin 20.6% and BOOT 13.1% per yfinance) for a reseller of third-party sneakers in malls.

In both cases GCO would also need a ~27% share-count reduction. No verified evidence supports any of these. **10x is effectively out of reach.**

**Minimum conditions for 5x ($134.90; ≈$1.07B equity at 7.9M shares, or ≈$1.46B at today's count), all at once:**
1. Adj. operating margin of **≥5.5-6.5% on ≥$2.6-2.8B revenue** (EBITDA ≈$195-245M), vs 1.6% guided for FY27 and a 6.4% continuing-operations record set in a stimulus year.
2. **Share count ≤ ~8M**, about -26%, through ≈$300M+ of cumulative buybacks.
3. **Exit multiple ≥4-5x EV/EBITDA** (≈10x+ P/E) sustained at peak earnings, which GCO has never been granted (FY22: 2.9x).
4. Year-end net cash of ≥$100M and no lease-driven impairment cycle.

---

## 6. Probabilities

**Scenario probabilities: Bear 0.35 / Base 0.58 / Bull 0.07 (sum 1.00).** The probability-weighted Y5 multiple is ≈1.8x, at the top of the outside-view median range of 1.1-1.8x. It is driven by the base case, not by a 5x path.

**Adjustment chain** (outside-view anchor from `05_calibration/base_rates.json`, $150M-$5B start caps, survivor-biased upward):
- **P5_touch.** Base rate is ~6% (range 2.8-7.9%).
  - **× 0.5.** GCO is a mature, no-growth mall retailer: revenue went from $2,422M in FY22 to ≈$2,362M in FY27E (XBRL/guidance). A 5x needs operating margins *above* the continuing-ops record (6.4% in stimulus-year FY22) and a multiple the market has never granted at peak earnings (2.9-3.9x EBITDA). Its all-time high, $89.58, is only 3.3x P0.
  - **× 1.2.** The upside optionality is real and name-specific. Operating leverage is extreme: 1pt of margin ≈ 6% of the market cap in annual EPS. The share base is small (10.8M) and the company has a proven buyback habit (diluted shares -27% from FY22 to FY26). There is a funded $40-50M cost program, the stock is depressed (-31% in five weeks, 11.5% short interest), and the balance sheet is clean (no term debt; ≈$307M liquidity).
  - **M&A adds nothing.** A 5x takeout would be ≈16x TTM adj. EBITDA vs Dick's/Foot Locker at 6.1x.
  - Result: 6% × 0.5 × 1.2 ≈ **3.6%, rounded to 3.5%**.
  - Cross-check from scenarios: P(bull regime) 0.07 × P(touch 5x | bull) ≈0.5 (it needs the market to award ≥4.5x EBITDA at peak) ≈ 3.5%, plus ≈0.2% from base-regime spikes ≈ 3.7%. Consistent.
- **P5_terminal.** Base rate is ~2.5% (range 0.9-5.9%). × 0.5 × 1.2 ≈ 1.5%. Scenario cross-check: 0.07 × P(≥5x at FY32 | bull) ≈0.3 ≈ 2.1%. **Set at 2.0%** (≤ P(bull) = 7%, ≤ P5_touch).
- **P10_touch.** Base rate is ~1.5% (range 0.5-2.4%). × 0.25, because 10x needs record margins *and* roughly double GCO's highest-ever multiple, and the bull point estimate itself tops out at 6.5x. Result ≈ **0.4%**.

| Measure | Value |
|---|---|
| **P5_touch** | **3.5%** |
| **P5_terminal** | **2.0%** |
| **P10_touch** | **0.4%** |

The CIO bar is P5_touch > 50%. GCO fails it by an order of magnitude.

---

## 7. Variant Perception

- **Consensus.** yfinance (3 analysts, 2026-12-09): FY27 EPS $2.20, FY28 $2.64 (cut from $2.95 30 days ago), FY28 revenue $2.41B (+2.0%). Mean target $31 (range $30-33), rating "hold". No sell-side reports were read, so detailed estimates beyond these are UNVERIFIED.
- **What consensus may miss (bull view).** FY28 consensus implies only ≈1.8% EBIT margin. It appears to give little credit to the remaining $20-30M of cost-program savings, Schuh lapping its promotional reset, or the Wrangler ramp replacing the Levi's exit. Sentiment is washed out after a guide-down quarter: -31% from the 2026-11-04 close, 11.5% short interest. On base-case FY30 EPS of ≈$4.2, P0 is ≈6.4x earnings.
- **What consensus is probably right about.** The margin improvement is cost-led and the top line is decelerating: Journeys comps went from +12% to +1%, and Q4 guidance implies YoY adj. EBIT down. Inventory is +6.7% against sales -3%. GAAP FY27 is flattered by ≈$35M of one-offs. Lease liabilities of $623M make the equity a levered bet on mall traffic. Above all, **GCO has never been re-rated at peak earnings**: 2.9x EBITDA and 9.3x P/E at the FY22 peak.
- **Net.** The variant view supports a "cheap, ~2x if execution holds" thesis. It does **not** support a 5-10x thesis.

---

## 8. Data Gaps and UNVERIFIED Items

1. **The Q3 FY27 10-Q is not filed.** Q3 cash flow, period-end share count after the 351,583-share buyback, FY27 PSU/RSA grants and the lease footnote are missing. The Q3 FCF of ≈-$75M is a derived estimate from the net-debt change.
2. **Vendor concentration** (% of purchases from Nike or other top brands) was not found in the FY26 10-K: UNVERIFIED.
3. **The Q3 FY27 call transcript** was not obtained in full. Remodel economics ("20% first-year sales uplift") come from a secondary summary (Webull/Motley Fool), and Panabee is AI-generated. Remodel cost and payback are UNVERIFIED.
4. **Q4 FY27 / FY28-guidance date** (assumed early Mar-2027 based on the 2026-03-06 precedent) is UNVERIFIED.
5. **Hiring trends and customer reviews:** not researched (UNVERIFIED).
6. **Peer EV/EBITDA figures** are yfinance `enterpriseToEbitda`, whose definitions (lease treatment) differ from the ex-lease GCO metric. They are used only directionally. The Foot Locker premium (~86-87% per Bloomberg) is UNVERIFIED. Hibbett EV/sales is not computed (revenue not verified).
7. **The teen-survey brand data** (Fall-2026 Piper Sandler via Retail Dive/SGB) has dating and figures that are not fully confirmed.
8. **The basic share count** uses the 2026-08-28 cover (10,820,152), an upper bound. The true 2026-10-31 count is likely lower by up to 351,583 shares.
9. **Stage-1 corrections.**
   - Stage-1's EV ($248.9M) and net cash ($41.3M) used the Q2 balance sheet. At Q3, EV is $337.9M with net debt of $46.0M.
   - Stage-1's 7.6x "ceiling" assumed the 6.4% FY22 stimulus-year margin and a 12x EV/EBIT. GCO has never sustained either.
10. **FY27 adjusted tax rate** of 6.5-6.9% (Q1-Q3) is a valuation-allowance artifact. The full year is guided at ≈30%. My model uses 27-28%.

---

## 9. Sources

**SEC EDGAR (CIK 18498):**
- 8-K, Q3 FY27 results, Ex-99.1 and Ex-99.2: acc. **0001193125-26-485933**, filed 2026-12-03. https://www.sec.gov/Archives/edgar/data/18498/000119312526485933/gco-ex99_1.htm and https://www.sec.gov/Archives/edgar/data/18498/000119312526485933/gco-ex99_2.htm
- 10-Q, Q2 FY27 (period 2026-08-01): acc. **0001193125-26-387556**, filed 2026-09-10. https://www.sec.gov/Archives/edgar/data/18498/000119312526387556/gco-20260801.htm
- 8-K, Q2 FY27 results: acc. 0001193125-26-381023, filed 2026-09-03 (via Stage-1 press-release scan).
- 10-K, FY26 (period 2026-01-31): acc. **0001193125-26-123492**, filed 2026-03-25. https://www.sec.gov/Archives/edgar/data/18498/000119312526123492/gco-20260131.htm
- 8-K, Q4 FY26 results, Ex-99.1 and Ex-99.2: acc. **0001193125-26-094963**, filed 2026-03-06.
- 8-K Item 5.07, annual-meeting vote: acc. **0001193125-26-312503**, filed 2026-07-22.
- 8-K Item 5.02, officer transition: acc. 0001193125-26-336643, filed 2026-08-06.
- Schedule 13D/A (Radoff / Jumana Capital): acc. **0000921895-26-001927**, filed 2026-08-03.
- XBRL companyfacts: https://data.sec.gov/api/xbrl/companyfacts/CIK0000018498.json (fetched 2026-12-09). Submissions: https://data.sec.gov/submissions/CIK0000018498.json

**Market data:**
- IBKR `get_price_snapshot` conid 7490, 2026-12-09 18:21:05 UTC (last, bid/ask, prior close, misc_statistics, dividend yield).
- yfinance (fetched 2026-12-09): `info` (shares, short interest, analyst targets), `earnings_estimate` / `revenue_estimate` / `eps_trend`, monthly and daily price history, `insider_transactions`, peer `info` (CAL, DBI, ZUMZ, BKE, BOOT, DKS, ASO, JD.L, AEO, URBN, TLYS).

**Web:**
- Motley Fool summary via Webull: https://www.webull.com/news/16032299817903104 (Q3 FY27 call, 2026-12-03)
- Panabee (AI-generated, flagged): https://www.panabee.com/news/genesco-earnings-q3-2027
- Stage-1 triage sources: https://finviz.com/news/429561/genesco-inc-reports-fiscal-2027-third-quarter-results ; https://fashionunited.com/news/business/genesco-grows-third-quarter-profit-despite-lower-sales/2026120376118
- Proxy contest: https://fashionunited.com/news/retail/all-three-proxy-advisory-firms-side-with-genesco-ahead-of-july-21-vote/2026071473473 ; https://www.barchart.com/story/news/3041029/the-radoff-jumana-group-releases-presentation-detailing-how-the-genesco-inc-board-of-directors-appears-to-be-beholden-to-chair-president-ceo-and-interim-cfo-mimi-vaughn
- Dick's/Foot Locker: https://finviz.com/news/159836/dicks-sporting-goods-completes-acquisition-of-foot-locker ; https://www.pymnts.com/acquisitions/2025/dicks-secures-2-4-billion-foot-locker-acquisition/
- JD/Hibbett: https://www.londonstockexchange.com/news-article/JD./completion-of-the-acquisition-of-hibbett-inc/16586934 ; https://www.sec.gov/Archives/edgar/data/1017480/000114036124021177/ef20027424_ex99-1.htm
- Teen survey (context only): https://retaildive.com/news/teen-spending-grows-trade-athletic-apparel-fashion-piper-sandler/833565 ; https://sgbonline.com/piper-sandler-teen-survey-finds-on-overtaking-hoka-in-popularity-nikes-erosion-stabilizing/

**Workspace inputs:** `01_screen/shortlist.json` (GCO entry), `01_screen/data/shortlist_enriched/GCO.json`, `GCO_press_release_scan.json`, `01_screen/data/triage/web_notes.json`, `01_screen/screen_report.md` §4-5, `05_calibration/base_rates.json`. Scratch calculations: `/tmp/claude-0/s/834364320345/scratchpad/GCO/bridge_final.txt`.
