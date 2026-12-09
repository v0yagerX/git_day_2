# Discovery lens: Special situations (spin-offs, post-reorg equities, tenders/recaps, activism, strategic reviews)

Run date: 2026-12-09. Analyst lens: special situations. Universe: US-listed, $100M-$5B.
Every figure below comes from a tool call made in this run: SEC EDGAR (full-text search, submissions, XBRL companyfacts, filing documents), yfinance 1.8, IBKR snapshot, or web search. The source is given next to each figure. Anything not verified is marked UNVERIFIED and left out of the math.

## Bottom line

**No name in this lens comes anywhere near P5_touch > 50%.** The best setup found is **QVC Group (QVCG)**: a post-Chapter 11 orphan equity trading at about 1.9x EV / TTM Adjusted OIBDA and at 32% of the plan's own equity value. I put its honest P5_touch at **about 10%**, which is roughly 1.7x the ~6% base rate. Its revenue and OIBDA are still falling 20-26% YoY. Every other name checked comes out at or below the base rate.

A structural note on why >50% is almost unreachable in this lens. If a stock is priced as a martingale (fair expected return), the probability it ever touches 5x is at most 1/5 = 20%. For a submartingale, Doob's maximal inequality bounds it by E[S_T]/(5*S_0). To get P5 > 50%, the market would have to be mispricing the stock so badly that its expected 5-year multiple is above 2.5x, and that is only the bound. Realised touch probabilities run far below it. Special situations (spin-offs, tenders, activism, strategic reviews) usually close discounts of 20-100%, not 400%. The only sub-type that can plausibly produce 5x is a heavily levered or orphaned post-reorg equity whose underlying business stabilises. That is why QVCG is the one name returned.

## Search funnel (what was actually scanned)

| Source | Query | Result |
|---|---|---|
| EDGAR FTS, forms=10-12B, 2024-01-01..2026-12-09 | all filings | 52 unique registrants since Dec-2024 plus 17 earlier. Kept US-listed operating spin-cos that are trading: RHLD, TWNP (delisted), ANGI*, STRZ*, GLIBA*, RAL, SOLS, Q, AMRZ, SNDK, VSNT, OCTV, MFP, MBGL, ADIG, MSGR, VYLR, HONA, FDXF, SUNB, NVRI (Enviri II), TRAX, RNA; TZIC/AXM pending (no quote) |
| EDGAR FTS, forms=10-12G since Dec-2024 | all | 165 registrants, almost all private funds or shells. Spin-cos found: Augusta (BD/Waters RMT), Platinum SpinCo (Modine to Gentherm RMT) |
| stockspinoffs.com completed list | Dec-2024..Dec-2026 | added AIOK, RUBI, MRP (REIT), MAGN (Nov-2024, outside window), SEG (Jul-2024, outside window) |
| EDGAR FTS 10-K/10-Q "fresh start accounting" + "emerged"/"successor", 8-K "emerged from chapter 11", "emergence from chapter 11", "new common stock"+"plan of reorganization"; 8-A12B "plan of reorganization" | 2024-2026 | post-reorg listed equities: QVCG, WOLF, WW, VRM, XBP, NINE, CEPL, OPI (REIT); deregistered or OTC: CMLS, ZYXI, GOCO, NOTV, MODV, TSEOQ, FLYYQ, Keenova (no ticker) |
| EDGAR FTS SC TO-I since Sep-2025, and "modified Dutch auction" since Dec-2025 | issuer tenders | SCHL, EXFY, YEXT, HCKT, ABUS, SEER, MYPS, INVE, BTCS, UTMD, GDEV, Getty (in Ch.11) |
| Web search | activism 2026 settlements; strategic reviews / SOTP | H1-2026 activism produced about 50 board seats, mostly by settlement (Skadden). Typical targeted upside is about 30% (e.g., Ancora on Ashland). Two-thirds of public strategic reviews draw no viable bid within a year (A&M). None of these produces 5x setups |

Names quantitatively checked (price, cap, fundamentals): 45+. Deep-dived: QVCG, WOLF, ANGI, ADIG, NVRI, ABUS.
(*ANGI, STRZ and GLIBA were separated in 2025 by other mechanisms; listed per stockspinoffs.com.)

---

## Candidate 1: QVC Group, Inc. (NASDAQ: QVCG), post-Chapter 11 orphan equity

