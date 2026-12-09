# TWI: Stage-2 Bull Dossier (archetype B, cyclical trough)

## 0. Header

| Field | Value |
|---|---|
| Ticker | TWI (NYSE), IBKR conid 13073 |
| Company | Titan International, Inc. (CIK 899751; FY = calendar year) |
| Archetype | B (trough-cycle margin recovery) |
| **P0** | **$4.525**, IBKR `get_price_snapshot` last (SMART, status REALTIME), ts 1796841138 = **2026-12-09 18:32:18 UTC**. Bid/ask $4.54/$4.55; prior close $4.46. Cross-check: yfinance currentPrice $4.56 (2026-12-09), divergence 0.8%. |
| 52-week context (IBKR misc_statistics, 2026-12-09) | 52w high $11.68, 52w low $4.10, price 52 weeks ago $8.27. The stock is **-45% YoY** and **-61% from the 52w high**. |
| Date | 2026-12-09 |
| 5x / 10x price | **$22.63 / $45.25**. At ~66.0M fully diluted shares that is a **~$1.49B / ~$2.99B market cap**. |
| One-line thesis | The bull case is a de-levering, trough-cycle off-highway wheel/tire maker at ~0.33x pro-forma EV/sales with real operating leverage to an ag recovery. That supports a credible 2-2.5x in a normal recovery. **5x requires a new all-time-high market cap built on a smaller post-ITM business, and 10x has no plausible path. Verdict: the honest answer to ">50% for 5-10x" is NO (P5_touch ≈ 4%).** |

Facts the bull must face up front:
- The Stage-1 snapshot is distorted. The "TTM revenue $2.07B" mixes consolidated quarters (including ITM) with a continuing-ops Q3. On a continuing-ops basis TTM revenue is about **$1.40B** and FY26 continuing adjusted EBITDA is guided to about **$51-61M (~4%)** (derivation in Section 1).
- The **continuing business is guided to negative adjusted EBITDA in Q4-26**: -$10M to -$3M, derived from the consolidated guide of $0 to +$7M less ITM's ~$10M (Q3-26 call transcript; Ex-99.1 accn 0000899751-26-000084).
- **Consensus expects losses in FY27**: EPS -$0.135 (2 analysts, yfinance, fetched 2026-12-09).

---

## 1. Verified Financial Baseline

