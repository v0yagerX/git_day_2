# Discovery lens: Defense and space (drones/C-UAS, munitions and energetics, hypersonics, launch, satellites, defense electronics)

Run date: 2026-12-09. Universe: US-tradable small and mid caps ($150M-$5B), excluding OTC, China/HK/Macau issuers, pre-revenue shells, SPACs and pending acquisition targets.
Every figure below comes from a tool call made in this run: SEC EDGAR (XBRL companyfacts, submissions, 8-K/10-Q/6-K exhibits), yfinance 1.8, IBKR snapshots, or web search. The source sits next to each figure. Anything I could not verify is marked UNVERIFIED and left out of the math.

## Bottom line

**No name in this lens reaches P5_touch > 50%. Zero names meet the CIO bar.** The five best setups have honest P5_touch estimates of **5-8%**, roughly 1.0-1.4x the ~6% generic base rate. Returning zero would also have been defensible. I list these five because each has one verifiable, name-specific asset. None has the evidence a >50% call needs: contracted revenue that alone supports 5x, or assets well above price plus a forcing event.

**The lens is in a sector-wide bust.**
- Piper Sandler's Defense Technology Index fell 8.4% in November 2026, with AVAV -20.5% and KTOS -25.3%. The cited cause was lawmakers scaling back the proposed $1.5T FY27 defense budget (ZeroHedge, reposting Piper Sandler, via web search 2026-12-09).
- Drawdowns from 52-week highs (yfinance/IBKR, 2026-12-09): YSS -92%, RCAT -89%, SATL -80%, LUNR -78%, PL -78%, GILT -76%, RDW -74%, ONDS -74%, SPIR -73%, KRMN -71%, BKSY -69%, UMAC -68%, FLY -66%, AADX -63%, AVEX -61%.
- Many 2026 IPOs now trade far below their IPO prices. York listed at $34 and trades at $3.63.

### Why >50% is structurally out of reach (calibration done in this run)

1. **Generic base rate.** I recomputed it from `05_calibration/px_monthly.pkl` (7 start dates 2011-12 to 2021-06, start cap $150M-$5B, n=9,968): P(touch 5x within 60 months) = **5.9%**, P(touch 10x) = 1.3%.

2. **Conditional on drawdown** (start price divided by its trailing-12-month high):

   | Price / 12-month high | n | P(touch 5x) |
   |---|---|---|
   | <0.15 | 23 | 39% |
   | 0.15-0.30 | 118 | 31% |
   | 0.30-0.50 | 391 | 15% |
   | 0.50-0.70 | 977 | 12% |
   | ≥0.70 | 8,459 | 4.4% |

   These numbers are **heavily survivor-biased**. The universe contains only stocks still listed today at $150M-$10B, so crashed names that never recovered are absent. The 2021-06 cohort is the closest analogue to buying right after a thematic bubble peak, and its deep-crash bucket returned **0%**. In the post-bust cohorts (2022-06 and 2022-12 starts, only 47-53 months of forward data), the <0.30 bucket hit 17-29%. I apply a ~55-60% survivorship haircut. That gives a **realistic anchor of ~12% for names >70% below their high, ~8-9% at 0.3-0.5, and ~6-7% at ~0.7**.

3. **Driftless-GBM cross-check.** For a fairly priced stock, P(touch 5x in 5 years) is 9% at 60% vol, 12% at 70%, 16% at 100% and 18% at 120% (closed-form, computed here). Current 30-day realised vols (IBKR) are 93-123%, but vol mean-reverts.

4. **Doob bound.** P(touch 5x) ≤ E[S_T]/(5·S_0). A P5 above 50% needs an expected 5-year multiple above 2.5x, and that is only an upper bound. None of these names has contracted cash flows or asset values that support an expected multiple anywhere near 2.5x.

5. **Sector-beta caveat.** In the 2022-23 cohorts, a hand-picked set of today's surviving space and defense names (ASTS, PL, RDW, KTOS, RCAT, ATRO, KOPN) touched 5-24x during the 2024-25 mania. That set is selected on survival and is not a base rate. It does show that **this lens's upside is a correlated sector re-rating, not a set of independent name-specific bets.** Holding several of the names below does not diversify the main risk.

## Search funnel

