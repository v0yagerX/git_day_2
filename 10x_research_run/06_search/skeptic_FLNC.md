# Skeptic quick-screen: FLNC (Fluence Energy, Inc.), lens: power_grid_nuclear

Date: 2026-12-09. Role: skeptic. I treated the discovery write-up (06_search/power_grid_nuclear.md, Candidate 1) as too optimistic and re-derived every figure below from primary sources fetched in this session.

**Verdict: REJECT (do not advance to a deep dive). P5_touch_skeptic = 0.09.**

FLNC is a real, US-domiciled, revenue-generating operator, so no hard exclusion applies and there is no single fatal flaw. It fails on probability. The record backlog is real, but its margin quality is impaired. The balance sheet has a dated refinancing and covenant wall in 2027, and management is interim with an SEC formal investigation open. A 5x needs both a full operational recovery and a re-rating back toward the Feb-2026 mania multiple, and probably before any dilutive rescue. My estimate is about 1.5x the generic base rate and below the ~20% martingale (Doob) bound. It is far from 50%.

---

## 1. Re-verified numbers

| Item | Value | Source / date |
|---|---|---|
| Price | **$5.47** regular-session close 2026-12-09 (yfinance daily history). IBKR last $5.62 at 2026-12-09 23:00:30 UTC (post-close; +9.34% vs prior close $5.14); bid/ask 5.62/5.64 | yfinance 1.8; IBKR snapshot conid 523222620 |
| 52-week stats | High $33.51 (intraday), low $3.41, open 52 weeks ago $22.61; 26-week high $26.80. Closing high $32.23 on 2026-02-03, closing low $3.46 on 2026-11-20. Price/52w high = 0.16-0.17 | IBKR misc_statistics; yfinance |
| Volatility | 30-day realised 134.5%; implied (underlying) 101.8% | IBKR |
| Shares | 143,295,698 Class A + 41,432,781 Class B-1 = **184.73M** as of 2026-11-20 | 10-K FY26 cover (0001868941-26-000057) |
| Other dilutive | RSUs 1.49M, PSUs 0.87M, NQSOs 0.58M (strike $17.94) at 9/30/26, plus Dec-2026 grants (Form 4s 2026-12-03). Fully diluted ex-converts is about 188-189M | 10-K Note (equity comp); Form 4s |
| Converts | $400M 2.25% notes due 2030, conversion $21.35 (~18.7M shares), capped call to $28.74 | 10-K Note 13 |
| Market cap | **$1,010M** at $5.47 ($1,038M at IBKR $5.62) | computed |
| Cash | $352.8M cash + $25.7M restricted = $378.5M (vs $714.6M a year earlier) | Q4 release BS; XBRL CashAndCashEquivalents |
| Debt-like | Converts $400M face. **Supply-chain financing $112.6M** net drawn in FY26 ($198.1M purchases less $85.5M repaid), which discovery omitted. Revolver $500M: no cash draw, $188.2M LCs, $311.8M available. Surety bonds $710M | Q4 release cash-flow statement; 10-K Notes 12 and 19, commitments |
| Net cash | Discovery: -$21.5M. **Adjusted: about -$134M** (cash + restricted - converts - SCF) | computed |
| EV | ~$1.14B. EV/FY26 revenue 0.49x; EV/backlog 0.13x | computed |
| Revenue (TTM = FY26, Sep) | **$2,334.1M, +3.1%** (FY25 $2,262.8M; FY24 $2,698.6M). Q4 $744.1M, **-28.6% y/y** | Q4 release, 8-K 0001868941-26-000056 |
| Related-party revenue | $435.1M (AES ~19% of revenue); top-3 customers = 44% | 10-K Item 1 and risk factors |
| Gross margin | **2.8%** FY26; **-5.0%** Q4 (FY25 13.1%, FY24 12.6%) | Q4 release |
| Operating margin | -12.5% (GP $65.5M less R&D/S&M/G&A/D&A $358.4M = -$292.9M) | computed from release |
| Adj. EBITDA / net loss | -$202.8M / -$273.9M | release |
| OCF / FCF | OCF **-$370.8M**; company-defined FCF -$278.4M | release; XBRL |
| SBC | $15.4M (0.7% of revenue), falling from $44.1M in FY22 | XBRL ShareBasedCompensation |
| 3-yr share CAGR | **+1.26%/yr** (177.89M on 2023-11-20, i.e. 119.31M A + 58.59M B-1, to 184.73M) | 10-K FY23 cover (0001868941-23-000085), 10-K FY26 cover |
| Backlog (RPO) | **$8.9B** (XBRL RevenueRemainingPerformanceObligation; $5.3B a year ago). **37% expected within 12 months (~$3.3B)**. 4% is with AES | 10-K revenue note |
| Orders | FY26 $6.2B, Q4 $3.5B | release |
| Inventory | $968.6M (vs $455.0M) | release BS |
| Provisions for expected project losses | **$57.6M (vs $15.7M)** | 10-K Note 11 |
| Purchase commitments | FY27 $888.4M (LDs if missed $79.8M); total $2.70B (LDs $364.1M) | 10-K commitments note |

