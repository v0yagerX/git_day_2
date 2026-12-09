# LEGN: Legend Biotech Corporation. Stage-2 Bull Dossier (Archetype A)

## 0. Header

| Field | Value |
|---|---|
| Ticker | LEGN (Nasdaq ADS; **1 ADS = 2 ordinary shares**, per the FY2025 20-F cover, acc. 0001801198-26-000008) |
| Company | Legend Biotech Corporation (Cayman Islands; HQ Bridgewater, NJ) |
| Archetype | A (commercial-stage grower passing a profitability inflection) |
| **P0** | **$16.84 per ADS**, IBKR `get_price_snapshot` conid 425569443 (SMART), status REALTIME, last-trade timestamp **2026-12-09 18:03:04 UTC**, bid/ask 16.84/16.86, prior close 16.88. IBKR misc stats: 52-week high 37.50, 52-week low 15.145. |
| 5x / 10x price | $84.20 / $168.40 per ADS. The all-time high close is **$76.50 (2023-07-28)** per yfinance full history, so **5x P0 is 10% above the all-time high**. |
| Date | 2026-12-09 |
| Analyst role | Stage-2 bull-case forensic analyst. The brief is the strongest *honest* bull case. |

**One-line thesis:** The market prices Legend's 50% share of Carvykti, a ~$2.8B run-rate CAR-T, at an EV of only ~$2.46B (1.8x TTM sales) after US growth slowed to +19%. If earlier-line and ex-US uptake plus frontline data (CARTITUDE-5, earliest 2027) push Carvykti toward or above management's "$5B+" peak, and a J&J take-out or in-vivo pipeline adds value, the stock can plausibly re-rate 2-3x. **5x requires Carvykti roughly at or above $5B by 2029 *plus* a ~20x EBIT multiple. 10x requires ~$7-8B Carvykti sales by 2031. Neither is the base case, and P5_touch is about 6.5% (far below the 50% bar).**

---

## 1. Verified Financial Baseline

Note on periods. Legend is a foreign private issuer (IFRS, 6-K quarterly). Here TTM means Q4-25 + Q1-26 + Q2-26 + Q3-26. Q4-25 = FY2025 (20-F) minus 9M-2025 (Q3-25 6-K XBRL). All $ are in millions unless stated.