**Situation.** Filed a prepackaged Chapter 11 on 2026-04-16. The plan was confirmed 2026-07-20 and became effective 2026-08-06 (8-K 0001254699-26-000028; 10-Q 0001254699-26-000034). Old equity was cancelled. Noteholders and RCF lenders received 100% of the new equity, $1.325B of takeback debt and distributable cash. The stock listed on Nasdaq at about $20 (IBKR 52-week high $20.00, open_52w $20.00) and has since fallen to $8.47. There is no analyst sponsorship, creditor-holders are selling, and new-equity index inclusion has not happened yet.

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | $8.47 last (bid 8.48 / ask 8.57), REALTIME | IBKR snapshot conid 908516508, ts 2026-12-09 17:46:59 UTC; yfinance close 8.525 (2026-12-09) |
| 52w range / realised vol | $6.80 to $20.00; 30-day historical vol 101.5% annualised | IBKR misc_statistics / historical_vol, 2026-12-09 |
| Shares outstanding | 49,999,897 successor shares at 2026-09-30. Management incentive plan not yet adopted (10-Q risk factor), so expect future dilution (assumed 7.5%, UNVERIFIED size) | 10-Q filed 2026-11-16 |
| Market cap | $423.5M (49.999897M x $8.47) | computed |
| Plan valuation | Plan EV $2,040M; implied successor equity (net of NCI) $1,334M, or **$26.68/share** | 10-Q fresh-start note |
| Debt | Takeback Notes due 2032 $1,240M + Takeback Loans $59M (fair value at emergence; about $1.325B face, ~10% coupon per Bloomberg Gov). New $600M ABL (SVP/Oaktree) | 10-Q; news.bgov.com |
| Cash | $718M unrestricted at 2026-09-30, plus $401M restricted (includes distributable cash owed to lenders and the professional-fee escrow) | 10-Q balance sheet |
| Net cash | about -$581M (718 - 1,299) | computed |
| NCI | $258M book (QVC-Japan is 40% Mitsui). Japan paid $44M of dividends to Mitsui in FY2025 | 10-Q; FY2025 10-K |
| EV | about $1.26B (cap 423 + debt 1,299 - cash 718 + NCI 258) | computed |
| TTM revenue | about $7.63B: Q4-25 $1,740M (QVC Inc. FY25 $8,293M - 9M25 $6,553M) + 9M-26 $5,894M (incl. CBI). Excludes CBI Q4-25, which is not disclosed in these filings | FY25 10-K; Q3-26 10-Q |
| Revenue growth | Q3-26 vs Q3-25: **-21.9% like-for-like ex-CBI** ($1,728M vs $2,213M); -12.4% reported incl. CBI. 9M ex-CBI -19.7% | 10-Q segment tables |
| Gross margin | 34.5% (9M-26 predecessor); 37.6% (successor 8/7-9/30) | 10-Q |
| Adj. OIBDA | FY23 $1,071M, FY24 $1,098M, FY25 $810M (QxH + Intl). 9M-26 QxH $302M vs $407M (-26%); Intl $143M vs $196M (-27%); CBI $22M. TTM about **$672M** (ex CBI Q4-25) | FY25 10-K; Q3-26 10-Q |
| Operating margin | successor-period adj. OIBDA margin 10.8%; GAAP operating margin about 7% (1310-817-102-256-44)/1310 | 10-Q |
| EV / TTM adj. OIBDA | **about 1.9x** | computed |
| 3-yr share CAGR | N/A. New equity was issued at emergence; the predecessor had 1 share (wholly-owned sub) | 10-Q note 5 |
| Ownership signal | GoldenTree 13D/A: 12,679,754 sh (25.4%). Form 4 open-market buys: 1,352,000 sh @ $12.35 (2026-10-09) and 250,000 @ $13.85 (2026-10-02), up from about 8.67M sh in late Aug. Oaktree sold 5,224 @ $15.50 (2026-08-20) | EDGAR 13D/A 0001493152-26-047052; Form 4s 0001493152-26-047051, -045954, -040835; 0001193125-26-423121 |

**Catalysts and dates.** Emergence 2026-08-06 (done). Creditor distribution and selling overhang now (ongoing). Q4-26 results, the first full holiday quarter post-reorg (about Feb/Mar 2027). Permanent CEO appointment (interim CEO/Chair Mike George per the 2026-11-09 8-K Ex-99.1). Russell reconstitution in June 2027 is a likely inclusion candidate (UNVERIFIED, my inference). Possible monetisation of the 60% QVC-Japan stake or of CBI (speculative). Possible GoldenTree control or take-private. A take-private would more likely cap the upside than deliver 5x.