| Metric | Value | Source | Period/date |
|---|---|---|---|
| Price (P0) | **$4.525** | IBKR snapshot conid 13073 | 2026-12-09 18:32:18 UTC |
| Basic shares outstanding | **64,606,569** | 10-Q cover, dei:EntityCommonStockSharesOutstanding, accn 0000899751-26-000083 | as of 2026-10-23 |
| Shares outstanding (balance sheet) | 64,542,352 (78,447,035 issued less 13,904,683 treasury) | 10-Q Q3-26 balance sheet | 2026-09-30 |
| Unvested RSUs | **1,032,955** (no strike, so 100% counted under TSM). The Sep-26 count is UNVERIFIED. 2026 grants seen in Form 4s: 215K to executives on 2026-03-10 and ~136K to directors on 2026-06-23. | 10-K FY25 stock-comp note, accn 0000899751-26-000007; yfinance insider feed (SEC Form 4) | 2025-12-31 |
| Stock options | 229,200 at $10.55 WAEP, 1.53 yrs remaining; **out of the money at P0, so 0 under TSM** | 10-K FY25 stock-comp note | 2025-12-31 |
| Rabbi-trust shares (CEO deferred comp, $2.3M) | 332,370 (included as dilutive, conservatively) | 8-K Item 5.02, accn 0000899751-26-000075 | 2026-10-13 |
| Converts / warrants / preferred / royalty financing | **None disclosed.** The debt note lists only the senior notes, revolver, Titan Europe facilities and Brazil working-capital loans. | 10-Q Q3-26 Note 9 | 2026-09-30 |
| **Fully diluted shares (TSM at P0)** | **65.97M** (64.607 + 1.033 + 0.332) | derived | 2026-12-09 |
| Market cap | **$292.3M basic / $298.5M fully diluted** | P0 x shares | 2026-12-09 |
| Cash (+ST investments) | **$172.8M** (includes $7.3M of money-market funds; no separate STI) | 10-Q Q3-26 balance sheet & fair-value note | 2026-09-30 |
| Debt (principal) | **$567.5M** (carrying $566.1M): $400.0M 7.00% senior secured notes due **April 2028**; $133.0M revolver (BofA, $225M facility, 5.89%); $13.1M Titan Europe facilities; $21.4M Brazil working-capital loans. ITM's own $12.5M of debt sits in discontinued ops and leaves with ITM. | 10-Q Q3-26 Note 9 | 2026-09-30 |
| Debt maturities | Q4-26 $8.4M; 2027 $25.3M; **2028 $533.4M**. The revolver matures 2029-02-28 **or 91 days before the 2028 notes mature** (springing ~Jan-2028). | 10-Q Q3-26 Note 9 | 2026-09-30 |
| Operating leases (excluded from EV) | $107.6M ($11.3M current + $96.3M non-current) | 10-Q Q3-26 balance sheet | 2026-09-30 |
| Pension | Net pension asset $34.7M; accrued pension liabilities $10.6M (roughly neutral, so excluded) | 10-K FY25 | 2025-12-31 |
| Net debt | **$394.7M** principal basis ($393.4M company-defined) | derived / Ex-99.1 net debt table | 2026-09-30 |
| Noncontrolling interest | $7.2M (mainly 35.7% of Voltyre-Prom, Russia) | 10-Q balance sheet | 2026-09-30 |
| Enterprise value (as reported) | **$700.4M** (FD cap $298.5M + net debt $394.7M + NCI $7.2M) | derived | 2026-12-09 |
| **EV pro forma for ITM close** | **~$460M**. ITM cash ≈ $241M: $207M initial price + ~$23M expected closing adjustments + $11M pre-close dividend, excluding the up-to-$6M earnout. Pro-forma net debt is ~$154M, before Q4-26 cash flow and fees. Management expects "no significant tax leakage." | 8-K 2026-09-25 Ex-99.1 (accn 0000899751-26-000069); Q3-26 call transcript | Close expected Jan-2027 |
| TTM revenue, continuing ops | **≈$1,397M**: 9M-26 $1,096.6M (XBRL/Ex-99.1) + Q4-25 continuing ≈$300M. Q4-25 continuing is UNVERIFIED: Q4-25 consolidated $410.4M = FY25 $1,828.4M less 9M-25 consolidated $1,418.0M, less ITM Q4-25 estimated at ~$110M from ITM's 9M-25 run-rate of $331.2M. | 10-Q Q3-26; 8-K 2026-11-13 recast (accn 0000899751-26-000088); 10-K FY25 | TTM to 2026-09-30 |
| FY26 guidance, continuing (derived) | Revenue **$1,380-1,405M**; adjusted EBITDA **$51-61M (~4.0%)**. Derivation: consolidated guide $1.85-1.87B / $91-101M less ITM $465-470M / ~$40M. | Ex-99.1 accn 0000899751-26-000084; CFO on Q3-26 call | FY2026 |
| Revenue growth | Continuing 9M-26 +0.9% YoY; Q3-26 **-6.2%** YoY ($335.2M vs $357.3M); Ag segment Q3 -11.7% | Ex-99.1 | Q3-26 |
| Gross margin | **15.0%** 9M-26 continuing (14.7% in Q3). This includes $8.8M of one-off IEEPA tariff refunds booked in COGS. | 10-Q Q3-26 | 9M-26 |
| Operating margin (GAAP) | **-1.2%** 9M-26 continuing (-$12.8M, after $27.4M Jackson TN restructuring/impairment); **+1.3%** ex-restructuring; Q3-26 -0.3% | 10-Q Q3-26 | 9M-26 |
| Adjusted EBITDA, continuing | $63.2M 9M-26 (5.8%); Q3-26 $16.4M (4.9%); Q4-26E -$10M to -$3M (derived) | Ex-99.1 reconciliation; call transcript | 9M-26 |
| FCF | Continuing **-$6.0M** 9M-26 (OCF $19.3M less capex $25.2M); Q3-26 +$23.3M. Consolidated TTM ≈ **-$35.3M** (Q4-25 -$11.5M + 9M-26 -$23.8M). | Ex-99.1 FCF table; XBRL Q4-25 OCF $12.8M / capex $24.3M | TTM to 2026-09-30 |
| SBC | $3.05M 9M-26 continuing; TTM consolidated $4.45M = **0.32% of TTM continuing revenue**. There is also a 401(k) stock match of $1.27M in 9M-26. | 10-Q cash-flow statement; XBRL ShareBasedCompensation | TTM |
| 3-year share count CAGR | **+0.67%/yr** diluted WASO (63.234M Q2-23 to 64.504M Q2-26). The intra-period swing came from Carlstar share issuance (WASO 73.1M in Q2-24), then the Oct-2024 repurchase from the MHR Funds. | XBRL us-gaap:WeightedAverageNumberOfDilutedSharesOutstanding; 10-K FY25 | 2023-06 to 2026-06 |
| Interest | Expense $29.7M 9M-26 (~$39.5M annualized); income $6.7M | 10-Q Q3-26 | 9M-26 |
| Valuation | EV/TTM continuing sales 0.50x as reported, **~0.33x pro forma**. EV/FY26E continuing adj. EBITDA ~12.6x as reported, **~8.2x pro forma**. | derived | 2026-12-09 |
| Ownership | AIP (Carlstar seller) **8,880,478 shares (13.75%)**, after selling 3,041,288 at $8.95 on 2026-03-04. Donald Smith 9.5%, BlackRock 7.8%. Short interest 4.95% of float. | SC 13D/A accn 0001193125-26-097269; yfinance holders (13F as of 2026-09-30) | 2026-09-30 |