| Metric | Value | Source | Period / date |
|---|---|---|---|
| Price (P0) | $16.84 / ADS | IBKR snapshot conid 425569443 | 2026-12-09 18:03:04 UTC |
| Basic shares | 387,938,033 ordinary = **193.97M ADS** | Q3-26 6-K note 11 (acc. 0001801198-26-000026); yfinance `sharesOutstanding` 193,969,017 agrees | 2026-09-30 |
| Market cap (basic) | **$3,266M** | 193.97M x $16.84 | P0 |
| Fully diluted shares (IAS 33 treasury method) | **400.3M ordinary = 200.15M ADS** | Q3-26 6-K note 5: diluted weighted-average shares (TSM, options + RSUs) | Q3-26 (3 mo.) |
| Dilutive instruments detail | Options 3.597M ord, WAEP **$11.769/ord** (=$23.54/ADS, mostly out of the money at P0 of $8.42/ord), range $0.5-$31.4; RSUs 6.544M ord (zero strike, fully dilutive). Together 10.14M ord. **No warrants, no converts.** 20-F Item 12B: warrants "Not Applicable". | 20-F FY25 notes 20-21 / EPS note; XBRL `NumberOfOutstandingShareOptions` | 2025-12-31 |
| New dilution capacity | S-8 registers **19.1M additional ordinary shares** (4.9% of basic) under the RSU Plan | S-8 acc. 0001171843-26-006498 | filed 2026-10-07 |
| Market cap (fully diluted) | $3,371M | 200.15M x $16.84 | P0 |
| Cash + time deposits | **$852.5M** (cash 460.7 + time deposits 391.8) | Q3-26 6-K balance sheet | 2026-09-30 |
| Debt | **$44.1M** Janssen "collaboration interest-bearing advanced funding" (principal 12.6 + accrued interest 31.5; SOFR+2.5%, 7.49% effective). Fully current; management expects Janssen to recoup it within 12 months. No converts, term loans, or royalty/synthetic-royalty financing found. Lease liabilities are $123.3M (11.8 current + 111.5 non-current), shown separately. | Q3-26 6-K note 10 and balance sheet | 2026-09-30 |
| Enterprise value | **$2,458M** ex-leases ($2,581M incl. leases) | mkt cap + 44.1 - 852.5 | P0 / 2026-09-30 |
| EV / TTM revenue | 1.81x (1.46x on FY27 consensus revenue of $1,679M) | derived; consensus from yfinance `revenue_estimate` | 2026-12-09 |
| TTM revenue | **$1,358.5M** (Q4-25 306.4 + Q1-26 305.1 + Q2-26 387.5 + Q3-26 359.5) | 20-F FY25 XBRL `Revenue` 1,028.9 minus 9M-25 722.5; Q1/Q2/Q3-26 6-Ks | TTM to 2026-09-30 |
| TTM revenue growth | **+49.4%** vs prior TTM of $909.0M. Stage-1's 64% was FY25 vs FY24. | XBRL `Revenue` (FY24 627.2, 9M-24 440.7) | TTM to 2026-09-30 |
| Includes one-offs | Q2-26 included a **$56.0M Janssen milestone** (European approvals) | Q2-26 6-K MD&A; Q1-26 6-K subsequent-event note | Q2-26 |
| Carvykti net trade sales (J&J-booked, 100% basis) | Q4-25 $555M; Q1-26 $597M (+62%); Q2-26 $657M (+50%); Q3-26 $710M (+36%; US $472M +19%, ex-US $238M +86%). TTM **$2,519M** | Company PRs in 6-Ks (Mar-10, May-12, Aug-11, Nov-10-2026); US/ex-US split from Q3 call transcript | as stated |
| Legend share of Carvykti | Collaboration revenue / NTS = 49.7% (Q3-26), 49.6% (Q2-26), 50.0% (Q1-26). The 50/50 split ex-Greater China is per the 20-F. | derived | 2026 |
| Gross margin | TTM **57.3%** (total revenue less cost of collaboration and license revenue). Collaboration GM: Q3-26 58.4%; 9M-26 53.1% (Q1-26 had one-time capacity-expansion and depreciation costs). Management guided Q4-26 to the "high-50%" range (transcript). | 6-Ks; XBRL `CostOfSales` | TTM / Q3-26 |
| Operating margin | TTM **2.6%** (OI $35.1M). Ex the $24M one-time SBC forfeiture credit (Q3-26) and the $56M milestone (Q2-26) it is **-3.4%**. Q3-26 reported 13.0%; ex-credit about 6.3%. | 6-Ks; credit size from Q3-26 call transcript (Mitrade) | TTM / Q3-26 |
| Net income | TTM -$0.2M (Q4-25 -30.8; 9M-26 +30.6) | XBRL `ProfitLoss`; Q3-26 6-K | TTM |
| FCF | TTM OCF -$154.1M less PP&E capex $33.0M = **-$187.1M**. OCF is depressed by **$196.1M of non-cash offsets** of profit-share receivables against the Janssen advance (debt repayment routed through working capital). Adjusted for those offsets, TTM FCF is **about +$9M**. A further $46.6M of "prepayment to collaborator for collaboration assets" (investing) fell in 9M-26. | Q3-26 6-K cash flow; XBRL `CashFlowsFromUsedInOperatingActivities`, `PurchaseOfPropertyPlant...` | TTM |
| SBC % revenue | TTM SBC $42.0M = **3.1%**. Ex the -$24M credit, about $66M = **4.9%**. Q3-26 SBC was **-$9.6M** (reversal). | XBRL `ExpenseFromSharebasedPaymentTransactionsWithEmployees` (FY25 64.6, 9M-25 49.66); Q3-26 6-K ANI reconciliation | TTM |
| 3-year share count CAGR | **+2.2%/yr** (basic weighted average: Q3-23 about 363.3M to Q3-26 387.6M). Issued shares: 363.82M (2023-12-31) to 387.94M (2026-09-30) = +2.4%/yr. Includes the June-2026 offering of 15.4M ordinary at $29.35/ADS (net $211.6M). | XBRL `WeightedAverageShares`; 20-F note 19; Q3-26 note 11 | 2023-2026 |
| Ownership | GenScript 174.5M ordinary (47.2% at Feb-2026; about **45.0%** after the June offering). AquaPoint L.P. **8.2% (in official liquidation, so a block overhang)**. FMR 13.1%. | 20-F Item 7A | 2026-02-15 |
| Employees | ~3,300 (Q3-26 PR) vs 2,965 (2025-12-31) and 2,609 (2024-12-31) | Q3-26 PR; 20-F Item 6D | as stated |

**Stage-1 data corrections.** (a) The `RevenueFromContractsWithCustomers` quarterly series in `LEGN.json` captures only license revenue, so its quarterly YoY values are artifacts. Use the `Revenue` tag. (b) The Stage-1 debt of $319.1M is stale: it was the YE-2025 Janssen advance, which is now $44.1M after $285.4M of recoupment in 9M-26. (c) Stage-1 cash omitted time deposits. (d) The **Stage-1 12.9x ceiling assumed 40%/yr growth to ~$7.3B Legend revenue in Y5. That implies Carvykti at ~$14.6B, about 3x management's own "$5B+" peak ambition, so it is not credible.**

---

## 2. SEC filing and unit-economics forensics

