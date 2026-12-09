# KLIC: Stage-2 Bull Dossier (archetype A)

## 0. Header

| Field | Value |
|---|---|
| Ticker | KLIC (NASDAQ), IBKR conid 270963 |
| Company | Kulicke and Soffa Industries, Inc. (CIK 56978; FY ends on the Saturday closest to Sep 30) |
| Archetype | A |
| **P0** | **$57.98**, IBKR `get_price_snapshot` last (SMART, status REALTIME), ts 1796839434 = **2026-12-09 18:03:54 UTC**. Bid/ask $57.73/$58.08; prior close $58.95. Cross-check: yfinance currentPrice $58.005 (2026-12-09). |
| Date | 2026-12-09 |
| 5x / 10x price | $289.90 / $579.80. At ~54.4M fully diluted shares that is a ~$15.8B / ~$31.5B market cap. |
| One-line thesis | The bull case is a cash-rich wire-bonder leader on a peak-ish 8x forward P/E with a real but still loss-making fluxless thermocompression (TCB) option. It is a credible 1.5-2.5x if the up-cycle proves durable, but 5x requires about $3B+ revenue plus a BESI-style re-rating. **Verdict: the honest answer to ">50% for 5-10x" is NO (P5_touch ~4%).** |

Context the bull must face up front (IBKR price history, weekly bars, fetched 2026-12-09):
- The stock opened the 52-week window at $47.66 and peaked at **$135.80** (week of 2026-06-29), a 2.85x move.
- It has since fallen **57%** to $57.98. The 13-week low is $52.99.
- The AI-packaging "re-rating" the bull case needs already happened once in 2026 and fully unwound.

---

## 1. Verified Financial Baseline

| Metric | Value | Source | Period/date |
|---|---|---|---|
| Price (P0) | $57.98 | IBKR snapshot conid 270963 | 2026-12-09 18:03:54 UTC |
| Basic shares outstanding | 52,882,698 | 10-K cover, dei:EntityCommonStockSharesOutstanding, accn 0000056978-26-000040 | as of 2026-11-13 |
| Time-based RSUs outstanding | 1,080K (no strike, so 100% counted under the treasury-stock method) | 10-K FY26 Note 11 (RSU activity table) | 2026-10-03 |
| Relative-TSR PSUs outstanding | 410K at target (0-200% vesting, so up to 820K) | 10-K FY26 Note 11 | 2026-10-03 |
| Growth PSUs | 0 | 10-K FY26 Note 11 | 2026-10-03 |
| Stock options / warrants / converts | None disclosed. The equity plan grants only RSUs/PSUs and director stock; no debt instruments exist. | 10-K FY26 Notes 10, 11 | 2026-10-03 |
| **Fully diluted shares (TSM at P0)** | **54.37M** at target PSUs (54.78M at 200% PSU vesting) | derived: 52.883 + 1.080 + 0.410 | 2026-12-09 |
| Diluted WASO (Q4 FY26) | 53.432M | XBRL us-gaap:WeightedAverageNumberOfDilutedSharesOutstanding | Q ended 2026-10-03 |
| Market cap | $3,066M basic / **$3,153M fully diluted** | P0 x shares | 2026-12-09 |
| Cash + ST investments | **$517.0M** ($329.0M cash + $188.0M STI) | XBRL CashAndCashEquivalentsAtCarryingValue / ShortTermInvestments, accn 0000056978-26-000040 | 2026-10-03 |
| Debt | **$0 funded debt.** No converts, term loans or royalty financing. There is a $10M Citibank bank-guarantee facility (Sep 17, 2026) with no liability recognized. Operating lease liability is $38.5M (excluded from EV; shown separately). | 10-K FY26 Note 10; XBRL OperatingLeaseLiability | 2026-10-03 |
| Enterprise value | **$2,636M** (FD market cap minus cash/STI); $2,674M if leases are included | derived | 2026-12-09 |
| TTM revenue (FY26) | **$1,182.9M** (+80.9% YoY from $654.1M) | XBRL us-gaap:Revenues; 10-K FY26 | FY ended 2026-10-03 |
| Q4 FY26 revenue | $410.3M (+131% YoY, +24% QoQ) | 8-K Ex-99.1, accn 0000056978-26-000038 | Q ended 2026-10-03 |
| Gross margin | 48.4% FY26 (42.5% FY25); 47.8% Q4 | XBRL GrossProfit; Ex-99.1 | FY26 |
| Operating margin (GAAP) | 17.9% FY26 ($211.8M); 21.2% Q4. Non-GAAP Q4 was 23.5%. | XBRL OperatingIncomeLoss; Ex-99.1 | FY26 / Q4 FY26 |
| EBITDA | $227.6M (op. income + $14.6M depreciation + $1.2M amortization) | 10-K FY26 Note 15 | FY26 |
| FCF | **$50.1M** (OCF $71.9M minus capex $21.8M); 4.2% margin, against 14.6% in FY25. Company "adjusted FCF" is $50.2M. | XBRL NetCashProvidedByUsedInOperatingActivities / PaymentsToAcquirePropertyPlantAndEquipment; Ex-99.1 | FY26 |
| SBC | $26.9M = **2.27% of revenue** | XBRL AllocatedShareBasedCompensationExpense; 10-K Note 11 | FY26 |
| 3-year diluted share CAGR | **-2.4%/yr** (57.548M to 53.432M) | XBRL diluted WASO, Q4 FY23 vs Q4 FY26 | 2023-09-30 to 2026-10-03 |
| Dividend | $0.205/qtr ($0.82/yr, ~1.4% yield at P0) | 10-K Note 11; IBKR corporate actions | FY26 |
| Buyback authorization remaining | $223.3M (program runs through Dec 2, 2029). FY26 repurchases were only $10.4M. | 10-K Note 11 | 2026-10-03 |
| EV/Sales TTM; EV/EBITDA TTM | 2.23x; 11.6x | derived | 2026-12-09 |
| P/E on consensus | 8.2x FY27 EPS ($7.11); 7.6x FY28 EPS ($7.65), with 3 analysts | yfinance earnings_estimate | fetched 2026-12-09 |