| Source | Query | Result |
|---|---|---|
| yfinance `yf.screen` (region us; NMS/NYQ/NGM/NCM/ASE; cap $120M-$6B) | 13 industries: Aerospace & Defense, Communication Equipment, Scientific & Technical Instruments, Electronic Components, Specialty Chemicals, Semiconductors, Specialty Industrial Machinery, Computer Hardware, Electrical Equipment, Security & Protection, IT Services, Telecom Services, Metal Fabrication | 305 rows (42 in A&D) |
| yfinance fast_info / info | ~110 lens tickers, including 2025-26 defense IPOs (AVEX, LYNX, AADX, YSS, HAWK, VOYG, FLY, KRMN, ELMT, XTND, SWMR, FBDT, ARXS, BETA, QSPC, ELRY, PUSA, DPC) | price, cap, 52-week range, margins, cash, debt |
| SEC XBRL companyfacts and submissions | ~32 names | quarterly revenue, GP, OI, cash, debt, dei cover shares |
| SEC filing text | YSS Q3 release and 8-K; BKSY Q3 EX-99.1; ELMT Q3 EX-99.1 plus 8-Ks of 2026-09-14 (DoW investment) and 2026-09-30 (DLA); AVEX Q3 EX-99.1 and 10-Q; RCAT Q3 EX-99.1; GILT Q3 6-K and Oct 6-Ks; CMTL 8-K 2026-06-15 (sale to Gilat); SATL Q3 EX-99 and 10-Q | figures below |
| Web search | sector selloff; YSS crash and short report; RCAT guidance withdrawal; AVEX Q3; GILT guidance cut; BKSY Q3; ELMT IPO and tungsten; 2026 defense IPO list (Renaissance) | causes of moves, context |
| IBKR snapshots | ELMT, BKSY, AVEX, YSS, GILT, SATL | live price, 52-week stats, 30-day vol |

Names checked quantitatively: ~75. Deep dives: ELMT, BKSY, YSS, SATL, GILT, AVEX, RCAT.

---

## Candidate 1: The Elmet Group (NASDAQ: ELMT), US tungsten/refractory-metals platform with a DoW anchor investment and an HPM (counter-drone) division

| Item | Value | Source / date |
|---|---|---|
| Price | **$17.90** (bid 17.92 / ask 17.97). 52-week high $25.46, low $12.48. 30-day realised vol 104%. IPO price $14.00 (Apr 2026) | IBKR conid 876426090, 2026-12-09 18:51:37 UTC; IPO price from Renaissance/web |
| Shares / cap | 30,660,942 common (cover 2026-11-04) gives **$549M**. Adding DoW warrants (5,675,506 penny + 1,891,835 at $15.92) gives 38.23M fully diluted, **$684M** | SEC dei; 8-K 0001213900-26-099734 |
| Revenue | TTM **$257.0M**. 9M-26 $202.0M vs $146.6M (**+37.7%**). Q3 $79.6M (+55.6%) | XBRL; Q3 EX-99.1 (0001628280-26-072288) |
| Margins | TTM GM **25.1%** (Q3 31.3%). TTM operating margin **3.4%** (GP $64.5M less opex $55.7M); Q3 operating margin 15.1%. TTM adj. EBITDA $38.1M; Q3 $17.0M | Q3 EX-99.1 |
| Backlog | **$347.4M**, up 298% YoY (1.35x TTM revenue) | Q3 EX-99.1 |
| Cash / debt | Cash $105.7M; debt $36.6M. **Class A redeemable preferred held by DoW: $200.6M redemption value** (up to $450M if all tranches are drawn). Inventory $152.8M (+$85.5M YTD) | Q3 EX-99.1 balance sheet; XBRL |
| Share count | IPO'd Apr 2026, so no 3-year history (n/a). Post-IPO: 29.98M to 30.66M, plus 7.57M DoW warrants (+24.7% potential) | SEC dei; 8-K |

**Catalysts.**
- **Signed 2026-09-14:** the DoW committed up to $450M of preferred, $200M funded so far. Further $50M tranches become available from **~2027-03-14** (six months after closing).
- **Same date:** the **DLA awarded an IDIQ with a $2B ceiling, of which $150M is guaranteed and funded**, to supply tungsten concentrates and sodium tungstate to the National Defense Stockpile.
- **2026-09-30:** a separate $36M DLA award for molybdenum/tungsten alloys (8-K 0001213900-26-104913).
- **Pending:** acquisition of Osram's tungsten/molybdenum operations in Germany (closing date UNVERIFIED). Elmet also put $125M into Masan High-Tech Materials and committed ~$150M to a Blue Moon Springer tungsten JV in Nevada (Q3 release).