Sources: Q3-26 6-K (Ex. 99.1 earnings PR, Ex. 99.2 IFRS interim statements, Ex. 99.3 MD&A; acc. 0001801198-26-000026, filed 2026-11-10); Q1/Q2-26 6-Ks; FY25 20-F; Q3-26 call transcript (Motley Fool text reproduced at mitrade.com, 2026-11-11).

- **Business model.** Legend books 50% of Carvykti collaboration sales (ex-Greater China) as "collaboration revenue", together with 50% of collaboration COGS and shared opex. Greater China is 70/30 in Legend's favour. Janssen books sales and runs ex-China commercialization (20-F Item 4). Legend's economics are therefore *structurally capped at ~half* of the asset.
- **Backlog / RPO / net dollar retention.** Not applicable. Product revenue is recognized at a point in time (Q3-26 note 3: $352.9M point-in-time vs $6.6M over time, which is the Novartis license). Contract liabilities fell from $11.3M (YE25) to $0 (Q3-26).
- **Customer concentration.** About **98.2%** of 9M-26 revenue comes from Janssen: collaboration $977.7M plus the Janssen license/milestone line $55.7M, out of $1,052.1M. The remainder is mainly the Novartis LB2102 license ($17.0M, declining). This is single-counterparty, single-product dependence.
- **Incremental margin (TTM vs prior TTM).** Delta OI is +$231.2M on delta revenue of +$449.5M, an incremental margin of **51%**. Excluding the $56M milestone (100% margin) and the $24M SBC credit, it is about **38%**. That is healthy operating leverage, but the absolute level is still low: TTM underlying operating margin is about -3% and the Q3-26 run-rate is about +6%.
- **Gross-margin trajectory.** Collaboration GM was 58.4% in Q3-26 vs 56.8% in Q3-25 (1-113.2/261.8) and 41.2% in Q1-26 (one-time capacity costs). Management attributed Q3 to "manufacturing efficiencies" and guided Q4 to the high-50s (transcript).
- **Opex.** R&D fell 16% YoY in Q3-26 ($95.3M) as cilta-cel Phase 3 dosing ended. Spend is shifting to in-vivo CAR-T. S&D +5% ($55.0M). G&A $14.8M includes the forfeiture credit. Run-rate opex ex-credit is about $189M per quarter, or about $756M per year.
- **Collaboration-receivable "DSO".** Other collaboration receivables / quarterly collaboration revenue went from ~75 days (YE25: $227.8M / $277.6M) to ~54 days (Q3-26: $205.8M / $353.2M). Trade receivables are $0. The improvement partly reflects non-cash netting against the Janssen advance.
- **Inventory days.** Collaboration inventories / quarterly cost of collaboration revenue: ~25 days (YE25), ~28 days (Q2-26), ~25 days (Q3-26). Stable. The inventory reserve fell from $18.7M to $14.7M.
- **Cash conversion inflection (verified).** The Janssen funding advance (principal $250M plus interest) is recouped from Legend's profit share. $285.4M was recouped in 9M-26 ($196.1M non-cash, $89.3M cash), leaving $44.1M expected within 12 months. **From about 2027, Legend's profit share should convert to cash** instead of retiring Janssen debt. This is a real, under-appreciated FCF step-up, although it is roughly $50-100M per year in magnitude, not transformational.
- **Tax.** 9M-26 tax was $21.2M on $51.8M pre-tax (41%), because of US/Belgium/PRC taxable income and an unsigned PRC advance pricing agreement (note 9). The outcome "may result in a tax liability that is materially different." This is a risk to NI-based valuation.
- **Liquidity.** Management states cash plus operating cash flow covers needs for 12+ months. Financing nonetheless came via the June-2026 offering at $29.35/ADS. The S-8 adds RSU capacity.

---

## 3. The nonlinear 1-5 year catalysts (dated or trackable)