Stage-1 flag `DEBT_TAGS_ABSENT_ASSUMED_0` is **confirmed benign**: Note 10 discloses only bank-guarantee facilities and no borrowings.

---

## 2. SEC filing and unit-economics forensics

Sources: 10-K FY26 (accn 0000056978-26-000040, filed 2026-11-19), Q4 FY26 earnings release (8-K Ex-99.1, accn 0000056978-26-000038, 2026-11-18), and the Q4 FY26 call transcript (earningswhispers.com/transcript/KLIC/Q42026, fetched 2026-12-09).

**Where the growth actually came from (segment note, 10-K Note 15).** This is the single most important fact for the bull case.

| Segment FY26 ($M) | Revenue | YoY | Op. income | Op. margin |
|---|---|---|---|---|
| Ball Bonding | 768.0 | +162% (from 293.0) | 303.6 | 39.5% |
| Wedge Bonding | 102.3 | -8% | 3.9 | 3.8% |
| **Advanced Solutions (TCB + die-attach)** | **112.7** | +55% | **-38.4** | **-34%** |
| APS (tools, spares) | 151.0 | +17% | 50.2 | 33.3% |
| All Others | 48.9 | flat | -1.3 | n/m |
| Unallocated corporate | | | -106.3 | |

- FY26 was a **ball-bonder cyclical surge**: $475M of the $529M revenue increase was ball bonding. The AI/TCB story is still **loss-making**, with Advanced Solutions R&D of $69.5M.
- The end-market split points the same way: "General Semiconductor" was $804.1M, against $334.2M in FY25, and Memory was $104.7M, against $53.4M.

**Backlog / RPO.**
- Backlog was **$720.3M at 2026-10-03, against $245.3M a year earlier (+194%)**, which is 1.76x the Q1 FY27 revenue guide (10-K Item 1).
- The 10-K says "a majority of our orders are subject to cancellation or deferral ... with limited or no penalties."
- RPO beyond 12 months is only $10.6M (10-K Note 12).
- Contract liabilities (customer prepayments) rose to $64.0M from $23.9M (Note 12). That is a genuine demand signal.

