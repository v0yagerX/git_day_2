# Skeptic quick-screen: BW (Babcock & Wilcox Enterprises, Inc.), lenses: power_grid_nuclear, ai_infra_semis

Date: 2026-12-09. Role: skeptic. I treated the discovery write-ups as too optimistic: 06_search/power_grid_nuclear.md (Candidate 3, P5 0.08) and 06_search/ai_infra_semis.md (Candidate 2, P5 0.09). I re-derived every figure below from primary sources fetched in this session: IBKR, SEC EDGAR filings and XBRL, and yfinance. Secondary web sources are labelled as such.

**Verdict: REJECT (do not advance to a deep dive). P5_touch_skeptic = 0.07.**

BW is a real, US-domiciled, NYSE-listed operator with ~$1B of TTM revenue and positive adjusted EBITDA, so no hard exclusion applies. No single flaw is fatal in the existential sense. The case fails on probability.

- About 88% of the $2.5B backlog is one contract with Base Electron, a pre-revenue, Applied-Digital-backed power producer.
- That project's target start date (COD) has slipped two years in three consecutive filings.
- Base Electron's receivable doubled in Q3 while it paid only about $9M of $78M billed (derived).
- Short-seller and class-action allegations link Base Electron to B&W's 18.9% holder, B. Riley.
- A 5x ($21.15) needs ~$320-390M of adjusted EBITDA at 10-12x. That is 2.4-2.9x the company's own FY-2027 target and 4.5-5.4x TTM.

---

## 1. Re-verified numbers

| Item | Value | Source / date |
|---|---|---|
| Price | **$4.225** IBKR last at 2026-12-09 20:59:56 UTC; post-close bid/ask 4.25/4.39; volume 7.15M. yfinance close **$4.23** | IBKR conid 374627687; yfinance 1.8 |
| 52-week stats | High $22.02, low $3.07, open 52 weeks ago $5.65; 26-week high $18.07, 13-week high $8.00. Closing high **$21.85 on 2026-05-15**. Price is 19% of the high | IBKR misc_statistics; yfinance |
| Path | **$0.80 (Jun-2025) to $21.85 (May-2026) to $4.23**: a ~27x mania followed by an 81% round-trip | yfinance monthly |
| Volatility | 30-day realised 121.8%; implied 104.1% | IBKR |
| Shares | **145,446,002** basic (2026-11-03). Q3 diluted weighted count 158.7M | 10-Q Q3-26 cover (0001630805-26-000082); 8-K Ex.99.1 |
| Dilutive instruments | Customer warrants for **10.46M shares at $4.11** (Applied Digital / Base Electron; liability $51.8M). About 4.4M award shares were anti-dilutive in 9M. 2018 SARs (targets $22.50/$25.00) | 10-Q Notes 2, 14 |
| Market cap | **$614.5M** basic at $4.225 | computed |
| Cash | Unrestricted **$71.2M**. Restricted $57.7M, mostly LC collateral (Axos facility: $36.9M outstanding, all LCs, fully cash-collateralised) | 10-Q BS; Note 13 |
| Debt (face) | 8.75% senior secured 2nd-lien notes due 6/2030: **$129.5M** face (carrying $146.6M incl. $22.0M TDR premium). Other borrowings $55.9M. Finance leases $27.3M. Surety bonds outstanding $245.2M | 10-Q Note 13, BS |
| Net debt | **$114.2M** ex-leases, $141.5M incl. leases. Discovery said ~$95M; it used the release's $166.4M "secured debt and bonds" figure | computed from face values |
| Senior claims | 7.75% cumulative perpetual preferred: **$191.7M gross** (dividends $14.9M/yr, current). Pension/OPEB liability **$153.0M** | 10-Q MD&A liquidity; BS |
| EV (claims-inclusive) | ~$1,101M. EV/TTM adj. EBITDA 15.3x; EV/FY-26 target midpoint 11.9x; EV/FY-27 target midpoint 8.3x | computed |
| Revenue (TTM to 9/30/26) | **$985.9M** (Q4-25 $161.0M + 9M-26 $824.9M). **+67.5% y/y** vs prior TTM $588.5M (Q4-24 $161.8M + 9M-25 $426.7M). Discovery said +75.2%. Excluding Base Electron ($209.5M in 9M-26) growth is ~+32% | XBRL RevenueFromContract...; FY25 release (8-K 0001104659-26-023138) |
| Base Electron share of revenue | 25% of 9M-26 revenue; 27% of Q3. Every other customer is <10% | 10-Q Note 5 |
| Gross margin | 9M-26 **16.4%** (Q3 15.4%) vs **24.0%** in 9M-25. Compression comes from the cost-plus mega-project mix | release; computed |
| Operating margin | TTM **3.7%** (TTM operating income $36.1M) | XBRL OperatingIncomeLoss |
| Adj. EBITDA | TTM **$71.9M** (Q4-25 $16.4M + 9M-26 $55.5M). Q3 $17.7M | releases |
| FY targets | FY-26 $80-105M (reiterated). This implies **Q4-26 of $24.5-49.5M vs Q3's $17.7M**. FY-27 $125-140M, described as "targets... not intended as guidance" | Ex.99.1 2026-11-09 |
| Cash flow | 9M OCF **-$130.3M**, of which Q3 alone was **-$130.6M** (Q1 +$17.8M, Q2 -$17.4M). Capex $18.6M | XBRL; release CF |
| SBC | $12.9M in 9M-26 (1.6% of revenue; includes SAR mark-to-market) vs $2.2M in 9M-25 | release CF |
| 3-yr share CAGR | **+17.6%/yr** (89,371,408 on 2023-11-03 to 145,446,002 on 2026-11-03) | XBRL dei |
| Equity raised | 9M-26 net $259.6M: May-2026 underwritten offering of 12.4M shares at ~$18.55 gross (B. Riley lead) plus $41.9M ATM. The 2025 ATM ($200M) has ~$137.6M net used, so ~$55-60M of capacity remains (derived). S-3ASR shelf filed 2026-05-21 | 10-Q Note 14; EDGAR |
| Buyback | $42.9M in 9M-26, ~3.9M shares at ~$9.80 in Q3 (incl. 1.3M from own pension trust at $10.14). Now ~58% under water | 10-Q Part II Item 2, Note 20 |
| Backlog | **$2.5B** (Q1 $2.7B, Q2 $2.6B: declining). Recognition: 10% in Q4-26, 28% in 2027, **62% after 2027**. Base Electron remaining is ~$2.19B, so the **core backlog ex-BE is ~$0.31B vs $424M at YE-2025** (derived, approximate) | 10-Q Note 6; FY25 release pro-forma table |