## 2. Filing red flags (10-K FY26, filed 2026-11-23, and 2026 8-Ks)

- **Going concern:** none. The 10-K says cash, operating cash flow, SCF and the revolver are "sufficient to meet our expense and capital requirements for at least the next 12 months". Discovery did not mention this; it supports survival over the next year.
- **Covenants and refinancing wall (missed by discovery):**
  - Minimum liquidity is $150M through 2026-12-31.
  - **From 2027-01-01 the consolidated leverage ratio must be ≤3.50x, tested quarterly.** Trailing adj. EBITDA is -$203M.
  - The test date was already pushed out once (Amendment No. 4, 2026-03-31).
  - **The revolver, which carries the LCs the business depends on, matures 2027-11-22** (10-K Note 12).
  - Expect another amendment or refinancing in FY27, likely on worse terms, and sponsor support may be needed.
- **SEC formal investigation (missed by discovery):** the SEC is reviewing revenue recognition, a previously disclosed material weakness, capitalised software and related-party service contracts. These were the subject of an earlier short-seller report.
- **Backlog margin quality:** the 10-K admits that in FY26 "our forward-cost models did not fully capture volatile pricing curves for battery-grade active materials" on legacy fixed-price contracts, eroding project margins. Loss provisions quadrupled. Part of the $8.9B is low or negative margin.
- **Execution:** the Houston contract-manufacturer ramp missed planned volumes and caused liquidated damages and cost overruns. A secondary source (web search summary of the Q4 call) cites ~$90M penalties and ~$85M overruns; that is UNVERIFIED and excluded from the math.
- **Management:**
  - CEO Nebreda and CFO Pasha left on 2026-10-30 (8-K 2026-11-02).
  - Interim CEO Axel Meier is ex-Siemens Smart Infrastructure CFO.
  - Interim CFO Ricardo Roizen is seconded from AES Andes for up to 90 days.
  - COO Da Santos is ex-AES, appointed 2026-09-15.
  - The sponsors are effectively running the company.
- **Guidance credibility:**
  - FY26 guidance was cut on 2026-09-16 from ~$3.0B revenue / ~-$10M adj. EBITDA to ~$2.4B / ~-$200M (8-K ex. 99.1).
  - Actual came in at $2.33B / -$202.8M.
  - FY27 guidance is withheld until the Q1 FY27 call (February 2027, per secondary sources).
- **Dilution and shelf:**
  - An S-3ASR was filed on 2026-05-12, effective to 2029-05-12. It was used for a $21.00/share secondary of 23M shares sold by AES, Siemens pension (SPT Holding) and Qatar Holding. The insiders sold near the highs.
  - No ATM program was found.
  - Management says it needs no external capital in FY27 (secondary source, not in filings).
  - A raise at about $5 would be heavily dilutive: $300M = ~55M shares, +30%.
- **Strategic transactions:** $4.5M FY26 fees for "evaluation of potential strategic transactions" (release footnote). Siemens and AES control ~45% between them. A sponsor take-under at a modest premium would *end* the 5-year option rather than create a 5x.
- **Insider signal:** Chairman Herman Bulls bought 25,000 shares at $5.27 on 2026-11-30 (Form 4, ~$132K). Positive but small.
- **Policy and competition:** FEOC/OBBBA cell-sourcing rules, tariffs (87 mentions in the 10-K), Tesla and Chinese integrators. AES exclusivity runs only to 2028-10-27, or ends earlier if AES's voting power falls below 10%.