| # | Catalyst | Date / window | Why it could be mispriced | Source |
|---|---|---|---|---|
| 1 | ASH 2026: 7 presentations, including **LB2501 in-vivo CD19/CD20 CAR-T** first-in-human data (19 pts; DL2 100% ORR/CR per call) | **Dec 12-15, 2026** | First proof that Legend has a next-gen (in-vivo) platform. That would make it more than a one-asset ex-vivo company. | 6-K acc. 0001171843-26-007100 (2026-11-04); Q3-26 call transcript |
| 2 | **Anito-cel (Gilead/Kite) PDUFA**, 4L+ RRMM | **Dec 23, 2026** | Negative catalyst risk: first new BCMA CAR-T competitor, backed by Gilead after its $7.8B Arcellx deal. A clean label could deepen the derating. A restrictive label or delay is a bull relief event. | Gilead PR 2026-02-23 |
| 3 | Janssen advance fully recouped, so profit share turns to cash | Within 12 months of 2026-09-30 | FCF step-up in 2027 that sits outside reported OCF optics | Q3-26 6-K note 10 |
| 4 | **2L/3L mix shift.** US apheresis from 2L/3L patients rose to 50% (Q3-26), from 41% (Q1-26) and 29% (Q1-25). NCCN (2026) now recommends T-cell-therapy-center referral at first relapse and prefers CAR-T over TCEs when both are viable. | Quarterly | Earlier-line patients carry longer duration benefit and a larger pool (only 15-20% of 2L/3L patients are BCMA-exposed, per call). The market is extrapolating the Q3 US slowdown. | Q3-26 PR; call transcript |
| 5 | **CARTITUDE-5** (frontline, transplant not intended; VRd then cilta-cel vs VRd then Rd), event-driven | "Soonest ... in 2027" (call). CARTITUDE-6 (transplant-eligible, ~750 pts, vs ASCT) follows; an MRD early read is being explored. | A positive frontline PFS readout opens the newly-diagnosed market (~3/4 of NDMM is transplant-ineligible or deferred, per call). This is the only verified catalyst large enough to move NTS toward the bull path. | Q3-26 call; J&J Medical Connect (status: active, not recruiting; results not published as of 2026-10-20); 20-F |
| 6 | Ex-US launches (20 markets; Germany, Spain, Italy driving +86% ex-US) | 2027-2028 | Management flagged OUS launch *delays* as a reason 2027 consensus sits at the high end, so this cuts both ways. | Q3-26 call |
| 7 | Remaining Janssen milestones: up to $1.35B total; $415M received through 2025 plus $56M in 2026, leaving **up to ~$879M nominal** | Event-based | Lumpy, high-margin cash. Trigger conditions are not verified (see data gaps). | 20-F Item 4; Q2-26 6-K |
| 8 | Strategic: J&J (or another acquirer) buys Legend to remove the 50/50 split | Untimed | Gilead paid **$7.8B (68% premium) for Arcellx** to own an *unapproved* BCMA CAR-T outright (closed 2026-04-28). Legend's EV is $2.46B. A July-2024 takeover-bid report was **never confirmed**. GenScript (~45%) must consent. | Gilead PRs 2026-02-23 / 2026-04-28; Zacks/HLTH July-2024 reports |

**Already-happened negatives the bull must absorb.** Two CEO changes in 2026: Ying Huang resigned 2026-07-22 (6-K acc. 0001193125-26-316760), and Ingrid Zhang became CEO on 2026-09-15. The stock fell ~16% on the Q3 print (yfinance closes: $24.29 on 11-09 to $20.41 on 11-10) and is now $16.84. Management guides only "double-digit" Carvykti growth in 2027 and says consensus is "at the higher end of the scenarios" (call; Stocktwits 2026-11-10).

---

## 4. Moat and competitive reality

**Top 3 direct competitors (evidence):**
1. **J&J's own bispecifics. Tecvayli plus Darzalex Faspro** was FDA-approved on 2026-03-05 for RRMM after at least 1 prior line, on MajesTEC-3 (36-month OS 83.3% vs 65.0%; source FDA / J&J PR). This is the most important structural problem: **Legend's partner owns 100% of a competing, off-the-shelf 2L regimen and only 50% of Carvykti.** On the Q3 call, management itself attributed the US earlier-line slowdown partly to "strong bispecific uptake ... including TECVAYLI's approval earlier this year".
2. **Gilead/Kite anito-cel** (BCMA CAR-T). PDUFA is 2026-12-23. Gilead acquired Arcellx for $115/share plus a $5 CVR payable on **≥$6.0B cumulative anito-cel sales through YE2029** (Gilead PR 2026-02-23). That signals Gilead underwrites a multi-billion BCMA CAR-T franchise that will compete directly for the same apheresis slots.
3. **In-vivo BCMA CAR-T (no apheresis, no lymphodepletion).** 2026 clinical reports include ESO-T01 (Nature Medicine, April 2026), KLN-1010 (100% ORR/MRD-neg at 1 month at EHA 2026; small n), IASO206 (IMS 2026), and TPST-4903 (BCMA/GPRC5D, 58.3% ORR). Sources: ASCO Post Feb-2026, TargetedOnc 2026-06-11, OncLive / CancerNetwork 2026-12-01. These are small, early datasets. If they hold up, they threaten autologous ex-vivo CAR-T economics in the **2029-2032** window, i.e. inside our Year-5 horizon. Legend has its own in-vivo programs (LB2501; LB2505, BCMA), but LB2501 is subject to the J&J collaboration (call), so J&J could take half of that upside too.