**Net dollar retention.** Not applicable (equipment vendor).

**Customer concentration (10-K Note 16 and risk factors).**
- The top 10 customers were **64.5%** of FY26 revenue (54.8% in FY25).
- Haoseng Industrial was **16.1%** of revenue and Tianshui Huatian **13.5%**, so two Chinese OSATs made up **29.6% of revenue**.
- Those two customers also hold **54.8% of accounts receivable** (32.6% + 22.2%).
- China destination sales were **$795.4M = 67.2%** of FY26 revenue, up from 55.6% in FY25 (Note 15, geographic table).
- Certain advanced-packaging products are subject to the U.S. EAR / BIS export controls (10-K Item 1).

**Incremental margins (last 4Q vs prior-year 4Q).**
- GAAP: ΔEBIT/ΔRevenue = (211.8 - (-3.2)) / (1,182.9 - 654.1) = **40.7%**. FY25 GAAP is distorted by a $71.1M Project-W reimbursement credit and EA-cessation charges.
- Q4 non-GAAP YoY: (96.5 - 11.8) / (410.3 - 177.6) = **36.4%** (Ex-99.1).
- Ball-bonding segment incremental: (303.6 - 84.4) / (768.0 - 293.0) = **46.1%**.
- Advanced Solutions incremental is **negative**: its loss excluding the FY25 reimbursement went from -$23.4M to -$38.4M on +$40M revenue.
- Q4 GAAP opex of $108.8M overshot the $95.1M guide. The EPS "cost overrun" miss against the whisper number was noted by finviz.com/news/425364 (2026-11-19).

**DSO and inventory (XBRL quarterly; DSO = AR / quarterly revenue x 91 days).**

| Quarter end | AR $M | DSO | Inventory $M | DIO |
|---|---|---|---|---|
| 2025-10-04 | 183.5 | 101 | 160.2 | 163 |
| 2026-01-03 | 215.8 | 98 | 176.5 | 160 |
| 2026-04-04 | 255.6 | 96 | 206.3 | 153 |
| 2026-07-04 | 329.5 | 91 | 227.1 | 120 |
| 2026-10-03 | 425.2 | 94 | 237.5 | 101 |

- DSO is stable at 91-101 days, so there is no channel-stuffing signal on this metric.
- Inventory turns are improving (DIO 163 to 101 days). That is consistent with real demand and supply constraints, which management confirmed.
- **But cash conversion is poor.** FY26 OCF of $71.9M against net income of $182.6M is 39% conversion, driven by an AR build of $241.6M, concentrated in two Chinese customers.
- Inventory purchase obligations are $608.7M, almost all due within 1 year (10-K Item 7). That commits KLIC to a high build rate into a period of admittedly weaker 2H visibility.

**Management visibility (Q4 call, 2026-11-19).**
- CFO Lester Wong: confident on 1H FY27, but "the second half, I think the visibility is not as good."
- On cyclicality, new CEO Raj Talluri (CEO since 2026-09-01) said: "Yes, it is cyclical."
- Q1 FY27 guide: revenue $410M ±$20M, GAAP EPS $1.48 ±10%, non-GAAP $1.65 ±10% (Ex-99.1). Non-GAAP opex is $89M/qtr "through fiscal 2027"; GM is 48.5% ±100bp; the tax rate is ">20%".

---

## 3. The nonlinear 1-5 year catalyst

The bull catalyst is a **mix shift from a cyclical wire-bond franchise to an AI advanced-packaging franchise** (fluxless TCB for logic chip-to-substrate, HBM and panel-level, plus hybrid bonding later). It is trackable through these items:

| # | Catalyst | Date / trackable KPI | Evidence |
|---|---|---|---|
| 1 | FY27 TCB revenue of **$150-200M** (FY26 Advanced Solutions was $112.7M); system shipments more than double; installed base +50% or more | Quarterly prints Feb 2027 (Q1), May 2027 (Q2), Aug 2027 (Q3); FY27 total reported ~Nov 2027 | Q4 FY26 call transcript (earningswhispers, 2026-11-19); triage web_notes |
| 2 | Singapore Advanced Solutions floor operational; capacity **~$500M/yr** (raised from ~$400M) | Production began in Q1 FY27 (Oct-Dec 2026); utilization visible through FY27-FY28 | Ex-99.1 (2026-11-18): "initiated Advanced Solutions system manufacturing within its newly completed Singapore production floor"; transcript: "nearly 500 million" |
| 3 | Served market (management): **~$2.7B FY27 to >$4.5B FY30** | Long-term targets promised "over the coming quarters" (date UNVERIFIED) | transcript (2026-11-19); finviz 425364 |
| 4 | Panel-level fluxless TCB (APTURA WSX): first shipments to **two Taiwan customers** | Announced 2026-11-18; management says ramp timing is "hard to predict", FY27-FY29 | finviz.com/news/424844 (2026-11-18); transcript |
| 5 | First hybrid bonder evaluation shipment | "In fiscal 2027" (slipped from 1H FY27) | finviz 425364; transcript |
| 6 | Core wire-bond durability: management says ~75% of data-center package units need wire bonding, and LPDDR is moving back to wire bond | 2H FY27 orders and backlog (10-K backlog $720.3M); FY28 consensus revenue $1.56B (range $1.07-1.815B) | transcript; yfinance revenue_estimate |
| 7 | Capital return: $223.3M buyback authorization remains | Through 2029-12-02 | 10-K Note 11 |

**What the market may be under-modeling.**
- At P0 the market values KLIC at ~6.2x EV / FY27 consensus-implied EBIT (~$425M) and 8.2x FY27 EPS. That is a deep down-cycle discount.
- If Advanced Solutions fills its ~$500M capacity at even 4-6x EV/Sales (BESI trades at 12.5x, Hanmi at 28.5x, both yfinance 2026-12-09), that segment alone would be worth $2-3B. That is roughly today's whole EV.
- **What it does not imply:** that optionality is worth ~1.5-2x, not 5x, unless the core *also* stops being cyclical.

---

## 4. Moat and competitive reality

**Named competitors (10-K FY26 Item 1):** ASM Pacific Technology, Hesse, Han's Laser, BE Semiconductor (BESI), Hanwha Precision Machinery, Hanmi Semiconductor, Nordson.

The top three direct competitors in the bull-case arena (TCB / advanced packaging):
1. **ASMPT (0522.HK)** competes in both wire bonding and TCB. It trades at EV/S 1.9x, EV/EBITDA 13.1x and forward P/E 14.4x (yfinance 2026-12-09). It is the closest "China-exposed back-end" valuation comp.
2. **BE Semiconductor (BESI.AS)** is the hybrid-bonding and TCB leader: EV/S 12.5x, EV/EBITDA 29.9x, forward P/E 20.9x, operating margin 40.5% (yfinance).
3. **Hanmi Semiconductor (042700.KS)**, the HBM TCB incumbent, trades at EV/S 28.5x, EV/EBITDA 60x and forward P/E 37.8x (yfinance). The 10-K also names Hanwha Precision.

The valuation gap is the bull case's re-rating lever. Its existence also tells you the market does **not** see KLIC as a share winner in HBM TCB.

**Why a larger incumbent cannot simply crush KLIC.**
- KLIC is the incumbent in ball bonding. Ball Bonding earned a 39.5% segment margin in FY26, and the company develops equipment and the consumable bonding tools together (10-K: "our unique ability to simultaneously develop both equipment and tools").
- The installed base drives the APS revenue stream ($151M, 33% margin).
- In fluxless TCB it claims the first commercially available system and received the **SEMI 2026 Award for North America** (semi.org press release, 2026-10-13) for formic-acid in-situ fluxless bonding.
- **Counter-evidence:** no TCB market-share data or named HBM qualification was found (UNVERIFIED). The hybrid bonder has slipped. Advanced Solutions loses money while competitors in the same niche run 40%+ operating margins.

**Hiring and supply chain.**
- 2,500 full-time employees plus 476 temporary workers as of 2026-10-03 (10-K Human Capital). The heavy use of temps is consistent with treating the up-cycle as temporary. The prior-year headcount trend is UNVERIFIED.
- Manufacturing is concentrated in Singapore (long-lived assets $58.4M), with outsourced subassemblies.
- Inventory purchase obligations total $608.7M.
- Customer reviews: none found (UNVERIFIED).