**5x math.**
- Target **$89.50**. On ~38.2M diluted shares that is ~$3.42B of equity. The DoW preferred adds $0.2-0.45B, less net cash, so EV ≈ $3.6-3.9B.
- At 16x EV/EBITDA that requires **~$230M EBITDA by ~2030-31**: 6x TTM ($38M) and 3.4x the Q3 run-rate ($68M annualised). That implies revenue of ~$0.9-1.0B at ~24% EBITDA margin, or 3.5-3.9x TTM.
- Plausibility by input:
  - Revenue: needs most of the $2B DLA ceiling exercised. Only $150M is guaranteed.
  - Margin: needs today's elevated tungsten pricing to persist. Q3 margins were helped by "increased raw material pricing" (release).
  - Execution: the $165M capex plan, the JV and the Osram integration have to land without equity dilution.
- Each input is plausible on its own; all three together make the bull case.
- Precedent: a government-anchored critical-minerals platform (the MP Materials-style structure) can re-rate sharply. Elmet's 52-week high, however, was only 1.42x today's price.

**P5_touch_quick adjustment chain**
1. Generic base 5.9%. ELMT sits at 0.70 of its 52-week high with 104% vol; the haircut drawdown anchor gives **7%**.
2. Verified government anchor (DoW preferred plus warrants, a $2B-ceiling DLA IDIQ with $150M funded), a 4x backlog jump, and the margin inflection: **×1.4, giving ~10%**.
3. 5x needs ~6x EBITDA growth. Pricing tailwinds could reverse. The penny warrants and senior preferred dilute and lever the common, and a heavy investment programme is under way: **×0.8, giving ~8%**.
4. Doob check: my expected 5-year multiple is ~1.5x, so the bound is ~30%.

**P5_touch_quick = 0.08.**

**Red flags.** Revenue partly rides on tungsten prices. The preferred ranks senior, and the DoW holds 19.9% voting power plus a board seat. Inventory has ballooned. The DLA IDIQ is a ceiling, not funded revenue. A resale S-1 filed 2026-11-24 creates an overhang. There is insider Form 4 activity (Nov-Dec 2026). The company has been public only since April 2026.

---

## Candidate 2: BlackSky Technology (NYSE: BKSY), Gen-3 imagery inflection to GAAP operating profit

| Item | Value | Source / date |
|---|---|---|
| Price | **$16.43** (bid 16.38 / ask 16.42). 52-week high $52.75, low $14.62. 30-day vol 99% | IBKR conid 725797137, 2026-12-09 18:44:53 UTC |
| Shares / cap | 41,398,708 (cover 2026-11-02), giving **$680M** | SEC dei |
| Revenue | TTM **$132.1M** (FY25 $106.6M - 9M25 $71.4M + 9M26 $96.9M). 9M YoY **+35.8%**. Q3 $42.8M (+118%) | XBRL; Q3 EX-99.1 (0001753539-26-000154) |
| Margins | Cost of sales excl. D&A 21% of revenue in Q3, so GM (excl. D&A) **~73%** (yfinance TTM 73.4%). TTM operating margin **-22.8%** (OI -$30.1M); **Q3 GAAP OI +$0.4M**. Q3 adj. EBITDA $12.8M (30%) | XBRL; release |
| Guidance | FY26 revenue $140-150M, adj. EBITDA $18-24M (raised twice). Q4 adj. EBITDA guided flat to down sequentially | release |
| Backlog | ~$355M, roughly flat vs ~$380M after Q1 | web (Earnings Whispers / Finviz summary); UNVERIFIED in SEC text |
| Cash / debt | Cash, restricted cash and short-term investments $231.1M; long-term debt (converts) $219.9M, so **roughly zero net cash**. Capex guide $50-60M | release; XBRL |
| 3-yr share CAGR | **+32%/yr** (142.99M/8 = 17.87M split-adjusted at 2023-11-06, to 41.40M at 2026-11-02) | SEC dei |