## 2. Filing red flags (10-Q Q3-26, 10-K FY25, Q1/Q2 10-Qs)

1. **Base Electron COD keeps slipping.**
   - The commercial-operation target was "2028" in the 10-K (2026-03-16), "2029" in the Q1 10-Q (2026-05-11) and "2030" in the Q2 and Q3 10-Qs.
   - That is a two-year slip in five months on the contract that is ~88% of backlog.
   - Neither discovery write-up flagged it.
2. **The customer is not paying at the pace it is billed.**
   - Base Electron receivables were $73.9M at 6/30 and **$147.8M at 9/30**, against $209.5M of cumulative revenue.
   - Cumulative cash from Base Electron is about $68M. In Q3 it paid only about $9M of $77.8M recognised (derived: revenue less AR plus advance billings).
   - This drove most of the Q3 operating cash burn of $130.6M.
3. **Counterparty financing is unproven.**
   - Base Electron is a pre-revenue power producer led by Applied Digital's co-founder. A secondary source (runtimewire) reports a confidential IPO filing in Oct-2026. No project financing for the 1.2 GW plant was found.
   - The contract is "up to $2.4B", of which $2.0B is variable (cost plus markup). That protects margin but caps it, and the backlog is cancellable ("contracts in our backlog may be canceled, modified").
4. **Related-party allegations.**
   - Wolfpack's 2026-03-12 short report alleged undisclosed ties between Base Electron and B. Riley (BRC). B. Riley holds **18.9%** (13D/A No. 22, 2026-11-17), has a board-nomination right and pre-emptive rights, and earns 3% fees on B&W's ATM, debt and underwritten deals.
   - A securities class action is pending in N.D. Ohio, case 26-cv-00886, class period 2025-11-05 to 2026-03-11, defendants CEO Young and CFO Frymyer. These details come from secondary sources (law-firm notices).
   - **None of the three 2026 10-Qs discloses it:** each says "no new litigation to disclose". That is a disclosure-quality flag.
5. **Going concern.**
   - There is no current going-concern doubt: the 10-Q says liquidity is "sufficient… for at least the next twelve months".
   - The risk-factor list still cites "conditions that could raise substantial doubt… which has occurred in the past".
   - The 2025 note exchange was accounted for as a troubled debt restructuring "as a going concern entity at the time".
   - Liquidity is thin: $71.2M of unrestricted cash, the ABL is used only for cash-collateralised LCs, and Q3 burned $130.6M.
   - If Base Electron collections stay slow, the ATM/shelf is the obvious funding source.