**Why a larger incumbent cannot simply crush Carvykti (the honest bull points):**
- **Clinical evidence.** Carvykti is the first CAR-T with an OS benefit vs standard therapy in RRMM (MD&A, Q3-26 6-K). Long-term data: 33% of CARTITUDE-1 patients (5L+) and 50% of CARTITUDE-2 Cohort A patients (n=20, 1-3 prior lines) were progression-free and treatment-free at 5 years (Q3-26 PR). NCCN now prefers CAR-T ahead of TCEs when both are viable (Q3-26 PR).
- **Manufacturing scale.** The Raritan expansion is described as the largest US cell-therapy site, supporting **up to 10,000 patients per year** (FY25 PR, 6-K acc. 0001171843-26-001444). 15,000 patients have been treated (call). 373 sites are activated in 20 markets.
- **IP.** Cilta-cel composition-of-matter claims (if issued) run to **2036-2037**, and treatment-method claims to 2041-2046 (20-F). A biosimilar-style CAR-T threat inside 5 years is negligible.
- **Hiring.** Headcount grew from ~2,965 to ~3,300 in nine months (+11%), mostly in manufacturing and quality (20-F table; Q3 PR). That supports scale, but it is not a moat signal by itself.
- Customer reviews: not applicable (physician-administered therapy). Physician-preference evidence is limited to NCCN guidance and the referral commentary on the call. UNVERIFIED beyond that.

**Net assessment.** Carvykti is a best-in-class autologous product with durable data and scale. But its share of the *incremental* patient is contested by its own partner's bispecifics, a well-funded new CAR-T entrant, and an emerging in-vivo modality. The moat supports a durable franchise. It does not support 3-4x sales growth from here.

---

## 5. Reverse-engineered math bridge (USD; ADS basis; P0 = $16.84)

**Common inputs.** Start net cash = $808M (852.5 cash and deposits - 44.1 Janssen advance; 2026-09-30; leases excluded). Start fully diluted shares = 200.15M ADS (Q3-26 IAS 33 diluted). Legend collaboration revenue = 49.75% of Carvykti NTS (Q3-26 ratio). Interest income = 3% on net cash. FCF = NI x conversion factor (85-90%; covers capex, collaboration-asset prepayments and working capital). FY2026E Legend revenue consensus is $1,428M and FY2027 is $1,679M (+17.6%), from yfinance `revenue_estimate` on 2026-12-09. Model script: `/tmp/claude-0/s/834364320345/scratchpad/LEGN/model.py`.

**Exit-multiple justification (yfinance `info`, 2026-12-09).** Profitable commercial-biotech peers trade at EV/EBITDA of 9.8x (INCY), 12.0x (HALO), 15.2x (NBIX), 15.5x (EXEL), 15.9x (UTHR) and 18.7x (BMRN), and EV/Revenue of 3.3x-7.6x. LEGN today trades at 1.8x TTM EV/Sales. The bear uses 1.0x EV/Sales (shrinking franchise). The base uses 12x EV/EBIT, a discount to peers for the 50% split, single-asset risk, competition and PRC tax and ownership overhangs. The bull uses 20x EV/EBIT (top of the peer range, as for a re-accelerating grower) plus an *assumed* pipeline value of $1-5B. That is an assumption, not a cited figure, sized below the verified $7.8B Gilead paid for Arcellx.

### Year 3 = FY2029

| Row | Bear | Base | 10x-Bull |
|---|---|---|---|
| Carvykti NTS (100% basis) | $3.20B (+~5%/yr from FY26E ~$2.7B) | $3.82B (FY27 +15%, FY28 +12%, FY29 +10%) | $5.00B (FY27 +18.5%, FY28/29 +25%: CARTITUDE-5 frontline label 2028) |
| Legend revenue | $1.61B | $1.93B | $2.59B (incl. $0.10B milestones) |
| Collaboration GM / opex | 57% / $0.80B | 60% / $0.83B | 63% / $0.95B |
| Operating margin | 7.8% | 17.5% | 27.5% |
| FCF margin | 6.4% | 13.9% | 21.5% |
| EBIT + interest - tax | 0.126 + 0.029 - 0.034 (22%) | 0.339 + 0.034 - 0.075 (20%) | 0.712 + 0.040 - 0.135 (18%) |
| Net income / FCF | $0.12B / $0.10B | $0.30B / $0.27B | $0.62B / $0.56B |
| Diluted ADS (yearly dilution) | 215.5M (+2.5%/yr: SBC at low price, 19.1M-share S-8) | 212.4M (+2.0%/yr) | 209.3M (+1.5%/yr) |
| Exit multiple | 1.0x EV/Sales, giving EV $1.61B | 12x EV/EBIT, giving EV $4.06B | 20x EV/EBIT plus $3B pipeline, giving EV $17.2B |
| Plus net cash | +$1.09B | +$1.40B | +$1.91B |
| Equity value | $2.70B | $5.47B | $19.1B |
| **Implied price / multiple of P0** | **$12.52 / 0.74x** | **$25.75 / 1.53x** | **$91.47 / 5.43x** |

### Year 5 = FY2031