---

## 2. SEC filing and unit-economics forensics

Sources: 10-Q Q3-26 (accn 0000899751-26-000083), Q3-26 Ex-99.1 (accn 0000899751-26-000084), 8-K recast of Q1/Q2 for discontinued ops (accn 0000899751-26-000088), 10-K FY25 (accn 0000899751-26-000007), and the Q3-26 call transcript (company IR PDF).

**Continuing-ops quarterly series (recast; $M):**

| Quarter | Q1-25 | Q2-25 | Q3-25 | Q4-25 | Q1-26 | Q2-26 | Q3-26 |
|---|---|---|---|---|---|---|---|
| Net sales | 385.0 | 344.6 | 357.3 | ~300 (UNVERIFIED est.) | 395.2 | 366.3 | 335.2 |
| GAAP op. income | 7.2 | 2.3 | 3.7 | n/a | -16.9 (incl. 25.1 restructuring) | 5.0 | -1.0 |
| OCF | -32.5 | 15.4 | 19.1 | n/a | -40.5 | 30.3 | 29.5 |

**Segments (continuing), Q3-26 vs Q3-25:**
- **Ag**: sales $156.9M vs $177.6M (-11.7%); GM **7.6% vs 13.2%**; op loss -$4.0M.
- **Consumer** (Carlstar/Titan Specialty): sales $120.9M (-3.3%); GM 27.6%, or 24.7% ex-$3.5M tariff refund; op income $13.3M.
- **EMC** (wheels/tires only): sales $57.4M (+5.0%); GM 7.1%; op loss -$1.8M.

The Consumer segment, acquired from AIP in 2024, is now the profit engine. Ag, which was the 2021-23 earnings driver, is losing money.

**Backlog / RPO:** none disclosed. This is a short-cycle OEM/aftermarket business with no RPO in XBRL. Contract liabilities were $9.5M at 2026-09-30 (XBRL ContractWithCustomerLiabilityCurrent); the $15.9M comparable at 2025-09-30 likely still included ITM. There is no hard order-book evidence of recovery. Management cites only "drop-in orders" and "strong aftermarket results in October" (call transcript), which is anecdotal.

**Net dollar retention:** not applicable (industrial OEM supplier).

**Customer concentration:** top-10 customers were **33%** of 2025 net sales (35% in 2024, 40% in 2023). **Deere alone was 10% / 11% / 13%** (10-K FY25 Item 1 and revenue note). There is a "Global Long-Term Agreement" with Deere dated 2024-11-01 (10-K exhibit 10.6(h)). Named customers are AGCO, Caterpillar, CNH, Deere, Hitachi, Kubota, Liebherr and Volvo. Concentration is falling, which is good for risk but means less Deere-cycle torque.

**Incremental and decremental margins:**
- *Continuing 9M-26 vs 9M-25:* revenue +$9.8M; adjusted EBITDA +$1.1M ($63.2M vs $62.1M), an ~11% incremental. GAAP operating income fell $26.1M because of restructuring; ex-restructuring it rose $1.3M (~13% incremental). The revenue delta is too small to be informative.
- *A last-4Q vs prior-4Q comparison cannot be done cleanly* on continuing ops, because Q4-24 and Q4-25 continuing figures are not disclosed. Consolidated XBRL TTM figures mix bases (a Stage-1 data issue).
- *Best evidence of cycle leverage is the Ag segment 2023 to 2025 (consolidated, 10-K FY25 segment note):* sales fell from $980.5M to $740.9M (-$239.6M) and gross profit from $163.0M to $92.7M (-$70.3M). That is a **~29% decremental gross margin.** Symmetrically, an Ag recovery back to ~$980M from today's ~$690M run-rate (9M-26 $518.6M) would add roughly **$80-85M of gross profit**. This is the core of the bull case.
- *Q3-26 Ag* shows the pain: -$20.7M sales and -$11.5M gross profit, a 55% decremental (input-cost inflation on top of under-absorption).

**DSO:** continuing AR $187.4M over Q3-26 sales of $335.2M gives **~51 days**. Q3-25 consolidated was $285.9M AR over $466.5M sales, ~56 days. Stable to slightly better.