---

## 5. Reverse-engineered math bridge

**Common assumptions.**
- Start: FD shares 54.37M; net cash $517.0M (2026-10-03).
- Tax 21% (FY26 effective tax rate = $48.9M / $231.5M = 21.1%, 10-K Note 14; management guides ">20%").
- Interest income 3.0% on opening net cash. Dividends $0.82/sh/yr.
- Year 3 = FY2029 (FY ends ~2029-09-29, nearest Dec-2029). Year 5 = FY2031 (ends ~2031-09-27, nearest Dec-2031).
- Model file: scratchpad `bridge.py` (computed 2026-12-09).

**Exit multiple anchors.**
- KLIC's own history, using fiscal-year-end prices (yfinance) and SEC fundamentals:

| Fiscal year end | EV/Sales | EV/EBIT |
|---|---|---|
| FY21 (peak) | 1.9x | 7.1x |
| FY22 (peak) | 0.95x | 3.0x |
| FY23 | 2.7x | n/m (trough) |
| FY24 | 2.6x | n/m (trough) |
| FY25 | 2.45x | n/m (trough) |
| FY26 (post-hype) | 4.1x | 22.7x |

- Mid-2026 peak: ~6.9x TTM sales at $133.81.
- Peers: ASMPT EV/EBITDA 13.1x; AMAT 20.8x; BESI 29.9x; Hanmi 60x.

| Line ($M unless noted) | Bear FY29 (Y3) | Bear FY31 (Y5) | Base FY29 (Y3) | Base FY31 (Y5) | 10x-Bull FY29 (Y3) | 10x-Bull FY31 (Y5) |
|---|---|---|---|---|---|---|
| Revenue path FY27 to FY31 | 1,550 / 1,050 / **1,000** / 1,150 / **1,250** | (same path) | 1,700 / 1,500 / **1,650** / 1,900 / **2,100** | (same path) | 1,800 / 2,100 / **2,700** / 3,300 / **3,900** | (same path) |
| Revenue | 1,000 | 1,250 | 1,650 | 2,100 | 2,700 | 3,900 |
| GAAP operating margin | 9% | 16% | 22% | 25% | 31% | 33% |
| EBIT | 90 | 200 | 363 | 525 | 837 | 1,287 |
| + Interest income (3% of net cash) | 23 | 27 | 25 | 36 | 29 | 55 |
| - Tax at 21% | -24 | -48 | -81 | -118 | -182 | -282 |
| Net income | 89 | 180 | 306 | 443 | 684 | 1,061 |
| FCF conversion / FCF / FCF margin | 100% / 89 / 8.9% | 100% / 180 / 14.4% | 85% / 260 / 15.8% | 85% / 377 / 17.9% | 70% / 479 / 17.7% | 70% / 742 / 19.0% |
| Dilution assumption | +0.6%/yr: SBC continues (FY26 grants were ~0.83M units), buybacks stop | | -0.5%/yr: $60M/yr buybacks against SBC | | +0.3%/yr: larger SBC, including the new CEO's $14M sign-on and $6M/yr award; buybacks at high prices | |
| Diluted shares (M) | 55.4 | 56.0 | 53.6 | 53.0 | 54.9 | 55.2 |
| Net cash at FY end (after dividends, buybacks) | 813 | 1,047 | 976 | 1,472 | 1,337 | 2,495 |
| Exit multiple | 2.0x EV/Sales (trough; below FY23-25 2.45-2.7x for a China/TCB haircut) | 12x EV/EBIT | 12x EV/EBIT (between peak-cycle 3-7x and ASMPT ~13x EBITDA) | 12x EV/EBIT | 22x EV/EBIT (about the FY26 level; below BESI 29.9x EBITDA) | 22x EV/EBIT |
| EV | 2,000 | 2,400 | 4,356 | 6,300 | 18,414 | 28,314 |
| Equity value (EV + net cash) | 2,813 | 3,447 | 5,332 | 7,772 | 19,751 | 30,809 |
| Implied share price | **$50.81** | **$61.54** | **$99.56** | **$146.55** | **$360.02** | **$558.24** |
| Multiple of P0 | **0.88x** | **1.06x** | **1.72x** | **2.53x** | **6.21x** | **9.63x** |
| Implied P/E | 31.6x (trough) | 19.2x | 17.4x | 17.5x | 28.9x | 29.1x |