| Row | Bear | Base | 10x-Bull |
|---|---|---|---|
| Carvykti NTS | $2.90B (declining from FY29: in-vivo and bispecific substitution) | $4.29B (FY30 +7%, FY31 +5%; approaching mgmt's "$5B+" peak later) | **$7.00B** (FY30 +20%, FY31 +17%; ~40% above mgmt's "$5B+" peak) |
| Legend revenue | $1.46B | $2.16B | $3.58B |
| Collaboration GM / opex | 57% / $0.78B | 61% / $0.86B | 65% / $1.10B |
| Operating margin | 4.2% | 21.7% | 35.1% |
| FCF margin | 4.4% | 17.4% | 27.6% |
| EBIT + interest - tax | 0.061 + 0.035 - 0.021 | 0.470 + 0.052 - 0.104 | 1.258 + 0.080 - 0.241 |
| Net income / FCF | $0.08B / $0.06B | $0.42B / $0.38B | $1.10B / $0.99B |
| Diluted ADS | 226.5M | 221.0M | 215.6M |
| Exit multiple | 1.0x EV/Sales, giving $1.46B | 12x EV/EBIT, giving $5.64B | 20x EV/EBIT plus $5B pipeline, giving $30.2B |
| Plus net cash | +$1.24B | +$2.11B | +$3.66B |
| Equity value | $2.70B | $7.76B | $33.8B |
| **Implied price / multiple of P0** | **$11.92 / 0.71x** | **$35.10 / 2.08x** | **$156.90 / 9.32x** |

Even the deliberately aggressive "10x-Bull" lands at **9.3x**, not 10x, at Year 5.

### What MUST be true for 10x ($168.40/ADS; about $36.3B equity on ~216M ADS)
Solving backwards, the EV ex-cash needed is about $32.6B. At 20x EV/EBIT that requires **~$1.63B EBIT** (about $1.38B if the in-vivo pipeline is worth $5B). That in turn requires:
1. **Carvykti NTS of about $8B+ by FY2031**: about 3.2x TTM ($2.52B), 23%+ CAGR for five years, and well above management's own "$5B+" peak and its "double-digit" 2027 guide.
2. A positive CARTITUDE-5 (2027) **and** CARTITUDE-6, with fast frontline adoption despite J&J's competing Tecvayli+Dara regimen.
3. Anito-cel and in-vivo BCMA CAR-T fail to take meaningful share through 2031.
4. Collaboration GM of at least 65%, opex held to about $1.1B, and the PRC tax APA settling benignly.
5. The market paying 20x+ EBIT for a 50%-economics asset with 5-6 years of composition-of-matter life left, *plus* ≥$5B for an in-vivo platform that J&J can co-own.
6. Alternatively, a take-out at ≥$168/ADS (about $34B). That is >4x the $7.8B Gilead paid for Arcellx. **Implausible.**

### Minimum conditions for 5x ($84.20/ADS; about $17-18B equity)
- At 20x EV/EBIT with ~$2B net cash: **~$0.72B EBIT by FY2029-30** (about $0.47B if pipeline value of $5B is credited). That corresponds to **Carvykti NTS around $5B by 2029**, i.e. management's peak ambition reached ~2 years early, with no share loss to anito-cel or bispecifics, **and** a full re-rating from 1.8x EV/Sales to roughly 7x.
- **Or** a strategic bid at ≥$84/ADS (about $16.3B basic equity, about $15.5B EV). For J&J that would mean paying about 2x Gilead's Arcellx price for the *other half* of a product whose growth has just slowed to +19% in the US. GenScript (~45%) would need to agree. It is possible but unlikely without the stock first re-rating to the $45-55 range on fundamentals.
- Note that 5x P0 is above LEGN's all-time-high close of $76.50, which was set in 2023 on hype before any profit.

---

## 6. Probabilities

**Scenario probabilities: Bear 0.35 / Base 0.58 / Bull 0.07 (sum = 1.00).**
- Bear (35%): US slowdown persists, anito-cel launches in 2027, bispecifics win 2L, and in-vivo arrives by 2029-30. This is consistent with management's own framing that consensus is at the top of its range.
- Base (58%): steady double-digit decline to single-digit growth toward ~$4.3B NTS by 2031. Stock 1.5-2.1x.
- Bull (7%): frontline success plus earlier-line acceleration; NTS of $5B in 2029 and $7B in 2031.