**Inventory:** continuing inventory was $327.2M on 2026-09-30 vs $330.6M on 2025-12-31. Over Q3-26 COGS of $285.8M that is **~104 days**, versus ~108 days for Q3-25 consolidated ($465.9M over $395.6M COGS). Flat. Management says *channel* inventories are low (unverifiable).

**Other forensic flags:**
1. **Earnings quality.** 9M-26 gross profit includes $8.8M of one-off IEEPA tariff refunds, with ~$6M more expected in Q4. Adjusted EBITDA adds back the $27.4M Jackson closure. The Q4-26 guide was cut below the prior floor (Stage-1 web notes).
2. **The ITM sale is a related-party deal.** USCO is partly owned by One Equity Partners affiliates, and OEP's chairman Richard Cashin sits on Titan's board (10-Q Note 2). Titan booked a **$38.5M loss** on sale. The price is $207M plus ~$23M of adjustments against ITM FY26E adj. EBITDA of ~$40M, i.e. **~5.2-5.8x EBITDA**, below Titan's own ~7.3x as-reported multiple. The deal de-risks the balance sheet but is **not accretive to equity value at constant multiples**, and it removes ~40% of trough EBITDA ($40M of a $91-101M consolidated guide).
3. **Refinancing wall.** The $400M 7% notes are due April 2028, and the revolver springs to ~Jan-2028. After ITM proceeds, gross debt is roughly ~$330M against FY26E continuing adj. EBITDA of ~$56M, i.e. **~5.9x gross leverage**. A 2027 refinancing at a higher coupon looks likely. The call/redemption schedule of the notes is UNVERIFIED.
4. **Springing covenant.** A fixed-charge coverage test of 1.0x applies if revolver availability falls below the greater of $17M or 10% of the line cap. Availability was $56.4M at 2026-09-30.
5. **Russia.** Voltyre-Prom (64.3% owned) is ~5% of sales and ~7% of assets. Sanctions and expropriation are a tail risk.
6. **Contingent cash commitments.** Titan must buy the remaining 80% of Rodaros (a Brazilian wheel maker) in **2029 for $10-20M** (10-K FY25).
7. **Insiders and holders.** There have been no open-market insider purchases since Aug-2025 (3,500 shares at $8.56). AIP sold 3.04M shares at $8.95 in Mar-2026 and still holds 8.88M (13.75% of shares; ~0.6-0.7 months of 2026 average volume of 10-16M shares/month per yfinance), an overhang on any rally.

---

## 3. The nonlinear 1-5 year catalyst(s)

| # | Catalyst | Date / tracking | Why it could be under-modeled | Honest caveat |
|---|---|---|---|---|
| 1 | **ITM sale closes.** ~$241M of cash cuts net debt from ~$395M to ~$154M. | "Early January 2027", subject to regulatory approvals (Q3-26 Ex-99.1; 10-Q Note 2) | The equity is only $298M, so cutting net debt by ~60% materially lowers bankruptcy/refinancing tail risk. Proceeds could fund buybacks or tuck-ins. | The deal is already announced and priced. The stock fell from $6.78 (Sep-26 close) to $4.53 because EBITDA leaves with ITM. |
| 2 | **Ag equipment recovery** | Deere's FY27 outlook (issued late Nov-2026): **US/Canada large ag +5-15%**; South America flat to +5%; Europe flat to -5% (web summaries: zacks.com, benzinga.com, finimize.com; primary Deere release not fetched, so UNVERIFIED exact wording). Track Deere/CNH/AGCO production schedules quarterly. | Titan tires/wheels are fitted early in OEM builds and channel inventories are low, so orders could inflect quickly. Ag decremental GM of ~29% implies a ~$80M gross-profit recovery potential. | Management called "false starts" twice: 2026 was supposed to be the recovery year. Brazil is weak into Q1-27. Consensus FY27 EPS is still negative. |
| 3 | **First continuing-ops FY27 guide and updated mid-cycle EBITDA framework.** The old framework was $250M including ITM; the CFO said it "will be coming up with an update." | Q4-26 results, ~late Feb-2027 (FY25 10-K was filed 2026-02-26) | A credible continuing mid-cycle number around $190-210M would anchor a re-rating. | The new mid-cycle target is UNVERIFIED. The old framework was never achieved (FY25 consolidated adj. EBITDA was ~$88M on an XBRL OpInc+D&A basis). |
| 4 | **Refinancing the $400M 2028 notes** | Must happen in 2027 (revolver springs ~Jan-2028) | A clean refi removes the last solvency overhang. | Likely a higher coupon. A failed or expensive refi is the bear trigger. |
| 5 | **Jackson, TN closure savings.** Production ceased Q4-26 (~140 jobs; $27.4M of charges). | Ag gross margin in 2027 quarterly reports | Fixed-cost absorption gain. | **No savings target has been disclosed** (web search 2026-12-09). Benefit is UNVERIFIED. |
| 6 | **Trade protection.** AD/CVD orders on Indian OTR tires have been in force since March 2017; Titan Tire is petitioner in the ongoing Commerce reviews (prelim AD results 2026-06-01; CVD final 2026-03-19). | Federal Register (91 FR 13285 etc.) | Higher duty rates on BKT/ATC would help pricing. | These are incremental reviews, not a new case. Next sunset-review timing is UNVERIFIED. |
| 7 | **Bolt-on M&A / JV step-ups** (Rodaros 2029; Titan-Yuxiang JV) | 2027-2029 | Management targets "accretive" deals with ITM proceeds. | Management said there is "no imminent transaction on the scale of Carlstar". M&A can also destroy value. |