**Sensitivity (honest).**
- At an 8x EV/EBIT exit, closer to KLIC's own history, base Y5 is $107 (1.85x).
- The bear path is not a worst case. FY22 to FY23 revenue fell 51% (SEC annual: $1,503.6M to $742.5M). A repeat from an FY27 peak of ~$1.7B would put FY28-29 revenue at ~$850M.

**What MUST be true for 10x ($580; ~$31.5B equity).** All of these together:
1. Advanced Solutions grows from $112.7M (FY26) to about **$1.5B+ by FY31**. That is about 3x the Singapore capacity just built and requires real HBM / logic chip-to-substrate / panel share wins against Hanmi, ASMPT, BESI and Hanwha.
2. Core wire bonding **does not have a down-cycle**: it grows from ~$1.2B to ~$1.8B, unlike every prior KLIC cycle.
3. FY31 revenue of about **$4.0B** at **≥33% GAAP operating margin** (EBIT ≈ $1.3B; the prior peak margin was 31.3% in FY22).
4. The market pays **≥22-23x EV/EBIT** (~29x P/E) for a 67%-China-exposed back-end supplier. KLIC has never sustained that multiple on real earnings.
5. No dilutive M&A. Management said it is open to "a transaction that makes sense" (Q4 call).

**Minimum conditions for 5x ($290; ~$15.8B equity; ~$14B EV after ~$1.8B net cash).** Any one of these combinations:
- (a) EBIT of about **$930M** at 15x EV/EBIT, e.g. **~$3.1B revenue at 30%**.
- (b) EBIT of about **$700M** at 20x, e.g. **~$2.35B revenue at 30%**, plus a BESI-like re-rating.
- (c) EBIT of about **$1.17B** at the base-case 12x, i.e. ~$3.9B revenue.

Each requires about 2-3x FY26 revenue sustained *and* margins at or above the FY22 peak. In practice that means TCB/AS reaching **≥$800M-1B** of revenue.

---

## 6. Probabilities

**Scenario weights.** Bear **0.42**, Base **0.55**, Bull **0.03** (sum 1.00).
- Only the Bull scenario exceeds 5x, at both Y3 (6.2x) and Y5 (9.6x).
- Base peaks at ~2.5x and Bear is ~1x.
- This gives the consistency constraints P5_terminal ≤ P(bull) = 3% and P5_touch ≥ the share of bull paths that touch 5x.

**P5_touch adjustment chain.**
1. Start at **6.0%**: typical 5-year ≥5x touch rate for $150M-$5B starting caps (05_calibration/base_rates.json; range 2.8-7.9%).
2. **x0.8 = 4.8%**: survivorship-bias haircut. The base rate is survivors-only and is flagged as biased upward.
3. **x1.5 = 7.2%**: verified AI advanced-packaging optionality plus valuation slack:
   - Advanced Solutions FY26 revenue $112.7M, +55% (10-K Note 15).
   - FY27 TCB target $150-200M; capacity ~$500M; management SAM $2.7B (FY27) to >$4.5B (FY30) (Q4 call).
   - Panel-level FTC first shipments to two Taiwan customers (2026-11-18 release); SEMI 2026 award.
   - Starting multiple 8.2x FY27 / 7.6x FY28 consensus EPS against BESI's 20.9x and Hanmi's 37.8x forward (yfinance).