**Catalysts.**
- BlackSky was named exclusive provider for a $1B France/UAE-led consortium's initial 50-satellite very-high-resolution constellation (Q3 release). The contract value attributable to BKSY is UNVERIFIED.
- Gen-3 constellation: the 5th satellite was deployed in Sept 2026. Seven are expected by YE26 and the 8th in early 2027 (web analysis; UNVERIFIED).
- Q4/FY26 results ~Feb-Mar 2027 (date UNVERIFIED).

**5x math.**
- Target **$82.15**, which is **1.56x the 52-week high**, so it needs new highs. On ~45M diluted shares (assumes some convert or ATM dilution) that is ~$3.7B equity and EV.
- At 8x sales that needs ~$460M revenue. At 25x EBITDA it needs ~$150M EBITDA.
- From the FY26 guide midpoint of $145M, a 26% CAGR reaches ~$460M by 2031.
- Plausibility: possible if the sovereign constellation business scales. But it needs both high growth and a premium multiple, and backlog has been flat.

**P5_touch_quick adjustment chain**
1. Base 5.9%. BKSY sits at 0.31 of its 52-week high; the haircut 0.3-0.5 bucket anchor is **~9%**.
2. Verified operating inflection (first GAAP operating profit, 30% adj. EBITDA margin, guidance raised twice) and a sovereign-constellation win: **×1.15, giving ~10%**.
3. The 5x target is above the prior mania high. Backlog is flat, shares have diluted 32%/yr, and the Q4 guide is soft: **×0.8, giving ~8%**.

**P5_touch_quick = 0.08.**

**Red flags.** Persistent dilution. Convertible debt roughly equal to cash. Heavy capex. Lumpy Q3, helped by mission-solutions deliveries. A $19.7M derivative gain inflated Q3 net income. Concentration in US and foreign governments.

---

## Candidate 3: York Space Systems (NYSE: YSS), busted 2026 satellite-bus IPO, EV below one year of revenue

| Item | Value | Source / date |
|---|---|---|
| Price | **$3.63** (bid 3.63 / ask 3.65). 52-week high $44.47; IPO price $34.00 (Jan 2026). 30-day vol 121% | IBKR conid 849557888, 2026-12-09 18:53:05 UTC; web (Renaissance) |
| Shares / cap | 135,569,398 (cover 2026-11-10), giving **$492M** | SEC dei |
| Revenue | 9M-26 $293.1M vs $280.9M (**+4.3%**). Q3 $84.2M (**-7%**). FY26 guide $380-400M, "midpoint 32% below" the prior guide (web). yfinance TTM $398.4M (UNVERIFIED in SEC) | Q3 release (0001628280-26-073422); XBRL |
| Margins | 9M GM **20.4%**. 9M operating margin -328% including a **$749.7M goodwill impairment**; **-72% excluding it** (includes $103.5M IPO-related SBC). Q3 adj. EBITDA -$27.6M | release |
| Backlog / pipeline | Backlog **$581.0M** (1.2x market cap). Pipeline $14.9B | release |
| Cash / debt | Cash $308.9M; long-term debt $146.2M; $150M revolver availability (total liquidity $459M). **9M operating cash flow -$248.4M**; acquisitions -$183.3M | release |
| Share count | IPO'd Jan 2026, so n/a. 129.7M (2026-05) to 135.6M (2026-11) | SEC dei |

**Catalysts.**
- Proposed acquisition of Outlook Industries (unmanned ground systems; terms UNVERIFIED) announced in Nov 2026.
- FY27 outlook at the Q4 report (~Mar 2027; date UNVERIFIED).
- Space Force SDN task orders already won. Management expects "awards we expect to compete for in 2027" (release).
- Permanent CFO appointed 2026-11-12.

**5x math.**
- Target **$18.15**. That is still **47% below the $34 IPO price** and below the 26-week high of $34.69.
- Assume ~180M shares after a likely raise or acquisition paper: ~$3.3B equity.
- Fundamental route: 2x sales on ~$1.6B revenue (4x 2026), or 15x on ~$220M EBITDA from negative today. That is implausible in 5 years without mega-awards.
- The realistic route is another space-sector re-rating back toward the IPO valuation on modestly better numbers.

**P5_touch_quick adjustment chain**
1. Base 5.9%. YSS sits at 0.08 of its 52-week high; the haircut deep-crash anchor is **~12%**. The busted-IPO and 2021-06-cohort analogue argues lower.
2. Positives: EV ~$330M vs ~$390M revenue, backlog of 1.2x cap, and a 5x target still below the IPO price: ×1.0.
3. Negatives: short report (Wolfpack, May 2026, alleging the main program was scrapped; via web), a 32% guidance cut, Q3 revenue down 7%, burn that implies a raise within ~12-18 months, an acquisition-driven $750M impairment and serial M&A dilution: **×0.5, giving ~6%**.