**5-year 5x math** (target $42.35; about 53.75M diluted shares if MIP is 7.5%, so required equity is about $2.28B)
- **Path A (bull, stabilisation):** adj. OIBDA stops falling at about $550M by 2029 (vs about $672M TTM). Cumulative FCF of about $450M cuts net debt to about $130M; NCI about $300M. Required EV = $2.71B = **4.9x OIBDA**. The multiple is plausible for a stable cash generator (QVC traded around 5-7x historically, UNVERIFIED). The stabilisation input is the weak link: the business is currently shrinking more than 20% a year at both revenue and OIBDA.
- **Path B (base, continued -12%/yr erosion):** OIBDA about $420M in 2029. Required EV of about $2.8B is **6.7x**, implausible for a shrinking linear-TV retailer. This path likely ends around 1.5-3x (reverting toward plan value $26.68 = 3.15x).
- **Path C (sum of parts):** 60% of QVC-Japan (implied from Mitsui's $44M dividend share, so total Japan payout of about $110M/yr) may by itself be worth roughly the current market cap, but this is UNVERIFIED and does not reach 5x alone.
- My FCF estimate (adj. OIBDA ~$520-550M in 2027, less capex + TV rights ~$150M, ~10% coupon on ~$1.3B ≈ $130M, taxes ~$50M, Mitsui dividends ~$40M) is about $100-180M/yr. These are my assumptions, not company guidance. That is a 25-40% FCF yield on the current cap, which is why the setup is worth flagging.

**P5_touch_quick adjustment chain**
1. Base rate (US $150M-$5B, touch 5x in 60m): about 6% (range 2.8-7.9%).
2. Post-reorg orphan equity at 1.9x EV/OIBDA, 32% of plan equity value, 101% realised vol: x2.5, giving about 15%.
3. Secular decline (ex-CBI revenue -22%, OIBDA -26% YoY); 5x needs both stabilisation and a rerating: x0.65, giving about 10%.
4. ~10% takeback coupon, Mitsui leakage, pending MIP dilution: x0.9, giving about 9%.
5. GoldenTree (25.4%) buying in the open market at $12-16: x1.15, giving about 10-11%.
6. Doob sanity check: my expected 5-year multiple is about 1.8-2.2x, so the upper bound is about 36-44%. 10% sits comfortably inside it.
**P5_touch_quick = 0.10.** That is about 1.7x base rate and **far below the CIO's 50% bar.**

**Red flags.** Linear-TV shopping is in structural decline, and the 2026 YoY decline accelerated (bankruptcy disruption is part of the cause). There is a 10% cost of debt. The CEO departed, and the interim CEO is also Chair. The management incentive plan is still to be set. Creditor-owners are selling. A GoldenTree take-private could cap the upside. Restricted cash is partly owed to lenders. TTM revenue excludes CBI Q4-25, so the figure is approximate.

---

## Rejected or not returned (one line each)

| Ticker | Situation | Reason |
|---|---|---|
| WOLF | Post-reorg (emerged Sep-2025); cap about $1.01B (53.58M sh x $18.93) | Gross profit negative every quarter (-$34M on $155M revenue in Q1 FY27); revenue -21% YoY; op cash flow -$84M per quarter; cash $411M vs LTD $1.68B (XBRL). 5x needs about $5B. P5 is about base rate (~6%) despite the 52-week high of $80.82 |
| ANGI | IAC spin (Mar-2025); cap $199M | Revenue -8.9%; Q2-26 operating loss -$234M (impairment); cash down from $416M (12/24) to $203M (9/26); lead-gen exposed to AI search. P5 ≤ base |
| ADIG | Resideo spin (Aug-2026); cap $701M (76.0M sh x $9.22) | Q3-26 operating loss -$634M (impairment); thin margin (pre-impairment op margin about 2-3%); debt $1.245B. 5x requires about 16x EBITDA |
| NVRI | New Enviri after the Clean Earth sale (2026); cap $693M | 2026 guidance: Harsco Environmental adj. EBITDA $180-184M, Rail -$7 to -10M; EV about 6x; capital intensive. 2-3x at best |
| STRZ | Lionsgate separation (May-2025); cap $430M | Debt $808M, flat revenue, operating margin -9%. Premium cable in decline |
| ABUS | Dutch tender 2026 after the Moderna settlement; cap $650M, cash $337M | Arbutus's share of the $950M upfront was about $178M. Residual is a Pfizer/BioNTech litigation binary plus a share of the $1.3B contingent payment. 5x needs Arbutus to net more than $2.5B. Litigation binary |
| RHLD | CompoSecure spin (Feb-2025); cap $1.31B | Value is a management-fee/control platform over CMPO+Husky; already richly valued; EV $6.5B consolidated |
| MFP | Middleby spin (Jul-2026); cap $2.06B | Revenue +13%, op margin 12%, fair multiple; 5x means a $10B cap |
| VSNT | Comcast spin (Jan-2026); cap $4.84B | Declining cable networks (rev -4%); at the size ceiling |
| GLIBA | GCI Liberty spin (Jul-2025); cap $1.06B | Telecom holdco; discount-closing upside only |
| THRM | Modine PT RMT (Oct-2026); cap $1.43B | Auto supplier, op margin 7% |
| SCHL / YEXT / HCKT / EXFY / UTMD | Dutch tenders 2025-26 | Low- or no-growth (SCHL rev -3.9%, YEXT -0.2%, HCKT -4.5%, EXFY -5.8%, UTMD -12%); tenders return capital and do not create 5x |
| SEER | Dutch tender Nov-2026; activist (Radoff-JEC) lost proxy fight Jul-2026 | Cap $112M < cash $156M, but revenue only $14M with op margin -470%; cash-shell-like |
| GDEV | Tender 2026 | Cyprus-domiciled; revenue -22% |
| MAGN | Berry/Glatfelter RMT spin (Nov-2024) | Outside 24-month window; EV $2.08B vs cap $466M, gross margin 12% |
| SEG | Howard Hughes spin (Jul-2024) | Outside window; op margin -70% |
| OCTV / MBGL / VYLR / CON / LION | 2025-26 spins | Cap above $5B (OCTV $5.86B, MBGL $7.28B, VYLR $46.7B, CON $5.56B) or studio with no 5x path (LION $4.1B) |
| TRAX / RNA | 2026 biotech spins | Pre-revenue or binary biotech (hard exclusion) |
| WW / VRM / XBP / NINE / CEPL | Post-reorg equities | Below the $100M floor (WW $78M, VRM $26M, XBP $35M, NINE $87M, CEPL $85M) |
| TZIC / AXM / Motion | Pending 2026 spins | Not yet trading (no quote) |
| GETY / KPTI / MERC | In or entering restructuring | Equity likely impaired (GETY $0.002, KPTI $0.013, MERC $0.19) |
| CMLS, ZYXI, GOCO, NOTV, MODV, TSEOQ, FLYYQ, TWNP, Keenova | Reorg / spin | Deregistered, OTC, or no listed ticker |

## Sources
- SEC EDGAR full-text search (efts.sec.gov), queried 2026-12-09: forms 10-12B, 10-12G, SC TO-I, 8-K, 10-K, 10-Q, 8-A12B.
- QVC Group 10-Q Q3-2026 (0001254699-26-000034), FY2025 10-K (0001254699-26-000004), 8-Ks 0001254699-26-000028 / -000030, 13D/A 0001493152-26-047052, Form 4s as listed.
- XBRL companyfacts (data.sec.gov) for WOLF (CIK 895419), ANGI (1705110), ADIG (2105139).
- Enviri Q3-2026 earnings release (8-K 0002104052-26-000141, Ex-99.1).
- yfinance 1.8 Ticker.info/history, 2026-12-09 (prices, caps, TTM fields for screened names).
- IBKR get_price_snapshot, QVCG conid 908516508, 2026-12-09 17:46:59 UTC.
- Web: Davis Polk "QVC emerges from chapter 11" (davispolk.com/experience/qvc-emerges-chapter-11); Bloomberg Gov "QVC Issues $1.2 Billion of 10% Yield Debt as It Exits Bankruptcy"; stockspinoffs.com completed spinoffs list; Nasdaq/Barchart Arbutus-Moderna settlement releases; Skadden activism update (Sep-2026); Harvard CorpGov 2025 activism retrospective.
- Base rates: /home/user/git_day_2/10x_research_run/05_calibration/base_rates.json.