4. **x1.2 = 8.6%**: high realized volatility raises touch odds. Annualized realized vol is 64% over 1 year and 91% over 30 days (yfinance daily, computed 2026-12-09). The stock moved 2.85x inside 2026 (IBKR 52-week open $47.66 to high $135.80).
5. **x0.5 = 4.3%**: starting at or near cyclical-peak earnings:
   - FY27 consensus revenue of $1.69B is already above the FY21 peak of $1.52B; consensus FY28 is -7.5% (yfinance).
   - Management says 2H FY27 "visibility is not as good."
   - Revenue fell 51% from FY22 to FY23 (SEC).
   - KLIC's own 5-year ≥5x touch rate since 2000 is only **4.5%** (264 monthly starts, yfinance), and every such episode began at depressed prices.
   - The 5x target of $290 is 2.1x the 2026 bubble high.
6. **x0.85 = ~3.7%**: concentration and geopolitics. China is 67.2% of revenue; two Chinese OSATs are 29.6% of revenue and 54.8% of AR; products fall under EAR/BIS controls (10-K).
7. Net cash and no dilution are neutral: protective, but they add no 5x upside.

**P5_touch ≈ 4%** (3.7% rounded up toward the own-history 4.5%). Cross-check: a zero-drift GBM at σ = 50% gives 6.1% (computed). GBM overstates the odds for a mean-reverting cyclical, and 4% is consistent with P(bull) = 3% plus ~1% from bubble-multiple paths like mid-2026.

**P5_terminal ≈ 1.5%.**
- The base-rate terminal/touch ratio is ~0.3-0.7, and 4% x 0.4 = 1.6%.
- The cyclical round-trip tendency (2026: up 2.85x, then down 57%) pushes it a little lower.
- The result is ≤ P(bull) = 3%, as required.

**P10_touch ≈ 0.5%.**
- The base-rate 10x/5x touch ratio is ~0.1-0.3.
- KLIC's own history since 2000 has a 10x touch rate of 0%.
- The bull case only reaches 9.6x at Y5, and only at a 22x EBIT multiple.

**CIO bar (P5_touch > 50%): FAILS by an order of magnitude.**

---

## 7. Variant perception

**Consensus (yfinance, 3 analysts, fetched 2026-12-09):**
- FY27 revenue $1.69B (range $1.655-1.747B), EPS $7.11.
- FY28 revenue $1.56B (range **$1.07-1.815B**), EPS $7.65.
- Mean price target $77 (median $80, range $71-80); recommendation "hold".
- FY27 EPS estimates were revised up from $5.90 thirty days earlier.
- Full sell-side models and TCB share assumptions are UNVERIFIED.

**What the market prices.** At 7.6-8.2x forward EPS and ~6x EV/EBIT, the stock already discounts a down-cycle. In effect it treats FY27 as peak earnings, which matches KLIC's own history of trading at 3-7x EV/EBIT at cycle peaks.

**The bull variant (what consensus may miss):**
- (i) Wire bonding's AI/data-center pull is partly secular: management says ~75% of data-center package units use wire bonds, LPDDR is returning to wire bond, and field utilization is ~90% (China ~93%). If so, the next trough is shallower than FY23.
- (ii) Advanced Solutions can be worth roughly today's EV on its own if it fills ~$500M of capacity at a fraction of peer multiples.
- (iii) Net cash of $517M (17% of market cap) plus a $223M buyback authorization gives downside support.

**Why this is not a 5x variant.** Even if all three are right, the math in section 5 gives ~1.7-2.5x. 5x needs the bull's narrow conjunction: a no-down-cycle core, $1B+ TCB revenue, a 30%+ margin and a 15-22x EBIT multiple.

**Red flags for this thesis:**
- The 2026 run to $135.80 already priced in an AI re-rating, and it unwound 57%.
- FY26 cash conversion was 39%.
- AR is concentrated in two Chinese OSATs.
- The hybrid bonder timing slipped.
- The new CEO (from 2026-09-01) received a $14M sign-on equity award, adding SBC.
- Advanced Solutions is still losing $38M/yr.

---

## 8. Data gaps and UNVERIFIED items