**P5_touch_quick = 0.06.**

**Red flags.** Cash burn. Likely dilution. Short-seller allegations. Goodwill impairment. M&A roll-up strategy. Concentration in a single government customer. CFO turnover in Aug 2026.

---

## Candidate 4: Satellogic (NASDAQ: SATL), EO satellite maker turning sovereign constellation sales into revenue

| Item | Value | Source / date |
|---|---|---|
| Price | **$2.37** (bid 2.37 / ask 2.38). 52-week high $12.00; open 52 weeks ago $1.76. 30-day vol 123% | IBKR conid 774786526, 2026-12-09 18:52:56 UTC |
| Shares / cap | 143,510,122 Class A + 10,582,641 Class B = 154.09M (9/30/26), giving **$365M** | 10-Q Q3-26 (0001874315-26-000058) |
| Revenue | TTM **$44.3M** (FY25 $17.7M - 9M25 $11.5M + 9M26 $38.1M). 9M YoY **+232%**. Q3 $16.0M (+342%), of which $9.5M Space Systems (satellite delivery) | XBRL; Q3 release (0001437749-26-036168) |
| Margins | GM **79.5%** (yfinance TTM; UNVERIFIED in SEC). 9M operating margin **-22%** (OI -$8.4M); Q3 -14% | XBRL; yfinance |
| Contracts | RPO $66.9M at 9/30. A ~$37M sovereign agreement for three in-orbit satellites was signed after quarter-end; sovereign deals total ~$67M over the past year | release |
| Cash / debt | Cash $106.5M; **secured convertible notes $86.0M at fair value** (conversion terms UNVERIFIED) | release |
| 3-yr share CAGR | UNVERIFIED (a foreign private issuer before its US redomicile; no comparable dei series) | - |

**Catalysts.** Transfers of in-orbit satellites under the new sovereign agreement, expected complete by mid-2027 (release). The Merlin program is "fully funded through customer contracts" (release).

**5x math.**
- Target **$11.85**, about equal to the 52-week high of $12.00. On ~170M diluted shares that is ~$2.0B of equity.
- At 10x sales that needs ~$200M revenue, 4.5x TTM. Revenue is lumpy satellite sales.
- Plausibility: low-moderate. The stock reached the 5x level within the last 12 months, but only in a mania (it rose ~7x from $1.76).

**P5_touch_quick adjustment chain**
1. Base 5.9%. SATL sits at 0.20 of its 52-week high; the haircut anchor is **~12%**.
2. Revenue is lumpy and one-off. It includes non-cash Palantir-agreement revenue. The scale is small, and the secured converts are senior: **×0.45, giving ~5%**.

**P5_touch_quick = 0.05.**

**Red flags.** Lumpy, non-recurring satellite sales. Secured converts. History of losses. Dependence on SpaceX launch. Founder/Argentine operating roots; US-domiciled now, per SEC filings (NC address).

---

## Candidate 5: Gilat Satellite Networks (NASDAQ: GILT), satcom ground equipment at ~3.7x EV/EBITDA, pivoting to defense

| Item | Value | Source / date |
|---|---|---|
| Price | **$5.11** (bid 5.10 / ask 5.12). 52-week high $20.93, low $4.50. 30-day vol 93% | IBKR conid 269756, 2026-12-09 18:51:53 UTC |
| Shares / cap | 77.06M (Q3-26 weighted basic; 78.83M diluted), giving **$394M** | Q3 6-K (0001178913-26-005109) |
| Revenue | TTM **$486.3M** (FY25 $451.7M - 9M25 $314.7M + 9M26 $349.4M). 9M YoY **+11.0%**. Q3 -1%. **FY26 guide cut to $455-475M** (from $500-520M) | 20-F XBRL; Q3 6-K |
| Margins | 9M GM **33.1%**; 9M GAAP operating margin **4.9%**. FY26 adj. EBITDA guide $61-63M | Q3 6-K |
| Defense | Q3 defense revenue $36.9M, **+53% YoY** | Q3 6-K |
| Cash / debt | Cash $260.3M; convertible note $96.2M; long-term loan $2.0M, so **net cash ~$162M, EV ~$232M (3.7x EBITDA guide)**. Pending: purchase of Comtech's satellite and space communications business for **$157.5M cash** (base price), closing expected by YE26, which takes post-deal net cash to ~$15M | Q3 6-K; CMTL 8-K 0001104659-26-073803 |
| 3-yr share CAGR | **+11.6%/yr** (57.02M at 2023-12-31 to 77.06M Q3-26 weighted) | 20-F dei; 6-K |