6. **Near-term target risk.** FY-26 needs a 38-180% sequential jump in Q4 adjusted EBITDA. The 10-Q adds a new risk factor on the skilled-labour shortage (boilermakers) raising costs that "may not" be recoverable.
7. **No second data-center award.**
   - In Aug-2026 B&W reserved 1 GW of Siemens steam turbines "in anticipation of our next data center project" (Q2 release).
   - By 2026-12-09 no second award appears in EDGAR (8-Ks through 2026-11-17) or web search.
   - The 6 GW / >$16B pipeline is by definition uncontracted. It grew from $14B to $16B in one quarter, a company-defined metric.
8. **Insider signal.** Buys are token-sized after the crash:
   - Bryant Riley: 50,000 shares at $4.24, 2026-11-16, in his 401(k).
   - CFO Frymyer: 10,000 at $4.21.
   - Directors Moeller (3,000 at $4.65) and Howe (1,000 at $5.14).
   - Total ~$270K. Meanwhile the company sold 12.4M shares near the top ($18.55, May-2026).

## 3. Catalyst check

| Catalyst | Real? | Dated? |
|---|---|---|
| Q4-26 / FY-26 results vs the $80-105M target | Yes | Not announced. Prior Q4 prints were 2026-03-04 and 2025-03-31, so ~March 2027. Miss risk is high (see §2.6) |
| FY-27 adj. EBITDA $125-140M | A management "target", explicitly not guidance | Delivery through 2027 |
| Base Electron milestones / payment normalisation | Real contract, deteriorating timetable | COD 2030 (was 2028). No payment-normalisation date |
| Second GW-scale DC award | Hoped for; turbines reserved | **Undated**, uncontracted |
| Base Electron IPO / financing | Secondary-source only | Undated |
| Negative: class action, further ATM use, Axos maturity 2028-01-18, 8.75% notes due 2030 | Real | Axos refinancing due in 2027 |

There is no dated, hard catalyst that forces a re-rating. The nearest dated event (Q4 print, ~Mar-2027) is more likely a downside test.

## 4. 5x math (conservative)

- **Target: 5 × $4.23 = $21.15.** This is roughly the May-2026 closing high ($21.85), which was reached with fewer shares and peak AI-power sentiment.
- **Diluted shares:**
  - 145.45M basic, plus warrants at the target price (treasury method ~8.4M), plus ~4-5M awards, gives **~160M** with no further issuance.
  - Using ~180M if issuance continues at ~4%/yr to 2029. The trailing pace was 17.6%/yr.
- **Equity at target:** $3.38B (160M) to $3.81B (180M).
- **Claims ahead of common:** net debt incl. leases $141M, preferred $192M, pension $153M. **EV ≈ $3.87-4.29B.**
- **Required adjusted EBITDA:**

| Multiple | 160M shares | 180M shares |
|---|---|---|
| 10x | **$387M** | **$429M** |
| 12x | $323M | $358M |

  - That is **2.4-3.2x the FY-27 target midpoint ($132.5M)** and **4.5-6.0x TTM ($71.9M)**.
  - Adjusted EBITDA also excludes SBC, pension cost, $11M+ of note interest and $14.9M of preferred dividends.
- **Required revenue:** ~$4.0-5.4B at an 8% adjusted EBITDA margin (9M-26 actual: 6.7%), i.e. **4-5.5x TTM revenue**. That needs roughly 3-4 additional GW-scale projects running at once, plus Base Electron getting funded and paying on time. All of this has to happen in a constrained boilermaker labour market and with B&W's history of fixed-price project losses.
- **Alternative path:** a sentiment re-rating back to the May-2026 mania valuation without the fundamentals. It has happened once, so it is not impossible. But it now has to happen through a related-party cloud, a slipping anchor project and a company that sells equity into strength.

**Plausibility:** each input needs to land near its best case at the same time. Nothing contracted today supports more than ~1-1.5x the current price at conservative multiples (FY-27 target × 9-10x, less senior claims, gives roughly $4.4-5.2 per share on 160M shares).

## 5. P5_touch_skeptic adjustment chain