---

## 4. Moat and competitive reality

**Top competitors** (10-K FY25 Item 1 names them explicitly):
1. **Balkrishna Industries (BKT, India).** Low-cost ag/OTR tire leader; 16.9% operating margin and 16.9x EV/EBITDA (yfinance, 2026-12-09). Titan has fought BKT through AD/CVD cases since 2016, which is evidence that it cannot win on cost alone.
2. **Yokohama Rubber.** Owns Alliance Tire Group (ATG) and Trelleborg Wheel Systems (the 10-K lists "Alliance Tire Company" and "Mitas"). 16.3% operating margin; 5.7x EV/EBITDA (yfinance).
3. **Michelin and Bridgestone/Firestone.** Global ag radial incumbents with brand power. Bridgestone trades at 5.6x EV/EBITDA with a 13.3% operating margin (yfinance).

Wheel competitors listed: Accuride, GKN-successor Moveero, Maxion, Topy, Wheels India, Trelleborg and others.

**Why a larger incumbent hasn't crushed Titan:**
- Titan is "a primary source of steel wheels to the majority of its North American customers" (10-K).
- It sells **wheel + tire assemblies** ("one-stop shop") and builds them close to OEM plants (US, Brazil, Europe).
- It holds the **Goodyear farm-tire brand license** (royalty: $7.7M in 9M-26) and the Carlisle brand license through 2033.
- It has a long-term agreement with Deere.
- US AD/CVD orders on Indian OTR tires give it some protection.

**Why the moat is thin:**
- Titan's continuing gross margin is **15%** vs peers' **13-17% operating** margins. It is the high-cost producer.
- The 10-K says OEMs "could elect to manufacture their own products" and that competitors' price cuts "prompted Titan to reduce prices."
- Unionized US plants (Bryan, Freeport, Des Moines) have a USW contract through 2028-11-16 (10-K).

There is no hyperscaler threat; the threat is low-cost imports and the Yokohama/BKT cost curve.

**Hiring trends / customer reviews:** UNVERIFIED (not researched with tools in this run). The only verified headcount data point is the Jackson TN closure (-~140 jobs, March-2026 press coverage).

**Supply-chain positioning:** local-for-local manufacturing plus third-party low-cost sourcing (CEO on the Q3-26 call). Tariffs help imports-competing products, but input-cost inflation is lagging price ("our price lags the material cost," CFO).

---

## 5. Reverse-engineered math bridge (continuing ops; $M except per share)

**Common assumptions:**
- Starting FD shares 65.97M.
- Pro-forma net debt after the ITM close ~$155-165M.
- D&A ~$56M/yr (continuing 9M-26 $40.6M).
- Capex 3.0% of sales (own 2020-25 average ~2.97%, Stage-1 pack).
- Working capital at 12% of incremental sales.
- Cash tax = max($12M, 25% of PBT). The US valuation allowance keeps the tax rate on foreign profits.
- Rodaros 80% buy-in of ~$15M in 2029 (base/bull).
- NCI of $7M deducted.

**Exit multiples (EV/EBITDA), justified by TWI's own history** (yfinance year-end price x XBRL diluted shares + XBRL net debt):

| Year | EV/EBITDA | Cycle point |
|---|---|---|
| 2021 | 8.1x | recovery |
| 2022 | 5.1x at year-end (6.2x at the year high) | peak |
| 2023 | 6.0x | |
| 2024 | 8.9x | trough |
| 2025 | 10.1x | trough |

Peer EV/EBITDA (yfinance 2026-12-09): Yokohama 5.7x, Bridgestone 5.6x, AGCO 9.7x, Alamo 10.3x, BKT 16.9x.