**Catalysts.**
- Comtech satcom deal close (by YE26). Management says it will "more than double defense revenues in 2027".
- FY27 guidance (~Feb 2027; date UNVERIFIED).
- Sovereign LEO/GEO constellation ground orders.

**5x math.**
- Target **$25.55**, which is **above the 52-week high**. On ~85M diluted shares (with the convert) that is ~$2.2B, and EV ≈ $2.15B after the deal.
- At 12x that needs ~$180M EBITDA, ~3x the 2026 guide (Comtech-business EBITDA UNVERIFIED).
- Plausibility: low. The commercial segment is shrinking, and Gilat's own history shows max touches of 3.1-3.3x in the 2022-23 cohorts.

**P5_touch_quick adjustment chain**
1. Base 5.9%. GILT sits at 0.24 of its 52-week high; the haircut anchor is **~12%**.
2. Very low EV/EBITDA, profitable, defense growing 53%: ×1.0. Being cheap does not by itself produce a 5x.
3. A hardware-multiple business with three guidance cuts in 2026, Hughes Chapter 11 bad debt, a 5x target above any recent price, and a leveraging acquisition: **×0.4, giving ~5%**.

**P5_touch_quick = 0.05.**

**Red flags.** Repeated guidance cuts. Customer insolvency (Hughes Ch.11). Launch-delay dependence. Israel geopolitical risk. Integration risk on the Comtech unit. The convert.

---

## Rejected or not returned (one line each)

- **AVEX (AEVEX)**: The best operating business in drones (FY26 guide revenue $820-840M, adj. EBITDA $128-132M; 10-Q / Q3 EX-99.1). But the full Up-C share count is 69.20M Class A + 57.57M Class B = 126.8M, so cap is **$2.10B**, not the $1.15B yfinance shows. That puts it at ~17x EV/EBITDA, and 5x needs a $10.5B cap. P5 ~4%.
- **RCAT (Red Cat)**: Q3 revenue $11.8M at a GP of $0.07M. Operating loss -$43.4M per quarter. 9M operating cash flow -$156.8M against $242.7M cash. FY guidance withdrawn and Gauntlet II lost (EX-99.1, 2026-11-16). The runway is about five quarters, so dilution is likely. P5 ~5%.
- **UMAC**: Q3 revenue $13.9M, operating loss -$8.4M (XBRL). Shares 16.8M to 51.9M since Mar-25. 5x = $2.9B cap on ~$55M run-rate revenue.
- **ONDS**: Shares 77M (Nov-24) to 571M (Aug-26). Q3 operating loss -$189.5M (XBRL). Cap $2.3B.
- **SPIR**: Operating loss ~-$20M per quarter on ~$18M revenue. Insider 144 sales Nov-Dec 2026.
- **LUNR, RDW, PL, FLY, VOYG, HAWK, BETA, KRMN, LYNX, AADX**: Caps of $1.3-4.5B mean 5x requires $6.6-22.6B. Most have heavy burn or dilution (RDW shares 75.6M to 250.2M; FLY operating loss ~-$100M per quarter; KRMN debt ~$1.0B; LYNX and AADX are 2026 PE roll-up IPOs with leverage).
- **KTOS ($6.0B), AVAV ($7.0B), ASTS ($10.5B), RKLB ($39B), MRCY ($5.4B), DPC ($5.0B, UK castings), MDA ($5.1B), ARXS ($23B)**: Above the $5B cap ceiling, or not in the lens.
- **XTND, PDYN, SWMR ($128M), FBDT ($47M), AIRO ($107M), DPRO ($96M), SIDU ($97M), SPAI, BYRN**: Below the $150M floor, or sub-scale with heavy burn (XTND Q3 operating loss -$35.4M on $14.9M revenue).
- **PUSA (Powerus)**: Golf-course company merged into drones; shares 27M to 171M in Nov 2026; $8.5M revenue. Quasi-shell.
- **QSPC, ELRY**: Pre-revenue (yfinance shows no revenue). Excluded.
- **SPCE**: Revenue ~$0.4M per quarter, operating loss ~-$60M per quarter, shares 35.5M to 151.7M since Feb-25, debt $216M.
- **AMRO**: Cash $5.0M vs debt $23.0M; negative gross margin. Distress.
- **TSAT**: Debt $4.1B vs cap $2.4B. Equity is a levered option on Lightspeed. Not small-cap risk-adjusted.
- **NPK, MPTI, FEIM, KOPN, ESP, CODA, DCO, ATRO, CDRE, TATT, PKE, BKTI, ULBI**: Steady defense or electronics compounders (or sub-$150M). There is no path to 5x in 5 years at reasonable multiples. P5 ≤3%.
- **CMTL**: $29M cap. Selling its satcom unit to Gilat. Distressed.
- **BBAI**: Q3 operating loss -$100M; shares 289M to 481M.