## 3. Catalyst check

| Catalyst | Real? | Dated? |
|---|---|---|
| FY27 guidance / business plan | Yes, promised since the 2026-09-16 8-K | Q1 FY27 call, ~Feb 2027 (date not yet announced) |
| Permanent CEO/CFO | Yes, interim letters signed | Not dated. CFO secondment is "up to 90 days" from 2026-10-30, so ~late Jan 2027 |
| Houston normalisation | Claimed | No hard date. Q1 FY27 full-output target is a secondary source |
| Backlog conversion | Real ($8.9B RPO, 37% in 12 months) | FY27-FY29 |
| **Negative catalysts** | Leverage covenant from 2027-01-01 (first quarterly test ~2027-03-31); revolver maturity **2027-11-22**; FY27 minimum purchase commitments $888M | Dated |

The catalysts are real, but the dated ones over the next 12 months are mostly *risk* events. Guidance in February may be a positive or a negative surprise.

## 4. Conservative 5x math

- Target: 5 x $5.47 = **$27.35**. At ~189M fully diluted shares that is **~$5.17B equity**. The converts are offset by the capped call up to $28.74. Any equity raise first raises the bar.
- The market already paid this level: at the 2026-02-03 close of $32.23 the cap was ~$5.9B, ~2.6x FY25 sales, back when GM was 13% and positive EBITDA was guided.

| FY29 scenario | Revenue | GM | Opex+D&A | EBIT | ~EBITDA | Value at 15x EBITDA | Per share | Multiple |
|---|---|---|---|---|---|---|---|---|
| Conservative | $4.0B | 11% | $400M | $40M | ~$90M | ~$1.35B EV | ~$6 | ~1.1x |
| Base | $4.5B | 12.5% | $390M | $172M | ~$220M | ~$3.3B EV | ~$17 | ~3x |
| Bull | $5.5B | 14% | $400M | $370M | ~$420M | ~$6.3B EV | ~$32 | ~5.9x |

- **Scale check:** FY24 had 12.6% GM on $2.7B and operating income of only ~$27M (GP $341.1M less opex $314.5M). Opex was $358M in FY26.
- **Sales-multiple route:** a 5x needs ~1.2-1.5x sales on FY28-29 revenue of $3.5-4.5B. That is a renewed storage or AI-power mania, which this stock has shown it can produce: $4.09 at end-Apr 2025 to $30.77 at end-Jan 2026, ~7.5x in 9 months. But that run started from a working P&L. The current one starts from negative GM and interim management.
- **Conclusion:** a 5x needs the bull case or a mania multiple, and it must arrive before any dilutive recapitalisation. The conservative case is roughly flat.

## 5. P5_touch adjustment chain (skeptic)

| Step | Factor | Running |
|---|---|---|
| Generic base (05_calibration, $150M-$5B, survivors) | | ~6% |
| Conditional anchor: crashed names (price ≤20% of 12-month high) at ~$0.5-2B with ~100% vol. In-sample survivor-only P5 is 27.6% (dd<0.2, n=76), 18.6% (dd<0.3 and $0.5-2B, n=86) and 14.1% (dd<0.3 and ≥$0.5B, n=128). Crashed cohorts carry heavy survivorship bias, so I haircut ~45-55%. Cross-check: driftless GBM at 80-100% vol gives 13.6-16.4%, and the Doob martingale bound is 20% | | **12%** |
| Real $8.9B RPO (8.8x market cap), $6.2B FY26 orders, ~$3.3B of revenue visible in 12 months | x1.15 | 13.8% |
| Proven reflexivity: 7.5x in 2025-26, and the 5x target sits below the Feb-2026 high (partly already in the crashed anchor) | x1.05 | 14.5% |
| Backlog margin impaired: loss provisions 3.7x, admitted forward-cost model failure on fixed-price contracts, FY24-level GM barely broke even | x0.85 | 12.3% |
| Liquidity and refinancing: cash $378M vs $513M converts+SCF, OCF -$371M, leverage covenant from Jan-2027 with negative EBITDA, revolver/LC maturity Nov-2027, $888M FY27 purchase commitments. High odds of a dilutive raise or sponsor-terms rescue | x0.80 | 9.9% |
| Governance: interim CEO/CFO, SEC formal investigation (revenue recognition, related-party contracts), guidance cut by 20% in Sept | x0.90 | 8.9% |
| Controlled company evaluating strategic transactions: a take-under would truncate the option | x0.95 | 8.4% |
| Chairman open-market buy (small) and no going-concern language | x1.05 | **~8.9%** |