**Adjustment chain from the outside-view anchor** (base_rates.json: P(touch ≥5x in 60m) is 2.8-7.9% for $150M-$5B starts, typical ~6%, survivor-biased upward):
- Start at **6.0%**.
- **x1.4**: verified profitability inflection (Q2-26 OI $57.7M, Q3-26 $46.8M), net cash $808M (~25% of market cap), EV/Sales 1.8x vs peers at 3.3-7.6x, and high realized volatility (58% over 3 years, 77% over 1 year per yfinance) which mechanically lifts touch odds. Gives **8.4%**.
- **x1.3**: strategic take-out optionality. J&J is the natural buyer to remove the 50/50 split, and Gilead paid a 68% premium and $7.8B for Arcellx in Feb-2026. Gives **10.9%**.
- **x0.55**: fundamental ceiling. 5x ($84.20) is above the all-time high ($76.50). It needs Carvykti at ~$5B+ by 2029 plus a ~7x EV/Sales re-rating, while NTS growth decelerated 62% to 50% to 36% in 2026, US is only +19%, 2027 is guided "double-digit" with consensus at the high end, and the yfinance FY27 EPS trend fell from 0.88 to 0.30 in 90 days. Gives **6.0%**.
- **x0.85**: competitive and governance drag. Anito-cel PDUFA 2026-12-23, the partner's own Tecvayli+Dara 2L approval (2026-03-05), in-vivo BCMA data from several developers, two CEO changes in 2026, GenScript ~45% control, and the AquaPoint 8.2% liquidation overhang. Gives **5.1%**.
- **x1.3**: binary upside optionality from dated catalysts: CARTITUDE-5 (earliest 2027) and LB2501 in-vivo data at ASH (Dec-2026). Gives **≈6.6%**.

| Probability | Value | Consistency check |
|---|---|---|
| **P5_touch** | **0.065** | About 0.07 x 0.85 (bull paths touching 5x) + 0.58 x 0.01 (base paths with take-out or overshoot) = 0.065 |
| **P5_terminal** | **0.04** | ≤ P(bull) = 0.07 (only the bull is ≥5x at Year 5) |
| **P10_touch** | **0.015** | About 0.07 x 0.2 (bull centre is 9.3x at Y5) plus ~0 take-out at ≥10x. ≤ P5_touch. |

Cross-check: a pure-volatility GBM model (σ = 58%, drift 8%/yr) gives about 14% P5_touch and 4% P10_touch. That is an upper bound which ignores the fundamental value ceiling set by the 50% split and management's peak-sales guidance.

**Verdict versus the CIO bar (P5_touch > 50%): FAIL, by roughly 8x.** LEGN is at best a 1.5-2x value or take-out candidate, not a 5-10x candidate. The pipeline should keep searching.

---

## 7. Variant perception

- **Consensus (yfinance, 2026-12-09):** 14 analysts; mean target **$40.93**, median $38.51, low $20, high $65. Ratings: 5 Strong Buy, 3 Buy, 6 Hold. Revenue consensus FY26 is $1,428M and FY27 $1,679M (+17.6%; range $1.54-1.84B). The FY27 EPS trend fell from 0.88 (90 days ago) to 0.30. The EPS basis (per ADS vs per ordinary share, adjusted vs IFRS) is UNVERIFIED. **Sell-side targets imply ~2.4x and have not capitulated; estimates are being cut.**
- **What the market may be missing (bull variant):**
  1. The US slowdown coincides with a mix shift that is *favourable* long-term: 2L/3L reached 50% of US apheresis, up from 29%. NCCN now prefers CAR-T over TCEs in eligible patients.
  2. The Janssen advance is nearly retired, so profit share converts to cash from 2027.
  3. Ex-US is +86%.
  4. The EV of $2.46B is under one-third of the $7.8B Gilead paid for an *unapproved* competitor.
  5. Q3 gross margin beat expectations (58% vs "lower-50s" expected, per call).
- **What the bull must concede (consensus is not obviously wrong):** management itself says 2027 consensus is at the high end. The partner sells a competing 100%-owned regimen. Gilead now has full economic incentive to push anito-cel. All of this caps the upside even if the variant view is right: correct gives ~2x, not 5x.

---

## 8. Data gaps and UNVERIFIED items

- RSU count at 2026-09-30 is not disclosed in the 6-K. Fully diluted count uses the Q3-26 IAS 33 diluted weighted average (400.3M ordinary) as a proxy. Grants to the new CEO are UNVERIFIED.
- Earnings-call details come from a secondary reproduction (Mitrade / Motley Fool): the $24M SBC credit, 2L/3L apheresis mix, "double-digit 2027", "$5B+ peak", CARTITUDE-5 "soonest 2027", the US/ex-US dollar split, and Q4 GM guidance. Treat them as company statements via a secondary source.
- Anito-cel PDUFA date and CVR terms are from Gilead's PR. Comparative safety and efficacy of anito-cel vs Carvykti: UNVERIFIED.
- In-vivo competitor sponsor identities (e.g. KLN-1010, ESO-T01 developers) are not named in the fetched sources: UNVERIFIED. Their durability is unknown.
- Trigger conditions for the remaining Janssen milestones (~$879M nominal): UNVERIFIED.
- Q4-25 cost of license revenue is not separated (immaterial to GM). FY2025 collaboration-asset prepayment total was not fetched.
- PRC advance pricing agreement outcome and tax-rate trajectory: UNVERIFIED (2026 effective rate distorted at 41%).
- July-2024 takeover-bid report: unconfirmed by the company. No 2026 M&A reports were found.
- Carvykti consensus NTS for 2027-2031 and sell-side peak-sales estimates: UNVERIFIED. Only Legend revenue consensus was available.
- Pipeline value used in the bull ($1-5B) is an analyst assumption, not a market-derived figure.