## Sources

- IBKR price snapshots (conids 876426090, 725797137, 873538145, 849557888, 269756, 774786526), 2026-12-09 18:44-18:53 UTC.
- yfinance 1.8 `yf.screen`, `fast_info` and `info`, 2026-12-09.
- SEC EDGAR XBRL companyfacts: CIKs 2101698 (ELMT), 1753539 (BKSY), 2086587 (YSS), 1874315 (SATL), 897322 (GILT), 2096300 (AVEX), 748268 (RCAT) and others; pulled 2026-12-09.
- ELMT: Q3 EX-99.1 (acc. 0001628280-26-072288); 8-K 2026-09-14 (0001213900-26-099734); 8-K 2026-09-30 (0001213900-26-104913).
- BKSY: Q3 EX-99.1 (0001753539-26-000154).
- YSS: Q3 press release (0001628280-26-073422); 8-K 2026-11-10 (0001628280-26-073414).
- SATL: Q3 release (0001437749-26-036168); 10-Q (0001874315-26-000058).
- GILT: Q3 6-K (0001178913-26-005109); Comtech 8-K 2026-06-15 (0001104659-26-073803).
- AVEX: Q3 EX-99.1 (0001193125-26-460685); 10-Q (0002096300-26-000030).
- RCAT: Q3 EX-99.1 (0001628280-26-074169).
- Web:
  - [ZeroHedge / Piper Sandler, defense tech round trip](https://zerohedge.com/military/defense-tech-stocks-complete-round-trip-investors-seek-shelter-big-primes)
  - [Fool, YSS crash](https://www.fool.com/investing/2026/11/13/why-york-space-systems-stock-just-crashed/)
  - [Stocktwits, YSS Jefferies cut](https://stocktwits.com/news-articles/markets/equity/yss-stock-sinks-to-record-low-jefferies-slashes-price-target-by-60-sees-materially-longer-path-to-positive-ebitda/cNbRObbR9fy)
  - [Satellite Today, Gilat guidance cut](https://www.satellitetoday.com/finance/2026/11/11/launch-delays-and-slow-rollouts-push-gilat-to-downgrade-2026-outlook/)
  - [Finviz, BKSY Q3 skeptic note](https://finviz.com/news/417260/blackskys-record-gen-3-quarter-delivers-margin-breakout-and-higher-guidance-but-backlog-satellite-timing-and-a-soft-q4-setup-keep-the-market-skeptical)
  - [Renaissance, Lyntris / First Breach IPO week](https://www.renaissancecapital.com/IPO-Center/News/121252/US-IPO-Weekly-Recap-Lyntris-and-First-Breach-lead-a-defense-heavy-week)
  - [Webull, RCAT -34% on guidance withdrawal](https://www.webull.com/news/15939540284665856)
  - [Fool, AEVEX Q3](https://www.fool.com/investing/2026/11/12/why-aevex-stock-is-up-today/)
  - [VoxelMatters, Elmet IPO](https://www.voxelmatters.com/the-elmet-group-raises-120-million-in-nasdaq-ipo-backed-by-refractory-metal-am-patent/)
- Calibration: `05_calibration/px_monthly.pkl` and `01_screen/data/universe_raw.csv`, recomputed in this run (script at /tmp/claude-0/s/834364320345/scratchpad/search/cond_br.py).