Cyclicals get low multiples on peak EBITDA, so the bull uses 7.0x (above TWI's own peak-cycle multiple) and the base 6.0x.

| Line | Bear Y3 (FY29) | Bear Y5 (FY31) | Base Y3 (FY29) | Base Y5 (FY31) | Bull Y3 (FY29) | Bull Y5 (FY31) |
|---|---|---|---|---|---|---|
| Revenue | 1,400 | 1,500 | 1,600 | 1,700 | 2,000 | 2,100 |
| Adj. EBITDA margin | 5.0% | 6.0% | 7.5% | 8.0% | 12.0% | 11.5% |
| EBITDA | 70 | 90 | 120 | 136 | 240 | 242 |
| EBIT (op. margin) | 14 (1.0%) | 34 (2.3%) | 64 (4.0%) | 80 (4.7%) | 182 (9.1%) | 184 (8.7%) |
| Net interest | 34 (refi ~10%) | 33 | 26 | 22 | 20 | 12 |
| Tax | 12 | 12 | 12 | 14 | 40 | 43 |
| Net income | -32 | -11 | 26 | 44 | 122 | 129 |
| FCF (FCF margin) | -20 (-1.5%) | -6 (-0.4%) | 27 (1.7%) | 44 (2.6%) | 96 (4.8%) | 124 (5.9%) |
| Net debt at date | 241 | 261 | 150 | 71 | 21 | -219 (net cash) |
| Diluted shares (yearly dilution) | 69.0M (1.5%/yr: SBC at a low price) | 71.1M | 68.0M (1.0%/yr SBC + 401k) | 69.3M | 67.0M (0.5%/yr net of buybacks) | 67.6M |
| Exit multiple | 6.5x | 6.0x | 6.0x | 6.0x | 7.0x | 6.5x |
| EV | 455 | 540 | 720 | 816 | 1,680 | 1,570 |
| Equity value | 207 | 271 | 562 | 738 | 1,651 | 1,781 |
| **Implied price** | **$3.00** | **$3.82** | **$8.27** | **$10.65** | **$24.66** | **$26.33** |
| **Multiple of P0** | **0.66x** | **0.84x** | **1.83x** | **2.35x** | **5.45x** | **5.82x** |

Scenario descriptions:
- **Bear:** the ag trough runs through 2028. Brazil stays weak, Indian import pressure continues, and the 2028 notes are refinanced at ~10%. No equity raise is assumed; one is possible and would push the price lower.
- **Base:** a gradual recovery consistent with Deere's FY27 +5-15% NA large-ag guide. Ag sales recover about two-thirds of the way to 2023 levels, Consumer grows modestly, and EBITDA reaches ~$120-136M, about 2.2-2.4x the FY26 trough.
- **Bull:** a 2021-22-style ag up-cycle peaking around 2029-30. Ag returns to about $1.0-1.1B, Consumer to ~$0.6B with OEM wins, and EMC to ~$0.3B. Margins reach 12%, a continuing-ops level never demonstrated: 2022 consolidated *including* ITM was 11.5%.

The bull also needs:
- the market to pay 7x peak EBITDA;
- ITM proceeds plus FCF to reach net cash;
- no value-destroying M&A.

**What MUST be true for 10x ($45.25; ~$3.0B equity):**
- Continuing EBITDA of **$360-510M** at 6-8x EV/EBITDA (model output). That is **1.4-2.0x Titan's all-time-peak EBITDA of $249M** (2022, *including* ITM, on $2.17B revenue).
- Equivalently, ~$2.8-3.4B of revenue at 13-15% margins, or a 15x+ multiple on peak earnings.
- Practically, this needs transformational accretive M&A **plus** a supercycle **plus** a structural re-rating.
- There is **no precedent**. TWI's highest market cap in our data was ~$1.26B at the 2022 intra-year high (yfinance x XBRL shares), and the 2008 high was $38 per share on a much smaller share count.
- **10x is not a credible scenario.**

**Minimum conditions for 5x ($22.63; ~$1.49B equity):**
- Continuing EBITDA of **≥$190-255M** at 6-8x with zero to $200M net cash (model output). That means roughly **matching the 2022 all-time-peak EBITDA without ITM**, sustained long enough for the market to capitalize it at ≥7x.
- Pro-forma net debt converted to net cash.
- The 2028 refinancing done without dilution.
- The market cap must exceed TWI's prior cycle peak (~$1.26B) by ~20%.

**Stage-1 ceiling re-based:**
- Stage-1's 11.3x used consolidated revenue ($2.07B, including ITM) and a 12x EV/EBIT multiple.
- Re-basing to ~$1.40B continuing revenue (same 10% CAGR, 9.5% margin, 12x EV/EBIT) gives ~7.8x.
- Replacing 12x EV/EBIT with TWI's own 6.1-7.7x EV/EBIT at the 2022-23 year-ends gives **~4.3x**.
- **The screening ceiling does not survive re-basing.**

---

## 6. Probabilities

**Scenario weights: Bear 0.42 / Base 0.52 / Bull 0.06** (sum 1.00).

The bull weight is built as P(strong ag up-cycle peaking by 2030) × P(continuing ops convert to ≥12% EBITDA margin, never yet demonstrated) × P(market pays ≥7x peak EBITDA):

0.40 × 0.35 × 0.45 ≈ 0.06.

These sub-probabilities are judgmental, anchored on two facts:
- TWI's 2022 peak multiple of 6.2x.
- Ag decremental margins of ~29%.

**Adjustment chain, P5_touch:**
1. Base rate: mean P(touch ≥5x within 60 months) for $150M-$1B starting caps = **8.4%** across 7 windows (base_rates.json; range 3.7-11.3%).
2. ×0.75 survivorship haircut (the dataset counts only currently-listed names; haircut size UNVERIFIED): **6.3%**.
3. ×1.5 for a verified trough-cycle setup:
   - P/S at the 0th percentile of its 5Y range (Stage-1: 0.14x vs 0.22x min).
   - FY26 continuing adj. EBITDA margin ~4% vs 10.5-11.5% consolidated in 2022-23.
   - TWI's own history: 13.7% of monthly start-points since the 1990s touched ≥5x within 5 years, all from cyclical troughs (2002-04, 2009, 2019-20). The 2020 low of $1.23 reached a 2022 high of $19.81.
   - Result: **9.5%**.
4. ×0.5 because those past 5x episodes started from ~$75-200M market caps with heavy net debt (more equity torque). 5x now requires a **new all-time-high market cap (~$1.49B) on a business shrunk by the ITM sale**, plus ≥$190-255M of EBITDA, which is the 2022 peak without ITM. Result: **4.7%**.
5. ×0.85 for verified near-term negatives:
   - Q4-26 continuing adj. EBITDA guide is negative.
   - Consensus FY27 EPS is -$0.135.
   - Management's own "false start" admissions.
   - The $400M refinancing wall in 2027.
   - The AIP 13.75% overhang.
   - Result: **~4.0%**.
6. No further uplift for the ITM deleveraging or Deere's FY27 guide. Both are public and already reflected in step 3.

**P5_touch = 4.0%.**

**P5_terminal** (price on 2031-12-09 ≥ $22.63):
1. Base rate $150M-$1B terminal ≥5x = 4.5% mean.
2. ×0.75 survivorship = 3.4%.
3. ×0.6 because cyclical peaks mean-revert: TWI fell from its 2022 high of $19.81 to a 2024 year-end close of $6.79 (-66%, yfinance monthly).

**P5_terminal = 2.0%.** This is consistent with P(bull) = 6%: only the bull reaches 5x, and roughly a third of bull paths would still hold ≥5x on the exact date.

**P10_touch:**
1. Base rate $150M-$1B = 2.0% mean.
2. ×0.75 survivorship = 1.5%.
3. ×0.25 because it requires 1.4-2.0x the all-time-peak EBITDA and a market cap ~2.4x any level TWI has ever reached.

**P10_touch = 0.4%.**

Checks:
- P10_touch (0.4%) ≤ P5_touch (4.0%).
- P5_touch (4.0%) ≥ P5_terminal (2.0%).
- P5_terminal (2.0%) ≤ P(bull) (6%).
- Takeover at ≥5x P0 is negligible: no bid is known, and a cyclical at trough would draw a 30-60% premium, not 400%.

**CIO bar (P5_touch > 50%): NOT MET by a wide margin.**

---

## 7. Variant perception

**Consensus** (yfinance, fetched 2026-12-09):
- 4 analysts; mean price target **$9.25** (range $8-10); recommendation "strong_buy".
- FY26 EPS -$0.28 (4 analysts); **FY27 EPS -$0.135** (2 analysts, down from +$0.29 thirty days earlier).
- FY27 revenue $1.62B (3 analysts; range $1.50-1.82B; the ITM basis is inconsistent across analysts, UNVERIFIED).
- DA Davidson cut its target $13 to $10 on 2026-11-02 and stays Buy.

**What the market may be missing (bull variant):**
- The stock prices continuing ops at ~8x trough EBITDA and ~0.33x EV/sales pro forma, against 0.45-0.63x across 2021-25.
- Ag segment decremental gross margins of ~29% imply that a return of Ag sales to 2023 levels alone would add ~$80M of gross profit. That would more than double the FY26E continuing adj. EBITDA (~$56M).
- With net debt cut ~60% at ITM close, a normal recovery supports **~$8-11/share (1.8-2.4x)**. That is close to the sell-side targets, so **the base-case upside is not really a variant view.**

**Where consensus is probably right:**
- The ITM exit removes ~40% of trough EBITDA at a sub-7x price, so per-share earnings power falls.
- Continuing ops have never shown ≥12% EBITDA margins.
- Recovery timing has slipped twice.
- Cyclical 5x moves for TWI historically came from near-distress equity values, which today's post-deleveraging capital structure no longer offers.

**There is no verified variant that bridges to 5x.**

---

## 8. Data gaps and UNVERIFIED items

- **Q4-24 and Q4-25 continuing-ops results are not disclosed** (the 8-K recast covers only Q1/Q2). TTM continuing revenue (~$1,397M) uses an estimated ITM Q4-25 of ~$110M (UNVERIFIED). A true last-4Q vs prior-4Q incremental margin cannot be computed.
- **Unvested RSUs at 2026-09-30** are not disclosed in the 10-Q; the Dec-25 figure (1.03M) was used. 2026 grants are partially visible in Form 4s.
- **Exact ITM net proceeds** depend on closing adjustments (~$23M expected), FX, fees and the earnout; regulatory approval is pending.
- **Call schedule and refinancing terms** of the 7% 2028 notes were not verified.
- **Jackson TN closure annual savings:** not disclosed.
- **New continuing mid-cycle EBITDA framework:** management said it is pending; the old $250M figure included ITM.
- **Deere FY27 outlook figures** come from secondary web summaries; Deere's primary release was not fetched.
- Hiring trends, customer reviews and market-share data were not researched with tools (UNVERIFIED).
- Bull sub-probabilities (0.40 / 0.35 / 0.45) and the survivorship haircut (0.75) are judgmental.
- The Stage-1 snapshot's TTM revenue ($2,066.7M), Q3-26 capex (-$0.77M) and enterprise value ($686M) mix consolidated and continuing bases. They are superseded by this dossier.

---

## 9. Sources

**SEC EDGAR** (all fetched 2026-12-09 via `common.sec_text` / `sec_json`):
- 10-Q Q3-26, accn **0000899751-26-000083** (filed 2026-10-29): https://www.sec.gov/Archives/edgar/data/899751/000089975126000083/twi-20260930.htm
- 8-K Q3-26 earnings Ex-99.1, accn **0000899751-26-000084** (2026-10-29): https://www.sec.gov/Archives/edgar/data/899751/000089975126000084/q326earningsreleaseex99.htm
- 8-K recast for discontinued ops, accn **0000899751-26-000088** (2026-11-13): https://www.sec.gov/Archives/edgar/data/899751/000089975126000088/ex991october2026.htm
- 8-K ITM sale (Items 1.01/7.01), accn **0000899751-26-000069** (2026-09-25): https://www.sec.gov/Archives/edgar/data/899751/000089975126000069/ex9912026.htm
- 8-K CEO deferred comp / rabbi trust, accn **0000899751-26-000075** (2026-10-16)
- 8-K board appointment (Hoehn), accn **0000899751-26-000091** (2026-12-01)
- 10-K FY25, accn **0000899751-26-000007** (2026-02-26): https://www.sec.gov/Archives/edgar/data/899751/000089975126000007/twi-20251231.htm
- SC 13D/A (AIP), accn **0001193125-26-097269** (2026-03-06)
- XBRL companyfacts CIK0000899751 (annual cash and debt history); submissions JSON.

**Market data and consensus:**
- IBKR `get_price_snapshot`, conid 13073 (2026-12-09 18:32:18 UTC).
- yfinance 1.8: TWI info, estimates, upgrades/downgrades, holders, insider transactions, monthly price history since the 1990s; peer info for BALKRISIND.NS, 5101.T, 5108.T, DE, AGCO, CNH, ALG, LNN, TREL-B.ST (2026-12-09).

**Transcript and web:**
- Q3-26 earnings call transcript (company IR): https://s22.q4cdn.com/694576905/files/content_files/Q3-26-Transcript-_edited_-Final.pdf
- Deere FY27 outlook (secondary): https://zacks.com/stock/news/3036595/de-q4-earnings-call-points-to-a-gradual-farm-equipment-recovery, https://www.benzinga.com/node/63620352, https://finimize.com/content/deeres-2027-outlook-landed-short-of-wall-streets-bar
- Jackson TN closure: https://www.titan-intl.com/news-events/03182026-Titan-Jackson-Facility, https://www.european-rubber-journal.com/article/2098939/titan-to-close-us-tire-plant-in-consolidation-move
- OTR tires from India AD/CVD: https://www.federalregister.gov/documents/2026/06/01/2026-10866/certain-new-pneumatic-off-the-road-tires-from-india-preliminary-results-and-rescission-in-part-of, https://www.govinfo.gov/content/pkg/FR-2026-03-19/pdf/2026-05440.pdf

**Stage-1 inputs and calibration:**
- `01_screen/shortlist.json` (TWI entry), `01_screen/data/shortlist_enriched/TWI.json`, `TWI_press_release_scan.json`, `01_screen/data/triage/web_notes.json`, `01_screen/screen_report.md` §4-5
- `05_calibration/base_rates.json`