---

## 9. Sources

- IBKR connector `get_price_snapshot`, conid 425569443, fetched 2026-12-09 (last-trade ts 18:03:04 UTC).
- SEC 6-K Q3-2026 (earnings PR Ex. 99.1 `a991earningsreleaseq32026.htm`; interim statements and MD&A `legn-20260930.htm`): acc. **0001801198-26-000026**, filed 2026-11-10.
- SEC 6-K Q2-2026 `legn-20260630.htm`: acc. 0001801198-26-000022, filed 2026-08-11.
- SEC 6-K Q1-2026 `legn-20260331.htm`: acc. 0001801198-26-000014, filed 2026-05-12.
- SEC 20-F FY2025 `legn-20251231.htm`: acc. **0001801198-26-000008**, filed 2026-03-10.
- SEC 6-K FY2025 results PR `exh_991.htm`: acc. 0001171843-26-001444, filed 2026-03-10.
- SEC 6-K underwriting agreement / offering: acc. 0001193125-26-277556 (2026-06-22); 424B5 acc. 0001193125-26-275977 (2026-06-18).
- SEC 6-K CEO resignation: acc. 0001193125-26-316760 (2026-07-27).
- SEC 6-K ASH 2026 presentations: acc. 0001171843-26-007100 (2026-11-04).
- SEC S-8 (19.1M RSU-plan shares): acc. 0001171843-26-006498 (2026-10-07).
- SEC XBRL companyfacts CIK0001801198 (fetched 2026-12-09): `Revenue`, `ProfitLossFromOperatingActivities`, `ProfitLoss`, `CostOfSales`, `CashFlowsFromUsedInOperatingActivities`, `PurchaseOfPropertyPlantAndEquipment...`, `WeightedAverageShares`, `NumberOfOutstandingShareOptions`, `ExpenseFromSharebasedPaymentTransactionsWithEmployees`.
- yfinance 1.8 (fetched 2026-12-09): LEGN price history (ATH $76.50 on 2023-07-28; closes Nov-Dec 2026), `sharesOutstanding`, `revenue_estimate`, `eps_trend`, `analyst_price_targets`, `recommendations`; peer `info` for EXEL, INCY, UTHR, HALO, BMRN, NBIX, ALNY.
- Q3-2026 call transcript (Motley Fool via Mitrade): https://www.mitrade.com/insights/news/live-news/article-8-2246970-20261111
- Stocktwits, "LEGN stock on track for worst day ever..." (2026-11-10): https://stocktwits.com/news-articles/markets/equity/legn-stock-on-track-for-worst-day-ever-as-investors-focus-on-decelerating-us-demand-for-carvykti-therapy/cNGut7MR9JW
- RTTNews / Stocktwits on the CEO exit (July 2026): https://www.rttnews.com/3670866/legend-biotech-stock-falls-15-over-ceo-transition.aspx
- FDA, teclistamab plus daratumumab-hyaluronidase approval (2026-03-05): https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-teclistamab-combination-daratumumab-hyaluronidase-fihj-relapsed-or-refractory-multiple
- Gilead, "to acquire Arcellx" (2026-02-23): https://www.gilead.com/news/news-details/2026/gilead-sciences-to-acquire-arcellx-to-maximize-long-term-potential-of-anito-cel ; completion (2026-04-28): https://www.gilead.com/news/news-details/2026/gilead-sciences-completes-acquisition-of-arcellx-ahead-of-potential-commercial-launch-of-anito-cel
- In-vivo BCMA CAR-T reports: https://ascopost.com/articles/2026/02-february/early-findings-from-first-human-study-of-in-vivo-car-t-in-myeloma/ ; https://www.targetedonc.com/view/kln-1010-in-vivo-car-achieves-100-mrd-negativity-in-r-r-myeloma ; https://www.onclive.com/view/in-vivo-bcma-gprc5d-car-t-cell-therapy-elicits-responses-in-heavily-pretreated-r-r-myeloma ; https://www.cancernetwork.com/view/in-vivo-car-t-cell-therapy-shows-early-activity-in-r-r-multiple-myeloma
- J&J Medical Connect, CARTITUDE-5 status: https://www.jnjmedicalconnect.com/products/carvykti/medical-content/carvykti-cartitude5-mmy3004-study
- July-2024 takeover-bid report (unconfirmed): https://www.zacks.com/stock/news/2301726/legend-biotech-legn-up-12-on-reports-of-takeover-bid
- Outside-view anchor: /home/user/git_day_2/10x_research_run/05_calibration/base_rates.json
- Stage-1 inputs: 01_screen/shortlist.json (LEGN entry), 01_screen/data/shortlist_enriched/LEGN.json, LEGN_press_release_scan.json (empty), 01_screen/data/triage/web_notes.json, 01_screen/screen_report.md sections 4-5.