**P5_touch_skeptic = 0.09.** That is about 1.5x the generic base rate and slightly below discovery's 0.10. It is well under the 0.15 advance threshold and nowhere near the CIO's >50% bar. Nothing here is contracted value that alone supports a 5x: the backlog is revenue, not margin. There is no price far below conservatively valued net assets (book equity is $296M against a $1.0B cap), and no approved ramp that implies a 5x at conservative multiples.

## 6. Discrepancies vs discovery

1. **Price:** discovery used $5.33 (IBKR 18:32 UTC). The regular close was $5.47 and the IBKR post-close last was $5.62. The 5x target moves to $27.35-28.10 and the cap to $1.01-1.04B.
2. **Net cash:** discovery's -$21.5M omits **$112.6M of supply-chain-financing debt**. Adjusted net debt is about $134M.
3. **Omitted from discovery:**
   - SEC formal investigation.
   - Revolver maturity 2027-11-22 and the leverage covenant starting 2027-01-01 (discovery noted the covenant but not the timing risk against negative EBITDA).
   - Expected-loss provisions of $57.6M and the admitted mispricing of fixed-price contracts.
   - $888M FY27 / $2.7B total minimum purchase commitments with $364M of LDs.
   - The May-2026 insider secondary at $21 (AES, Siemens pension, Qatar).
   - $4.5M strategic-transaction fees, which raise take-under risk.
   - Interim CFO and COO both from AES; interim CEO from Siemens.
   - Chairman's $5.27 buy.
4. **Backlog timing:** RPO conversion is 37% in 12 months. A secondary source says the share due within a year was ~50% three months earlier, which means the conversion schedule is lengthening.
5. **Confirmed as stated:** revenue, GM, adj. EBITDA, backlog, orders, shares, 3-year share CAGR (1.26% vs 1.3%), convert terms and FY24 operating income (~$27M).

## Sources

- **SEC EDGAR, fetched 2026-12-09:**
  - 10-K FY26 0001868941-26-000057: cover, liquidity, Notes 11-13, commitments, RPO, risk factors, equity comp.
  - 8-K 0001868941-26-000056: Q4 release with income statement, balance sheet, cash flow, non-GAAP.
  - 8-K 2026-09-16 0001104659-26-108270: guidance cut and COO appointment.
  - 8-K 2026-11-02 0001104659-26-120941: CEO/CFO departures and interim offer letter.
  - 8-K 2026-05-15 0001104659-26-062654: AES redemption and $21 secondary.
  - 8-K 2026-09-01 0001868941-26-000037 and 8-K 2026-10-09 0001104659-26-115056.
  - 10-K FY23 0001868941-23-000085: cover share counts.
  - Form 4s of 2026-12-01 and 2026-12-03: Bulls purchase and officer grants.
  - XBRL companyfacts CIK0001868941.
- **IBKR** snapshot, conid 523222620, 2026-12-09 23:00:30 UTC (last, bid/ask, 52-week stats, historical and implied vol).
- **yfinance 1.8** daily history to 2026-12-09.
- **Calibration:** 05_calibration/px_monthly.pkl via conditional drawdown script (scratch); GBM touch computed in-session.
- **Web (secondary, used only for call commentary marked as such):** https://finsee.ai/earnings/flnc/2026/q4/en/ ; https://247wallst.com/cards/fluence-energy-q4-2026-earnings-flnc-01m85490ybtnnvh5crd5h1fg32 ; https://www.trefis.com/data/companies/FLNC ; web-search summaries of the Q4 FY26 call (nasdaq.com transcript returned 503).
