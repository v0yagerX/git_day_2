# CAL — Caleres, Inc. — Stage-2 Bull Dossier (Archetype B)

## 0. Header

| Field | Value |
|---|---|
| Ticker / Company | CAL / Caleres, Inc. (NYSE; CIK 14707; fiscal year ends Saturday nearest Jan-31) |
| Archetype | B (depressed-margin recovery / re-rating) |
| **P0** | **$8.86**: IBKR `get_price_snapshot` conid 194318432 (SMART), status REALTIME, last-trade ts 1796841442 = **2026-12-09 18:37:22 UTC**, bid/ask 8.86/8.87. yfinance cross-check $8.865 (2026-12-09). |
| 52-week range | $8.61 to $15.01 (IBKR misc_statistics, 2026-12-09). The stock fell from $13.75 (close 2026-11-18) to $8.89 (close 2026-12-09), -35% in three weeks (yfinance daily). |
| Date | 2026-12-09 |
| 5x / 10x price | 5.0 x P0 = **$44.30**, which equals the unadjusted all-time high of $44.51 (2024-08-23, yfinance). 10.0 x P0 = **$88.60**. |
| One-line thesis | A cheap, cash-generative footwear portfolio (Brand Portfolio TTM adj. EBIT $125.7M alone exceeds the whole company's EV/EBIT-implied value at P0) with a real recovery path. Base case ~2x by FY2031. A 5x requires record margins + a record multiple + heavy buybacks at the same time, and 10x is essentially out of reach. **Honest answer: NO on 5-10x.** |

---

## 1. Verified Financial Baseline

Every cell: value | source | period/date. TTM = the four quarters ended 2026-10-31 (Q4 FY25 + Q1-Q3 FY26).

| Metric | Value | Source | Period / date |
|---|---|---|---|
| Price (P0) | $8.86 | IBKR snapshot conid 194318432 | 2026-12-09 18:37:22 UTC |
| Basic shares outstanding | 34,512,958 (includes ~1.77M unvested restricted shares, which are participating securities) | 10-Q cover, acc. 0000014707-26-000178 | as of 2026-11-27 |
| Weighted basic / diluted shares (EPS) | 32.730M / 32.918M | 8-K Ex-99.1 Sched. 6, acc. 0000014707-26-000172 | Q3 FY26 (13 wks to 2026-10-31) |
| Market cap (basic, P0) | **$305.8M** | derived 34.513M x $8.86 | 2026-12-09 |
| PSUs (stock-settled, at target) | 306,056 outstanding at 2026-01-31 (max = target; no options outstanding; weighted-avg exercise price "—") + 539,656 granted 2026 (2026-28 period) = **845,712 upper bound** (part of the 2023 award may have vested or been forfeited in 2026: UNVERIFIED) | 10-K FY25 Item 12 equity plan table & Note 16, acc. 0000014707-26-000053; 10-Q Note 13 | 2026-01-31 / 2026-10-31 |
| Director RSUs | 80,748 granted in 9M FY26, payable in cash or stock (historical RSUs are cash-settled; total outstanding UNVERIFIED) | 10-Q Note 13 | 9M to 2026-10-31 |
| Stock-price-incentive (SPI) awards | 469,045 shares, earned only at average closes of $19 / $22 / $25 during 2026-28. **Out of the money at P0 and excluded from TSM**; included in the bull case | 10-Q Note 13 (modified 2026-09-11) | 2026-10-31 |
| Options / warrants / converts | None. No options in the equity-plan table, no convertible or warrant instruments in the 10-Q | 10-K Item 12; 10-Q Note 11 | 2026-10-31 |
| **Fully diluted shares (TSM at P0)** | **35.439M** = 34.513 + 0.846 + 0.081 | derived | 2026-12-09 |
| FD market cap | $314.0M | derived | 2026-12-09 |
| Cash (+ST investments) | $36.7M (no ST investments) | 10-Q balance sheet / XBRL CashAndCashEquivalentsAtCarryingValue | 2026-10-31 |
| Debt | **$266.4M** ABL revolver (SOFR + spread; $700M facility subject to borrowing base; matures **2030-06-27**; $329.0M availability; $7.6M LCs). No term loans, converts, royalty or synthetic-royalty financing | 10-Q Note 11 / XBRL LinesOfCreditCurrent | 2026-10-31 |
| Operating lease liabilities (not included in EV below) | $625.1M ($123.3M current + $501.8M non-current); lease cash paid $128.8M in 9M FY26 | 10-Q balance sheet & Note 10 | 2026-10-31 |
| **Enterprise value (ex-leases)** | **$535.5M** (basic) / $543.7M (FD) | derived: mkt cap + 266.4 - 36.7 | 2026-12-09 |
| EV incl. operating leases | $1,160.6M (yfinance shows $1,148.8M) | derived; yfinance `enterpriseValue` | 2026-12-09 |
| TTM revenue | **$2,849.3M** (+5.5% YoY; ~$143M of the $147M increase is the non-comparable Stuart Weitzman acquisition: $86.4M H1-FY26 + $56.4M Q4-FY25) | XBRL RevenueFromContractWithCustomerIncludingAssessedTax; 8-K Ex-99.1 (Q3 FY26, Q4 FY25) | TTM to 2026-10-31 |
| Q3 FY26 revenue | $792.2M (+0.3% YoY); Famous Footwear $405.1M (-3.3%, comps -2.6%); Brand Portfolio $395.1M (+3.0%) | 8-K Ex-99.1, acc. 0000014707-26-000172 | Q3 FY26 |
| TTM gross margin | 47.0% GAAP; **45.1% ex the $55.6M IEEPA tariff refund** booked in COGS (prior-year TTM 43.3%) | XBRL GrossProfit; 10-Q Note 17 (IEEPA, Commitments & Contingencies) | TTM to 2026-10-31 |
| TTM operating margin | 3.45% GAAP ($98.3M); **1.5% ex tariff refund** ($42.7M); **2.2% adjusted** ($62.8M = 9M FY26 adj $74.4M + Q4 FY25 adj -$11.6M) | XBRL OperatingIncomeLoss; 8-K Ex-99.1 Sched. 5 (Q3 FY26 and Q4 FY25, acc. 0000014707-26-000039) | TTM to 2026-10-31 |
| Segment TTM adj. EBIT | Brand Portfolio **$125.7M on $1,453M (8.7%)**; 9M FY26 adj. margin 10.7%. Famous Footwear **$17.5M on $1,453M (1.2%)**. Corporate/elims **-$80.4M** | 8-K Ex-99.1 Sched. 5 (Q3 FY26 + Q4 FY25) | TTM to 2026-10-31 |
| TTM FCF | $90.1M (OCF $138.2M - capex $48.1M); $86.5M after $3.6M capitalized software. **Includes ~$57.4M of tariff refund cash; ~$30M ex-refund** | XBRL NetCashProvidedByUsedInOperatingActivities, PaymentsToAcquirePropertyPlantAndEquipment; 8-K cash flow | TTM to 2026-10-31 |
| FY2025 FCF (clean year) | $35.3M (OCF $103.2M - capex $63.7M - software $4.1M) | 10-K FY25 / XBRL | FY ended 2026-01-31 |
| SBC % revenue | 0.46% ($13.2M TTM) | XBRL ShareBasedCompensation | TTM to 2026-10-31 |
| 3-yr share count CAGR | **-1.0%/yr** (diluted WASO 33.933M at Q3 FY23 to 32.918M at Q3 FY26) | XBRL WeightedAverageNumberOfDilutedSharesOutstanding | 2023-10-28 to 2026-10-31 |
| Net share issuance from equity plans | 912,946 shares in 9M FY26 (vs 569,865 in 9M FY25). Buyback: 250,000 shares in 9M FY26; 3,116,055 remain authorized (2022 program) | 10-Q Note 13, Note 5, Part II Item 2 | 9M to 2026-10-31 |
| Dividend | $0.07/qtr ($7.18M paid in 9M FY26); IBKR yield 3.2% | 8-K cash flow; IBKR snapshot | 2026-12-09 |
| Valuation at P0 | EV/Sales 0.19x; EV/TTM adj. EBIT 8.5x; EV/TTM adj. EBITDA (62.8 + 48.2 D&A) 4.8x; P/E on FY26 adj.-EPS guide midpoint $1.45 = 6.1x; P/E on FY27 consensus $1.99 = 4.45x | derived; guidance from 8-K Ex-99.1; consensus from yfinance `earnings_estimate` | 2026-12-09 |
| Short interest | 3.71M shares = 11.1% of float (as-of date UNVERIFIED) | yfinance `info` | fetched 2026-12-09 |

**FY2026 guidance (8-K, 2026-12-03):** sales up low-to-mid single digits; GAAP EPS $2.47-$2.57, which includes **$1.23/sh of tariff refunds**; adjusted EPS $1.40-$1.50, **cut from $1.50-$1.65** (which had been reaffirmed on 2026-11-19); interest $16-17M; tax 25-27%; capex $52-55M. Q4 FY26 adjusted EPS -$0.05 to +$0.06, with sales down LSD.

---

## 2. SEC Filing & Unit-Economics Forensics

**Documents read:** the Q3 FY26 10-Q (acc. 0000014707-26-000178, filed 2026-12-08); the Q3 FY26 8-K Ex-99.1 (acc. 0000014707-26-000172, 2026-12-03); the 11/19/2026 pre-announcement 8-K (acc. 0001104659-26-130237); the FY2025 10-K (acc. 0000014707-26-000053, filed 2026-04-02); the Q4 FY25 8-K Ex-99.1 (acc. 0000014707-26-000039); and the Q3 FY26 call transcript (Motley Fool via Webull, 2026-12-03).

| Item | Finding | Source |
|---|---|---|
| Backlog / RPO | No RPO; the model is retail and wholesale. Brand Portfolio **wholesale backlog of $332.2M at 2026-01-31 vs $260.2M at 2025-02-01 (+27.7%)**, but this includes Stuart Weitzman (acquired 2025-08-04), so the organic change is UNVERIFIED. The 10-Q does not update backlog. On the call, management said they are "more cautious than a year ago" on Brand Portfolio orders. | 10-K FY25 Item 1 "Backlog"; transcript |
| Net dollar retention | Not applicable. | — |
| Customer concentration | No single customer at 10% or more is disclosed. Named "most significant" customers: Famous Footwear (internal), Amazon, Nordstrom/Rack, Zappos, DSW, TJX, Kohl's, Ross, Macy's, Dillard's, Walmart, QVC. **Supplier concentration is the real risk: Nike, Skechers and adidas = ~24% of consolidated net sales** (2025, 2024, 2023), with no long-term contracts. | 10-K FY25 Items 1, 1A, Note 8 (segments) |
| Incremental margin (TTM vs prior TTM) | Revenue +$147.3M (2,849.3 vs 2,702.0). GAAP op. income +$57.6M (98.3 vs 40.7), a **39% incremental margin, but that is entirely the $55.6M one-off tariff refund**. Ex-refund: +$2.0M (**1.4%**). Adjusted: $62.8M vs $68.0M = **-$5.3M (-3.6%)**. ~97% of the revenue gain was the acquired, loss-making Stuart Weitzman business. **Underlying incremental economics are flat to negative.** | XBRL quarterly series; 8-K Sched. 5 (Q3 FY26, Q4 FY25) |
| Segment trend: Famous Footwear | Op. margin 7.7% (FY23) → 5.6% (FY24) → 3.1% (FY25) → **0.9% GAAP / 1.3% adj. (9M FY26)**. Comps -2.3% FY25 and -3.7% 9M FY26; Q3 athletic -7.6% vs fashion +3.5%; TTM sales/sq ft $225 vs $231. Stores: 798 vs 823; 50 closures planned in FY26 vs ~26 at the start of the year. | 10-K FY25 Note 8 segment tables; 10-Q MD&A; transcript |
| Segment trend: Brand Portfolio | Op. margin 11.4% (FY23) → 10.0% (FY24) → 2.5% GAAP / 4.1% adj. (FY25, SW losses) → **10.7% adj. (9M FY26)**; Q3 adj. GM 47.4% (+510 bp), "about half" from the lower tariff environment (CFO on the call). Stuart Weitzman: adj. op. loss -$23.3M in FY25, -$4.5M in H1 FY26, "narrowed meaningfully" in Q3. | 10-K; 8-K Sched. 5; transcript |
| DSO | 21.5 days (AR $186.8M / Q3 sales $792.2M x 91) vs 20.8 days a year earlier. Slight deterioration; AR +3.3% vs sales +0.3%. | XBRL AccountsReceivableNetCurrent; 8-K |
| Inventory | $676.1M vs $678.2M YoY (-0.3%) against sales +0.3%. DIO 140 days vs 134 (COGS lower on tariffs). Q2 FY26 inventory was +8.8% YoY ($754.2M), so the excess has been worked down. Lifestyle-athletic inventory is "flat YoY with better aging" (CFO). | XBRL InventoryNet; transcript |
| Cash conversion | 9M FY26 OCF $75.4M vs $40.5M includes the $57.4M refund (collected in Q2; "substantially all" claims received). Debt fell $88.6M YoY, funded largely by the refund. **The refund is non-recurring.** | 10-Q Note 17 & MD&A Liquidity |
| Long-run margin history | GAAP op. margin FY2012-FY2025: 3.0, 3.9, 4.9, 5.2, 3.7, 4.6, 0.0 (impairments), 3.6, -22.9 (COVID), **7.4 (peak FY21)**, 7.2, 6.9, 5.5, 0.2. Median ≈ 4%. The Stage-1 "own peak" of 7.4% is the stimulus-era high, not a normal level. | XBRL companyfacts OperatingIncomeLoss / SalesRevenueGoodsNet / RevenueFromContract… |
| Accounting flags | GAAP FY26 EPS is inflated by $1.23 of tariff refunds (gain-contingency model, ASC 450-30). Restructuring charges recur every year (FY25 $20.9M; 9M FY26 $5.2M net). Interim CFO from 2026-01-21; Karpel became CFO 2026-05-20. No 4.01 or 4.02 items, no 13D. | 10-Q Note 6, Note 17; 8-K 2026-05-20 (acc. 0000014707-26-000062); EDGAR submissions |

---

## 3. The Nonlinear 1-5 Year Catalyst(s)

| # | Catalyst | Date / trackability | What would make it nonlinear | Evidence & honesty check |
|---|---|---|---|---|
| 1 | **Famous Footwear strategic review** with an external partner | Underway; "more in the coming months"; FY27 plan likely with Q4 FY26 results (~mid-March 2027; last year's was 2026-03-19; exact 2027 date UNVERIFIED) | Aggressive fleet rationalization (closing well beyond 50/yr), a shift to fashion/kids, and **potentially** a separation or sale that lets the market value Brand Portfolio on a brand multiple | Transcript (2026-12-03): the review aims to "sharpen competitive differentiation and improve financial performance" and "examine… right to win". **The call did not mention a sale, separation or spin-off.** Stage-1 framing of a "potential separation" is UNVERIFIED and should not be modeled as a base case. |
| 2 | **Famous leadership change** | David Law succeeds Brian Costello in Q1 FY2027 (Feb-Apr 2027) | A new merchant-led leader, combined with the review, could reset the division | 8-K 2026-11-19 (acc. 0001104659-26-130237) |
| 3 | **Brand Portfolio margin durability + Stuart Weitzman to breakeven** | Quarterly segment disclosure | BP at a sustained ≥11% adj. margin with Stuart Weitzman at breakeven adds ~$20M+ EBIT vs FY25 (SW adj. op. loss -$23.3M FY25) | 8-K Sched. 5. Risk: half of the Q3 GM gain is tariff-driven. |
| 4 | **Tariff regime** | Section 301 rates imposed 2026-07-24; USTR proposed new Section 301 tariffs on 14 countries on **2026-11-25, possibly effective 2027** | Benign outcome: BP keeps ~250 bp of tariff relief. Adverse outcome: reverses it | 10-Q MD&A "Known Trends". Sourcing via own operations ($451.0M in 2025): Vietnam $284.7M, China $88.4M, Cambodia $45.3M, India $11.0M (10-K). Which countries are on the 14-country list is UNVERIFIED. |
| 5 | **Capital return at trough prices** | 3,116,055 shares authorized (~9% of shares); debt now $266.4M vs $355.0M a year ago | Retiring 15-25% of shares below $15 is the single biggest per-share lever in any 5x path | 10-Q Part II Item 2; MD&A Liquidity |
| 6 | Management incentives | SPI awards earn at $19 / $22 / $25 average-close thresholds during 2026-2028; 2026-28 PSUs | Aligns management with a 2-3x price, not 5x | 10-Q Note 13 |
| 7 | Refinancing | ABL matures 2030-06-27 | Not a risk at current leverage; a borrowing-base squeeze is a bear-case tail | 10-Q Note 11 |

**What could be mispriced:** at P0 the market values CAL at ~4.45x FY27 consensus EPS ($1.99, yfinance) and an EV of $535M. On TTM numbers, Brand Portfolio alone (adj. EBIT $125.7M) minus half of corporate costs (~$40M) is ~$85M of EBIT. At 8x that is ~$680M, more than today's EV, which implies **Famous Footwear is being valued below zero**. This is the strongest honest bull point. It supports a 2-3x re-rating, **not** 5-10x (see the SOTP check in Section 5).

---

## 4. Moat & Competitive Reality

**Top direct competitors (with evidence):**
1. **Designer Brands (DBI / DSW)**: family and branded footwear chain. It is in CAL's 10-K peer group and is also a CAL wholesale customer. yfinance (2026-12-09): EV/Sales 0.48x (incl. leases), op. margin 2.3%. The same channel stress applies.
2. **Shoe Station Group (formerly Shoe Carnival, SCVL)**: the closest family-footwear chain comparable; in CAL's 10-K peer group. Q3 2026: Shoe Carnival comps -3.7%, gross margin -570 bp to 31.9%, $18M goodwill impairment, FY outlook cut (FashionUnited, 2026-11-25). Evidence that the weakness is channel-wide, not just a Caleres execution problem.
3. **Steve Madden (SHOO)**: the most direct competitor to Sam Edelman and the women's fashion Brand Portfolio; in CAL's 10-K peer group. yfinance: op. margin 6.6%, EV/EBITDA 12.6x (incl. leases), which shows what a brand-only multiple looks like.
   Others: Genesco (GCO), Wolverine (WWW); Skechers left the peer index after going private (10-K FY25 Item 5).

**Can a larger incumbent crush them?** There is **no durable moat**. The 10-K itself says the industry has "low barriers to entry" and that larger competitors have "greater financial, marketing and technological resources". Famous Footwear's top suppliers (Nike, Skechers, adidas; ~24% of sales) are also DTC competitors, and they allocate scarce product by channel. Third-party reporting (Nasdaq/Zacks, FY2026) says Nike's wholesale rebuild is centered on Foot Locker, JD Sports, Dick's and Academy; Famous is not named (that inference is UNVERIFIED). Partial defenses: Famous gained share within "Shoe Chains" (8-K, Q3 FY26); the kids category is a differentiator (10-Q); a vertical loop puts four owned or licensed brands (Dr. Scholl's, LifeStride, Naturalizer, Blowfish Malibu) in Famous' top 20 (10-Q); and BP licensed products are ~14% of BP sales, which is a license-renewal risk (10-K).

**Hiring / reviews / supply chain:** ~10,000 employees (5,000 full-time, 5,000 part-time) at 2026-01-31 (10-K); the prior-year headcount trend is UNVERIFIED. The company is cutting costs ("belt-tightening", 12 accelerated store closures, severance in the Q3 restructuring). Customer reviews were not researched (UNVERIFIED). Supply chain: Asia-concentrated (Vietnam ~63% of directly sourced dollars), plus own factories in Port Washington, WI (Allen Edmonds) and the Dominican Republic (10-K). This is a tariff-exposed position with no cost advantage over peers.

---

## 5. Reverse-Engineered Math Bridge (MANDATORY)

**Conventions:** Year 3 = FY2029 (ends ~2030-01-31, nearest to Dec-2029). Year 5 = FY2031 (ends ~2032-01-31). Starting point: FD shares 35.44M; net debt $229.7M (2026-10-31); D&A $48.2M/yr (TTM XBRL `Depreciation`); tax 26% (guide 25-27%); interest 5.5% on revolver plus $1M fees (FY26 guide $16-17M on ~$300M average). FCF = NI + D&A - capex - ΔWC. Buybacks are funded only from FCF after dividends, at prices consistent with each path. Exit multiple = EV(ex-lease)/EBIT, because rent sits above EBIT.

**Why these exit multiples:** CAL's own EV(ex-lease)/TTM-EBIT at quarter ends from Q3 FY23 to Q3 FY26, on normal earnings, ranged **5.4x-7.6x** (computed from yfinance closes × XBRL diluted shares + XBRL revolver - cash, / XBRL TTM operating income). At the 2024-08-23 all-time high ($44.51) it was ~8.9x. Today it is 8.5x on depressed TTM adj. EBIT. Peers (yfinance EV incl. leases / EBITDA, 2026-12-09): SHOO 12.6x, WWW 12.3x, DBI 11.1x, GCO 10.5x, BOOT 11.4x. **Bear 7.5x** (trough EBIT is capitalized at a higher multiple, as today). **Base 6.5x** (middle of own range). **Bull 8.0x** (above own normal range, just under the ATH-moment multiple; gives the brand-mix shift some credit).

| Line | Bear Y3 (FY29) | Bear Y5 (FY31) | Base Y3 | Base Y5 | Bull Y3 | Bull Y5 | **10x-required Y5** |
|---|---|---|---|---|---|---|---|
| Revenue ($M) | 2,720 | 2,660 | 2,930 | 2,990 | 3,100 | 3,350 | 3,350 |
| Operating margin | 1.8% | 1.5% | 3.8% | 4.0% | 6.0% | 7.0% | **7.9% to 9.9%** |
| EBIT ($M) | 49.0 | 39.9 | 111.3 | 119.6 | 186.0 | 234.5 | 266 to 332 |
| Interest ($M) | 13.2 | 11.3 | 12.4 | 7.9 | 14.7 | 12.9 | ~0 |
| Tax @26% → Net income ($M) | 26.4 | 21.1 | 73.2 | 82.7 | 126.7 | 164.0 | ~195 to 245 |
| FCF ($M) / FCF margin | 29.6 / 1.1% | 24.3 / 0.9% | 63.4 / 2.2% | 72.9 / 2.4% | 102.9 / 3.3% | 132.2 / 3.9% | ~170+ / 5%+ |
| Dilution assumptions | +1.0M sh/yr SBC, no buybacks (~2.8%/yr) | same | +1.0M/yr SBC, $15M/yr buybacks at $11-19 (net ≈0) | same | +0.6M/yr SBC, $40-90M/yr buybacks at $16-66; SPI +0.47M in FY31 | same | net -24% (to 27.0M) |
| Diluted shares (M) | 38.44 | 40.44 | 34.92 | 35.25 | 30.52 | 29.12 | 27.0 to 30.0 |
| Exit EV/EBIT | 7.5x | 7.5x | 6.5x | 6.5x | 8.0x | 8.0x | 8.0x to 9.0x |
| EV ($M) | 367 | 299 | 724 | 777 | 1,488 | 1,876 | 2,392 to 2,658 |
| Net debt at date ($M) | 168 | 140 | 133 | 42 | 201 | 147 | 0 |
| Equity value ($M) | 199 | 160 | 591 | 736 | 1,287 | 1,729 | 2,392 to 2,658 |
| **Implied price** | **$5.18** | **$3.95** | **$16.92** | **$20.87** | **$42.19** | **$59.38** | **$88.60** |
| **Multiple of P0** | **0.58x** | **0.45x** | **1.91x** | **2.36x** | **4.76x** | **6.70x** | **10.0x** |
| Implied P/E (sanity) | 7.5x | 7.6x | 8.1x | 8.9x | 10.2x | 10.5x | ~11x |

(Bridge script and full yearly output: /tmp/claude-0/s/834364320345/scratchpad/CAL/bridge.py and bridge_out.json.)

**Scenario narratives**
- **Bear:** Famous comps keep falling (lifestyle-athletic slump, supplier allocation), store closures are only partly accretive, new Section 301 tariffs hit BP margins, the dividend is held, and there are no buybacks. Adj. margin is stuck at 1.5-2.0%, below FY26E's ~2.75%. A plausible but not extreme path given the Q4 guide (Famous sales down MSD) and peer evidence (Shoe Carnival -570 bp GM).
- **Base:** Close to consensus (FY27 rev $2,878M, EPS $1.99 per yfinance). Margin recovers to the long-run ~4% median by FY31. Debt is paid down to ~$40M net. Result: ~2x.
- **Bull (strongest honest case):** The Famous review works (division margin back to ~5%, the FY24 level); BP keeps ≥11% margins and grows ~6%/yr internationally; Stuart Weitzman turns profitable; company margin reaches 6% by FY29 and **7.0% by FY31, roughly the all-time high (7.4% in FY21)**; ~$360M of FCF retires ~18% of shares net; and the market pays 8x EBIT (10.5x P/E, above CAL's ~9.3x trailing P/E at its 2024 peak). **This reaches ~4.8x at Y3 and touches 5x around FY2029-30, ending at ~6.7x.**

**What MUST be true for 10x ($88.60 by FY2031):** all of the following at once:
1. EBIT of **$266-332M**, i.e. a 7.9-9.9% operating margin on ~$3.35B revenue. This is **above the company's all-time peak of 7.4%** (FY2021 stimulus year) and roughly 2x its 14-year median.
2. A **≥8-9x EV/EBIT multiple** (≈11x P/E), at or above the multiple that printed only at the 2024 all-time high.
3. **Net share count down ~15-24%** (to 27-30M) *and* net debt near zero, both funded from FCF.
4. Or a transformational event: Famous sold or separated at a full price *and* Brand Portfolio re-rated to SHOO-like 12x EBITDA *and* BP doubling EBIT. Even a generous SOTP (BP EBIT $233M at 11x after $50M of corporate costs, Famous at 6x $40M EBIT, 29M shares) gives only ~$75/sh (~8.5x).
→ **Assessment: not a realistic path. P10_touch ≈ 0.2%.**

**Minimum conditions for 5x ($44.30 = the 2024 all-time high):** any one of these combinations by FY2029-31:
- Operating margin **≥5.3%** on ~$3.1B revenue (EBIT ≥$163M; FY24 was 5.5% GAAP) **plus** an 8.5x EV/EBIT multiple **plus** ~15% net share reduction (to ~30M); **or**
- Operating margin **≥7.5%** (a new record) at a 7x multiple with no buybacks; **or**
- Margin ≥5.8% at 7x with shares cut to ~27M.
Each requires Famous Footwear to recover from a 1.3% to a ≥5% segment margin. That is the single biggest uncertainty, and current trends (comps -3.7% YTD, Q4 guide down MSD, guidance cut twice in two weeks) point the other way.

---

## 6. Probabilities

**Scenario probabilities:** Bear **0.40** / Base **0.55** / Bull **0.05** (sum = 1.00).
Bull decomposition (correlated): Famous margin back to ≥5% (~20%) × BP holds ≥11% with growth through the tariff regime (~50%) × re-rating to ≥8x plus buyback execution (~60%) ≈ 6%, rounded down to 5% because the latest data (Dec-3 guide cut, "softening demand") is moving the wrong way.
Probability-weighted Y5 multiple ≈ 0.40×0.45 + 0.55×2.36 + 0.05×6.70 ≈ **1.8x** (before ~$1.40/sh of dividends), at the top of the base-rate median of 1.1-1.8x.

**Adjustment chain: P5_touch** (anchor: base_rates.json, $150M-$5B bucket "typical ~6%"; the $150M-$1B sub-bucket where CAL sits ranges 3.7%-11.3%, but survivor bias is uncorrected → **anchor 7.0%**)
1. × 0.6: mature, ~1% organic-growth footwear retailer/wholesaler; the 5x population in the base rate is dominated by high-growth names → 4.2%
2. × 1.5: trough valuation (EV/Sales 0.19x; P/S at the 0th percentile of its 5-yr range per Stage-1; -35% in 3 weeks) and demonstrated convexity (the stock went $3.12 → $15.65 in 9 months of 2020 and later to $44.51; yfinance) → 6.3%
3. × 0.6: **5x P0 = the all-time high**, which was set at record-class TTM EBIT (~$180M). A 5x needs full earnings and multiple recovery, not mean reversion → 3.8%
4. × 0.85: Famous Footwear (half of sales) in secular or cyclical decline: comps -3.7% YTD, athletic -7.6%, closures nearly doubled, guidance cut 2026-12-03 after being reaffirmed 2026-11-19; peer Shoe Carnival comps -3.7% → 3.2%
5. × 0.9: tariff regime risk (Section 301 proposal of 2026-11-25; ~half of BP's GM gain is tariff-driven) → 2.9%
6. × 1.35: name-specific positives: no converts or warrants, SBC 0.46% of revenue, 3.1M-share buyback authorization usable at trough prices, ABL to 2030 with $329M availability, BP 10.7% adj. margin, no refinancing wall → **3.9% → P5_touch = 4%**
Cross-check against scenarios: P(bull) 5% × P(touch | bull) ~75% + ~0.3% from base or takeover tails ≈ 4%. ✓ A takeover at ≥$44.30 is not credible outside the bull case: it would be a ~5x premium.

**P5_terminal:** anchor ~3.0% (bucket terminal rates 0.9-5.9%; sub-bucket median ~4%) × the same factors (0.6 × 1.5 × 0.6 × 0.85 × 0.9 × 1.35 = 0.56) ≈ 1.7%. Scenario cross-check: 5% × P(≥5x at Y5 | bull) ~45% ≈ 2.3%. → **P5_terminal = 2%** (≤ P(bull) ✓; ≤ P5_touch ✓).

**P10_touch:** anchor ~1.2% (0.5-2.4%) × 0.6 × 1.5 × 0.25 (10x = $88.60 = 2x the all-time high and needs above-record margins; see Section 5) × 0.85 × 0.9 × 1.35 ≈ 0.2% → **P10_touch = 0.2%**.

**Verdict vs CIO bar (P5_touch > 50%): FAILS by an order of magnitude (4% vs >50%).** The user's requirement of >50% confidence in 5-10x within 5 years is **not met** by CAL. Keep searching.

---

## 7. Variant Perception

- **Consensus (yfinance, 2026-12-09, n = 2 analysts):** FY26 EPS $1.42 (range $1.40-$1.45); **FY27 EPS $1.99, down from $2.27 ninety days ago** (eps_trend); FY27 revenue $2,878M (+1.3%); mean target $15.50 (low $13, high $18). Rating history: Loop Capital (Hold), Seaport (Buy, target cut to $21 then lower; dates per TipRanks/TheFly unclear). The post-Dec-3 targets for these two analysts are UNVERIFIED. Finviz (2026-12-03) reports Q3 adj. EPS of $0.60 vs a $0.65 consensus and a FY guide below a $1.63 consensus. The period mapping is unclear, so this is UNVERIFIED.
- **What the market prices:** 4.45x FY27 consensus EPS means the market does not believe consensus (estimates are still falling) and is valuing Famous Footwear below zero.
- **Where the bull could be right (what the market may miss):** (a) SOTP: Brand Portfolio alone is worth roughly the entire EV. (b) Stuart Weitzman's losses (-$23M adj. in FY25) are closing; reaching breakeven is a mechanical EBIT tailwind. (c) Debt fell by $88.6M YoY, and FCF in a normal year ($35-70M) is 10-20% of market cap, so buybacks at $9 are highly accretive. (d) Management's SPI awards target $19-25.
- **Where the bear is right (what bulls may miss):** (a) The FY26 "recovery" is partly tariff relief: GAAP EPS includes $1.23 of refunds, and about half of BP's Q3 GM gain is tariff-driven. (b) Underlying incremental margins are negative. (c) Famous' supplier dependence (24% of sales from three brands) and the lifestyle-athletic slump are structural risks. (d) The Q4 guide implies a weaker exit rate into FY27. (e) No insider open-market buying in the last 6 months (Stage-1 yfinance Form-4 scan; no Form 4s after 2026-11-03 in EDGAR as of 2026-12-09), even after a 35% drawdown. (f) Short interest is 11% of float.
- **Net variant view:** CAL is plausibly mispriced as a **value / 2x** idea (base 1.9-2.4x). The market is not missing a **5-10x** story, because none exists without record margins and a record multiple at the same time.

---

## 8. Data Gaps & UNVERIFIED Items

1. The strategic review's partner identity, scope and timeline: UNVERIFIED. No disclosure of a sale or separation process (transcript; 10-Q has no mention).
2. Exact Q4 FY26 earnings date (estimated mid-March 2027 from the 2026-03-19 precedent): UNVERIFIED.
3. Outstanding PSUs at 2026-10-31: an upper bound of 845,712 is used. Vesting or forfeiture of the 2023 award during 2026 is UNVERIFIED. Total outstanding director RSUs and their settlement form are UNVERIFIED. The share reserve added by the May-2026 S-8 is UNVERIFIED.
4. Organic backlog change (the FY25 backlog includes Stuart Weitzman) and any backlog update after January 2026: UNVERIFIED.
5. Which countries the 2026-11-25 Section 301 proposal covers, and the tariff rates: UNVERIFIED.
6. Prior-year headcount trend and customer-review data: UNVERIFIED (not researched).
7. Sell-side detail beyond yfinance's two-analyst consensus: UNVERIFIED. Several web summaries mislabel periods. One (Fox Business / web search summary) says Caleres "kept" the $1.50-1.65 guide, which **contradicts the SEC 8-K of 2026-12-03 (cut to $1.40-1.50)**; the SEC filing is used.
8. Date of the short-interest figure (yfinance): UNVERIFIED.
9. Historical EV/EBIT multiples use quarter-end closes × weighted diluted shares and the revolver as the only debt (leases excluded). They are approximations, not point-in-time cover share counts.
10. Stage-1 inputs corrected here: the Stage-1 ceiling used the 7.4% "own peak" margin. That was the FY2021 stimulus year; the 14-year median is ~4%. The Stage-1 TTM operating margin (3.4%) and FCF include the one-off $55.6M / $57.4M tariff refund.

---

## 9. Sources

**SEC EDGAR (CIK 0000014707):**
- 10-Q for quarter ended 2026-10-31, acc. **0000014707-26-000178**, filed 2026-12-08: https://www.sec.gov/Archives/edgar/data/14707/000001470726000178/cal-20261031x10q.htm
- 8-K Ex-99.1, Q3 FY26 results, acc. **0000014707-26-000172**, 2026-12-03: https://www.sec.gov/Archives/edgar/data/14707/000001470726000172/cal-ex99d1.htm
- 8-K Ex-99.1, Famous leadership transition and Q3 pre-announcement, acc. **0001104659-26-130237**, 2026-11-19: https://www.sec.gov/Archives/edgar/data/14707/000110465926130237/cal-ex99d1.htm
- 10-K FY2025 (FYE 2026-01-31), acc. **0000014707-26-000053**, filed 2026-04-02: https://www.sec.gov/Archives/edgar/data/14707/000001470726000053/cal-20260131x10k.htm
- 8-K Ex-99.1, Q4 FY25 results, acc. **0000014707-26-000039**, 2026-03-19: https://www.sec.gov/Archives/edgar/data/14707/000001470726000039/cal-20260319xex99d1.htm
- 8-K (CFO appointment), acc. **0000014707-26-000062**, 2026-05-20
- XBRL companyfacts and submissions JSON, https://data.sec.gov/api/xbrl/companyfacts/CIK0000014707.json and https://data.sec.gov/submissions/CIK0000014707.json (fetched 2026-12-09)
- Stage-1 data pack: /home/user/git_day_2/10x_research_run/01_screen/data/shortlist_enriched/CAL.json (XBRL quarterly series, fetched 2026-12-09T17:02:49Z)

**Market data:**
- IBKR connector `get_price_snapshot`, conid 194318432, 2026-12-09 18:37:22 UTC (last $8.86, REALTIME, 52-wk $8.61-$15.01, yield 3.2%)
- yfinance 1.8 (Yahoo), fetched 2026-12-09: CAL info, earnings_estimate / revenue_estimate / eps_trend, upgrades_downgrades, daily history (ATH $44.51 on 2024-08-23; 2020 low $3.12); peer info for DBI, GCO, SHOO, WWW, BOOT, CROX, RCKY, WEYS
- Base rates: /home/user/git_day_2/10x_research_run/05_calibration/base_rates.json (computed 2026-12-09)

**Web (accessed 2026-12-09):**
- Q3 2026 earnings call transcript (Motley Fool via Webull), 2026-12-03: https://www.webull.com/news/16032378477290497
- Fox Business, "Famous Footwear parent to close 50 stores by year-end": https://www.foxbusiness.com/retail/famous-footwear-parent-close-50-stores-year-end-sneaker-demand-slumps
- FashionUnited, Caleres Q3 pre-announcement / leadership shift (2026-11-20): https://fashionunited.com/news/business/caleres-cuts-q3-profit-forecast-and-announces-famous-footwear-leadership-shift/2026112075872
- FashionUnited, Shoe Station Group Q3 2026 (2026-11-25): https://fashionunited.com/news/business/shoe-station-group-trims-full-year-outlook-as-promotional-pressure-weighs-on-q3-sales/2026112575930
- Finviz, Caleres Q3 reaction: https://finviz.com/news/429834/caleres-shares-fall-407-as-third-quarter-earnings-miss-estimates-and-annual-outlook-falls-below-consensus and https://finviz.com/news/429862/caleres-lands-in-line-but-a-guidance-cut-and-famous-footwears-slide-overshadow-brand-portfolio-margin-gains
- TipRanks/TheFly analyst target history (undated in results): https://www.tipranks.com/news/the-fly/caleres-price-target-lowered-to-21-from-24-at-seaport-research-thefly
- Nike wholesale rebuild context (Nasdaq/Zacks, FY2026): https://www.nasdaq.com/articles/nikes-wholesale-rebuild-key-its-earnings-stability