- **Q4 FY26 segment detail** is not separately disclosed. The Advanced Solutions Q4 revenue of $41.6M comes from sec-api.io's third-party analysis (UNVERIFIED by me against a 10-Q delta).
- **TCB market share, named HBM/logic qualification customers, and the number of TCB customers** are UNVERIFIED. No filing or primary source names them.
- **Long-term financial targets / investor day date** are UNVERIFIED. Management said they will come "over the coming quarters."
- **Hiring trend** is UNVERIFIED (only the point-in-time headcount of 2,500 full-time plus 476 temps). Customer reviews: none found.
- **Sell-side detail** is UNVERIFIED beyond the 3-analyst Yahoo consensus.
- **IBKR implied volatility** was not returned. IBKR historical vol reported 93% annualized (30-day); the yfinance-computed figure is 91% (30-day) and 64% (1-year).
- **PSU vesting** could add up to 0.41M shares at 200% (FD 54.78M); immaterial to the conclusion.
- **Panel-level SAM** (">75% CAGR to 2031, Yole") is a company-cited third-party claim, UNVERIFIED.
- **Leases** ($38.5M) were excluded from debt/EV; immaterial.
- **Stage-1 ceiling (13.1x) is rejected.** It assumed 40% revenue CAGR for 5 years, a 25% operating margin and 25x EV/EBIT. Nothing in the filings supports 40%/yr growth from an already-peak base.

---

## 9. Sources

- IBKR connector: `get_price_snapshot` conid 270963 (2026-12-09 18:03:54 UTC), with last, bid/ask, prior close, 52/26/13-week statistics and historical vol. `get_price_history` weekly bars for 1 year, including dividend corporate actions (fetched 2026-12-09).
- SEC 10-K FY2026 (period 2026-10-03), accn **0000056978-26-000040**, filed 2026-11-19: https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm (backlog, Notes 10-16, Item 7 obligations, competition, export controls, human capital).
- SEC 8-K Ex-99.1, Q4 FY2026 results, accn **0000056978-26-000038**, filed 2026-11-18: https://www.sec.gov/Archives/edgar/data/56978/000005697826000038/ex991liveq42026.htm
- SEC 8-K Ex-99.1, Q3 FY2026 results, accn 0000056978-26-000030 (2026-08-05), via Stage-1 press-release scan.
- SEC XBRL companyfacts CIK0000056978 (fetched 2026-12-09): Revenues, GrossProfit, OperatingIncomeLoss, cash, STI, AccountsNotesAndLoansReceivableNetCurrent, InventoryNet, OperatingLeaseLiability, diluted WASO, dei cover shares. 10-Q accns 0000056978-26-000012, -000020, -000032.
- Stage-1 pack: 01_screen/data/shortlist_enriched/KLIC.json and KLIC_press_release_scan.json; 01_screen/shortlist.json; 01_screen/data/triage/web_notes.json.
- Q4 FY26 call transcript: https://www.earningswhispers.com/transcript/KLIC/Q42026 (fetched 2026-12-09).
- https://finviz.com/news/425364/kulicke-soffa-crushes-revenue-target-and-defies-seasonality-but-cost-overruns-leave-eps-short-of-the-whisper (2026-11-19)
- https://finsee.ai/earnings/klic/2026/q4/en/
- https://sec-api.io/insights/kulicke-soffa-klic-q4-fy2026-earnings-410-3m-revenue-131-year-on-year-and-a-720m-backlog-sec-filing-analysis (third-party)
- https://finviz.com/news/424844/kulicke-soffa-accelerates-industry-shift-to-panel-level-capability-for-ai-applications (2026-11-18)
- https://www.semi.org/en/semi-press-release/kulicke-and-soffa-earns-2026-semi-award-for-north-america-at-semicon-west (2026-10-13)
- https://finviz.com/news/383014/kulicke-and-soffa-industries-inc-appoints-dr-raj-talluri-as-president-and-ceo (CEO effective 2026-09-01)
- yfinance 1.8 (fetched 2026-12-09):
  - KLIC info, earnings_estimate, revenue_estimate, eps_trend.
  - Daily and monthly price history (realized vol; own-history 5-year touch rates; fiscal-year-end valuation multiples).
  - Peer info for BESI.AS, 0522.HK, 042700.KS, AMAT, NVMI, ONTO, COHU, ACMR.
- Outside-view anchor: /home/user/git_day_2/10x_research_run/05_calibration/base_rates.json