| Step | Adjustment | P |
|---|---|---|
| Outside-view base rate (US $150M-$5B start, 60 months, survivor-biased upward) | 2.8-7.9%, typical ~6% | 6% |
| State: cap $615M, 122% realised vol, -81% from its 36-month high, price <$5 | The in-sample cell (cap $300M-1B, >80% drawdown, <$5) is 44.9%, but 05_calibration/survivorship_check.json shows a zero-skill null reproduces most of it. The unselected null is ~11-16%; Doob bound 25%. Use **~14%** | 14% |
| Valuation vs requirement | EV/FY-27 target 8.3x is fair, not deep value. 5x needs ~2.4-3.2x the FY-27 target. The market paid ~this cap only at peak mania. **×0.85** | 11.9% |
| Contract and counterparty quality (discovery under-weighted) | ~88% of backlog with one pre-revenue, unfinanced power producer. COD slipped 2028→2029→2030. Base Electron receivables doubled to $147.8M with ~$9M collected in Q3. Related-party allegations, an undisclosed class action, and core backlog ex-BE shrinking. **×0.65** | 7.7% |
| Dilution and governance | B. Riley (18.9%) is paid on every raise. 17.6%/yr share growth. The company sold equity at $18.55 near the top and bought back at ~$9.80. ATM and shelf are live, so supply caps any spike. Q4 target miss risk. **×0.9** | **~7%** |

**P5_touch_skeptic = 0.07** (discovery: 0.08-0.09). P(touch ≥10x) is about 2%.

Cross-check: GBM touch probability with σ≈1.0 and modest drift is ~20%. That is a ceiling for a pure-volatility lottery with no negative information. The filing-level evidence here (counterparty payment slippage, COD slippage, dilution habit) argues for well below that ceiling, not above it.

## 6. Discrepancies vs discovery

- TTM revenue growth is **+67.5%**, not +75.2% (prior TTM is $588.5M using Q4-24 $161.8M from the FY25 release). Ex-Base Electron growth is ~+32%.
- Net debt is **$114M** (face, ex-leases) or **$141M** (incl. finance leases), not ~$95M. Discovery used the release's $166.4M "secured debt and bonds" figure.
- Preferred is **$191.7M gross per the 10-Q**. Discovery derived $191M from the dividend; that is confirmed.
- **Not flagged by discovery:** the Base Electron COD slipped from 2028 (10-K) to 2029 (Q1) to 2030 (Q2/Q3).
- **Not flagged by discovery:** the Base Electron receivable rose $73.9M → $147.8M in Q3, with ~$9M collected against $77.8M billed. This drove Q3 OCF of -$130.6M, concentrated in one quarter.
- **Not flagged by discovery:** the FY-26 target needs Q4 adj. EBITDA of $24.5-49.5M vs Q3 $17.7M.
- **Not flagged by discovery:** core backlog ex-BE is ~$0.31B vs $424M at YE-2025, and total backlog has fallen for two straight quarters ($2.7B → $2.6B → $2.5B).
- The securities class action (N.D. Ohio 26-cv-00886, secondary source) is **not disclosed in any 2026 10-Q**.
- The Axos ABL provides essentially no cash liquidity: its $36.9M outstanding is all cash-collateralised LCs.
- Price: IBKR now shows $4.225 vs discovery's $4.19. Immaterial.

## 7. Sources (fetched 2026-12-09)

- IBKR snapshot conid 374627687 (last, bid/ask, misc_statistics, historical and implied vol), 2026-12-09 20:59:56 UTC.
- yfinance 1.8 daily history BW 2025-06-01 to 2026-12-09.
- SEC EDGAR, CIK 1630805:
  - 10-Q Q3-26 0001630805-26-000082: cover, Notes 2/5/6/13/14/20, MD&A liquidity, Part II.
  - 8-K Ex.99.1 Q3-26 0001630805-26-000080.
  - 10-Q Q2-26 0001630805-26-000068 and 8-K 0001630805-26-000066 (Q2 release, Aug-2026 deck).
  - 10-Q Q1-26 0001630805-26-000030 and 8-K 0001630805-26-000028.
  - 10-K FY25 0001630805-26-000018.
  - FY25 release 8-K 0001104659-26-023138.
  - Preferred dividend 8-Ks 0001104659-26-026371, -071382, -105943, -123442.
  - SC 13D/A No. 22 0001213900-26-121071 (B. Riley 27,446,522 shares, 18.9%).
  - Form 4s 0001213900-26-121073, 0001630805-26-000093, -000091, -000085.
- SEC XBRL companyfacts CIK 1630805: revenue, operating income, OCF, SBC, dei shares.
- 05_calibration/base_rates.json, conditional_rates.json, survivorship_check.json, structural_bounds.json.
- Web (secondary, used only for allegations, litigation and context; not used in the math):
  - newsquawk.com, marketchameleon.com, hudson-labs.com (Wolfpack report, 2026-03-12).
  - barchart.com and finviz.com law-firm notices: Pomerantz, Rosen, Robbins (class action 26-cv-00886, N.D. Ohio).
  - runtimewire.com (Base Electron confidential IPO filing).
  - tickeron.com and koalagains.com (July-2026 decline).
  - bicmagazine.com and power-technology.com (Siemens 1 GW turbine agreement, Aug-2026).
