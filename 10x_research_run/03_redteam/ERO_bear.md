# ERO (Ero Copper Corp.): Stage-3 Short-Seller Red-Team

**Role:** independent red-team. The only mandate is to break the bull thesis. Every bull number that matters was re-pulled from primary sources: SEC 6-K/40-F/AIF/13G, IBKR and yfinance. Where a figure could not be verified it is marked UNVERIFIED and left out of the math.
**Date:** 2026-12-09. **Bull dossier audited:** `02_dossiers/ERO_bull.md` (P0 $21.99; base Y5 1.74x; P5_touch 0.04).
**Research limit:** the shared web-search budget for this run was exhausted before my first query. Event status (Tucumã restart) therefore rests on SEC EDGAR. The latest Ero 6-K is dated 2026-12-01, and no restart or plan-approval 6-K had been filed as of 2026-12-09 (EDGAR submissions JSON, fetched 2026-12-09).

## 0. Reference price and scale

| Item | Value | Source / timestamp |
|---|---|---|
| **P0** | **$21.66** | IBKR `get_price_snapshot`, conid 491932200 (SMART), status REALTIME, last-trade ts 1796845277 = **2026-12-09 19:41:17 UTC**. Bid/ask 21.64/21.69, prior close 22.14. (The bull's $21.99 at 18:13 UTC is 1.5% stale.) |
| 5x / 10x P0 | **$108.30 / $216.60** | derived |
| 52-week range; open 52 weeks ago | $20.35-$40.79; $23.82 | IBKR misc_statistics, 2026-12-09 |
| Volatility | 30-day historical 76.2%, underlying IV 65.1%. Jan-19-2029 calls: 22.5C IV 62% (bid/ask 7.40/8.50), 30C 65% (4.80/8.00), 40C 60% (1.50/6.50), 50C 66% (2.20/5.00). Long-dated markets are very wide. | IBKR snapshots, 2026-12-09 |
| Realized vol, ERO.TO | 53% since 2017 listing; 55% last 3y; 65% last 1y | yfinance daily, computed 2026-12-09 |
| Best 5-year forward max multiple in ERO's history | **~6.1x**, from the Oct-2017 listing low (C$4.75) to May-2021, starting near the copper cycle low. Around the copper all-time high (Aug-Sep 2026; COMEX daily high $6.80 on 2026-09-09) the stock peaked at $40.79 (IBKR 52-week high; yfinance max close $40.40 on 2026-08-25). That is only **1.88x today's P0**. | yfinance ERO.TO / ERO / HG=F, fetched 2026-12-09 |
| Basic shares | 104,419,206 (as of 2026-11-02) | Q3-26 MD&A "Outstanding Share Data", 6-K acc. 0001628280-26-068971 |
| FD shares (TSM at $21.66) | **105.81M**: options 1,117,212 at US$16.31 WAEP (net 0.276M) + PSU 0.863M + RSU 0.253M | Q3-26 FS note 13 |
| Market cap (FD) / EV | **$2,292M / $2,672M**. EV = FD cap + debt $467.5M + leases $20.7M - cash $114.1M + NCI $6.4M. EV/TTM adj. EBITDA **4.07x** | Q3-26 balance sheet, 2026-09-30 |

**Bull numbers I re-verified and confirm:**
- TTM revenue **$1,215.7M**. FY25 $785.8M (40-F XBRL) - 9M-25 $465.7M + 9M-26 $895.5M (Q3-26 FS).
- TTM adjusted EBITDA **$656.6M** = Q4-25 $186.7M (Q4-25 PR, acc. 0001628280-26-015324) + 9M-26 $469.8M (Q3-26 PR).
- Debt $467.5M carrying: $400M 6.50% notes due 2030-02-15; RCF $50M drawn of $200M, matures Dec-2028. Net debt $353.5M.
- Tucumã share of 9M-26 operating income: $162.7M of $345.3M = **47.1%**.
- Royal Gold stream deferred revenue $95.3M, with 67,749 oz delivered.
- Furnas PEA: $1.28B initial capex; NPV8 $2.0B at $4.60 Cu / $3,300 Au (Q3-26 MD&A).

**Bull figures I correct:**
- P0 is $21.66, not $21.99.
- "TC/RC rose from $0.19 to $0.32/lb." Q2-26 was depressed by a one-off Caraíba credit (-$5.2M, -$0.12/lb), and Q3-26 at $0.32 compares with $0.28 in Q3-25 (MD&A C1 reconciliation). This is not a trend, but it does show that one-off credits sit inside reported C1.

---

## 1. Accounting and quality of earnings

Sources: Q3-26 6-K (FS EX-99.2, MD&A, PR; acc. 0001628280-26-068971, 2026-11-02); FY25 40-F (audited FS `ero-20251231.htm`, AIF EX-99.1; acc. 0001628280-26-022073, 2026-03-30); Q4-25 6-K PR (acc. 0001628280-26-015324).

**Bottom line:** I found no fraud-pattern accounting.
- KPMG LLP Vancouver (PCAOB ID 85) has been auditor since 2017. FY25 opinions on the FS and on ICFR are unqualified.
- The only CAM is *realization of recoverable taxes (VAT)*.
- I found no going-concern, material-weakness or restatement language.

The problem is earnings *quality and durability*. TTM earnings are peak-cycle, flattered by non-repeatable gold-stockpile sales and FX gains, and carry some cosmetic presentation choices.

| # | Issue | Evidence (primary) | Why it matters |
|---|---|---|---|
| 1.1 | **Non-repeatable gold-stockpile revenue** | 9M-26 gold concentrate sales were **$120.1M** (13.4% of revenue). Q3-26 was **$69.8M, or 20.0% of revenue** (FS note 14). The stockpile is historic concentrate produced since 2012, recovered at C1 **$621/oz** (Q3 PR). Xavantina's 9M operating income of $118.5M was 34% of the consolidated $345.3M (FS note 3). Sales end "mid-2027" (AIF). | A high-margin legacy inventory is being liquidated. Without it, Xavantina is a mined-gold operation with Q3-26 AISC of **$3,607/oz** against gold at $3,793 (GC=F, 2026-12-09). 2026 mined guidance was **cut from 40-50koz to 30-35koz** (Q3-26 PR), and mined grade fell from 8.15 g/t (Q3-25) to 4.90 g/t (Q3-26). |
| 1.2 | **Peak-cycle margin presented as run-rate** | TTM adj. EBITDA margin **54.0%**; TTM operating margin 40.1%. Operating-margin history (Stage-1 SEC XBRL series): 2020 46.6%, **2021 55.6%**, 2022 30.4%, 2023 22.3%, 2024 23.2%, 2025 34.4%. | Ero's own record shows margin falling from 55.6% to 22.3% within two years after the 2021 peak. It has done this before. |
| 1.3 | **FX gains inside net income; hedge gains used to "restate" C1** | 9M-26 FX gain is **$69.6M** (FS note 18), including **$30.3M realized collar gains**, and booked outside operating income. Management also presents C1 "with YTD $30M FX gain applied" ($2.10-2.30) beside the reported $2.25-2.45/lb (Q3-26 PR guidance table). | 9M-26 pre-tax income of $380.8M includes $69.6M of FX. The adjusted C1 is a non-standard flattering metric. The collar (floor 5.33 / cap 6.27, through Dec-2027) only pays when USD/BRL < 5.33. BRL=X is **5.69** today (yfinance, 2026-12-09), so no further gains accrue at current FX. |
| 1.4 | **Interest capitalization flatters P&L** | **$15.4M of $29.1M** 9M-26 borrowing costs were capitalized to projects in progress (53%; FS notes 10/17). 9M-25: $27.0M. Projects in progress of **$406.9M** are not depreciated. Mineral properties include **$80.9M** of "expansion of near-mine resource potential" not being depreciated (up from $64.7M; FS note 6). | When the Pilar shaft completes (2027), about $20M/yr of interest moves to the P&L and depreciation on about $0.4B starts. Cash interest paid in 9M-26 was $36.7M plus $10.1M other finance costs. |
| 1.5 | **OCF flattered by classification** | Interest paid ($36.7M) and lease payments ($16.4M) sit in *financing*. **FY25 OCF of $395.1M includes a $50M Royal Gold stream advance** classified as "advances from customers" in operating cash flow (9M-25 cash-flow statement; FS note 11). FY25 FCF of $132.4M (Stage-1) is **$82.4M ex-stream**. | The bull's TTM window happens to exclude the advance, so the bull's TTM is fine. Any FY25-based screen (including Stage-1) overstated cash generation by $50M of synthetic debt. |
| 1.6 | **Working capital: inventory and payables both up ~30%** | Inventory $107.1M to **$142.2M** (+33% in 9 months); supplies +40% (FS note 4). Trade payables $92.3M to **$120.0M** (+30%; FS note 9). A further **$14.4M** of capex additions sat in AP, unpaid (FS note 20). Tucumã segment current assets were **$148.9M** vs $54.3M a year earlier (FS note 3). | Stretched payables support OCF. With Tucumã halted, its stockpiles and finished goods face NRV and write-down risk. DSO is clean: **8.4 days** at Sep-26 vs 11.8 at Dec-25 (provisional-pricing receivables). |
| 1.7 | **Non-cash revenue and provisional pricing** | Stream deferred-revenue amortization of **$16.1M** in 9M-26 (FS note 14). Cash received per streamed ounce averaged $1,770 (40% of spot). Concentrate is provisionally priced and settles 0-4 months after shipment. A 10% copper move = **$9.4M** pre-tax (FS note 19). | COMEX copper fell from a $6.58 September average to $5.63 (HG=F, 2026-12-09). Q4-26 will carry negative provisional marks, partly offset by a 2,894 t copper forward at $6.17 (Nov-26). Q4-26 consensus EPS of **$1.32 has not moved in 7 days** (yfinance eps_trend, 2026-12-09) despite the Tucumã halt. |
| 1.8 | **SBC and key-management pay** | 9M-26 SBC of $11.2M includes a **$2.8M PSU-modification credit**, and DSU expense swings with the share price (note 13). FY25 SBC was $24.6M, of which **$18.3M (74%) went to key management**. Total key-management pay was **$27.4M** in FY25 vs $18.0M in FY24 (FY25 FS note 22). | Not dilutive at scale (about 0.6%/yr), but it is a real cost equal to about 3.5% of FY25 revenue to a handful of officers and directors. |
| 1.9 | **Capitalized Furnas spend on an asset Ero does not own** | E&E assets include **$44.6M** for Furnas, of which Ero owns 0% until a DFS, an investment decision and a JV (FS note 7). | This is written off if Ero declines the investment decision. |
| 1.10 | **Reserve statements are internal and stale** | The Dec-31-2025 reserve updates for Tucumã and Caraíba were prepared by Ero's own Resource & Reserve Manager, a non-independent QP. For Tucumã, "**No new drilling, geological reinterpretation or re-estimation work has been incorporated**" (AIF, 2026-03-30). | Reserve-life assumptions in the bull model rest on a depleted 2021 FSU. See 3.3. |
| 1.11 | **Related parties / legacy credit** | Related-party disclosure covers key-management pay only (FY25 FS note 22). A legacy customer, Paranapanema (bankrupt 2022), has a gross receivable of **$27.0M**, a provision of $17.3M, and is "continued to be in default" (Q3-26 MD&A). ANM sales-tax claims total $7.4M, unprovisioned (FY25 FS note 26). | Minor. |

---

## 2. Dilution and capital-structure traps

**Re-derived fully diluted count:** 104,419,206 basic + 0.276M (options, TSM at $21.66; WAEP C$23.14 = US$16.31) + 0.863M PSUs (at 100%; 0-200% range) + 0.253M RSUs = **105.81M**, or **106.67M** with PSUs at 200%. DSUs (364,506) are cash-settled only and so not dilutive. There are **no warrants, convertibles or preferreds** (Q3-26 FS notes 10 and 13). The company's Q3 diluted weighted average was 105,977,099. **The structure is clean today. The traps are in the funding needs ahead.**

| # | Trap | Evidence | Assessment |
|---|---|---|---|
| 2.1 | **Equity precedent** | Nov-14-2023 bought deal of **9,010,000 shares at US$12.35** (US$111M gross; BMO lead) "used to construct the Tucumã Operation" (AIF). Shares went from 92.18M (Dec-22) to 102.75M (Dec-23), +11.5%. | Management funded its last build partly with equity even with an operating cash-flow base. Furnas is roughly 8x the size of that raise. |
| 2.2 | **Furnas funding: about $0.9B for a company with $264M of liquidity** | Ero must "grant Vale Base Metals **up to an 11.0% 'free carry'** on future Furnas Project construction capital expenditures" (AIF, Furnas TR summary). That means Ero funds about **71% of initial capex: 0.71 x $1.28B ≈ $909M** on a Class 5 PEA estimate. Liquidity at Sep-26 was **$264.1M** ($114.1M cash + $150M undrawn RCF). | Any Furnas build in 2029-32 overlaps the 2030 note maturity. In the bull's own base, the funding is a **$300M equity raise in 2030** (+9.4M shares at $32). On my copper deck that raise would price nearer $15-20, which is 15-20M shares or **+14-19%**. A stream or royalty on Furnas is the likely alternative (see 2.4). |
| 2.3 | **Refinancing cliff 2028-2030** | RCF $200M (SOFR + 2.00-4.25%) matures **Dec-2028**. It is secured by the shares of MCSA, NX Gold, Ero Gold and others, with quarterly net-leverage, senior net-leverage and interest-coverage covenants on Rolling EBITDA. **$400M 6.50% senior unsecured notes due 2030-02-15**, callable 103.25% to 100%, with a **101% change-of-control put** (FS note 10). Contractual loan cash flows: **$44.2M** <12m, **$110.5M** 1-2y, **$413.0M** 3-5y (MD&A liquidity table). | Benign at $5.50+ copper (0.5x leverage). In my bear deck ($4.25-4.50 realized) consolidated FCF turns negative and net debt rises to about $0.6B by 2029 (my model). The 2030 notes would then have to be refinanced in a weak tape. |
| 2.4 | **Stream financing at a high implied cost** | 2025 **Stream Supplement**: **$50M** upfront for raising the 25%-of-gold threshold from 93koz to **160koz**, with deliveries of the extra ounces from **2028** (AIF; FY25 FS note 11). Royal Gold pays 40% of spot. NX Gold and Ero Gold equity are pledged to Royal Gold. | My calculation: 67koz x 60% of spot is $141M of foregone revenue at $3,500 gold. Delivered over 5-7 years from 2028, the implied cost of capital is about **20-24% at $3,500 gold** (26% at $3,800 over 5 years). Ero sold future gold at an equity-like cost in 2025, which says capital was tight then. |
| 2.5 | **Copper prepayment** | Non-priced prepayment ($75M total), repaid by delivering LME copper warrants. $9.1M principal is left, with a 3-month maturity (note 10). | Runs off. Not a trap, but it is another instance of pre-selling metal for liquidity in 2024-25. |
| 2.6 | **Shelf / ATM** | EDGAR submissions (2025-10 to 2026-12-09) show no F-10, F-3 or 424B filings. Stage-1 `shelf_24m` is empty. | A Canadian base-shelf prospectus on SEDAR+ was **not checked (UNVERIFIED)**. |
| 2.7 | **Holder overhang** | **FIL Limited** (Fidelity International) cut from **9,319,597 shares (8.9%, event 2026-06-30; 13G/A filed 2026-08-06)** to **2,961,022 (2.8%, event 2026-11-30; 13G/A filed 2026-12-07)**. That is **-6.36M shares, or 6.1% of shares outstanding**, sold in five months. FMR LLC holds 4.3% (13G/A filed 2026-08-06). | A large long-only holder exited into the drawdown. Insider trades are not visible because Ero is an FPI with no Form 4 filings, and SEDI was not checked (UNVERIFIED). |

---

## 3. Competitive and margin-compression risk

**3.1 Price-taker at a peak price.** Ero sells concentrate to international traders, with "eight significant customers (five copper, three gold)" in 9M-26 (FS note 3). It has no pricing power.
- COMEX copper is **$5.63** (HG=F, 2026-12-09).
- Its 5-year monthly median is **$4.32**, its 10-year median **$3.77** and its 20-year median $3.33.
- The 5-year 90th percentile is **$6.17**; the all-time monthly high was $6.59 in Aug-2026, and the daily high $6.80 on 2026-09-09 (yfinance HG=F monthly since 2000).

Today's price sits at roughly the 85th-90th percentile of the last 5 years. The bull's base uses the **futures curve** (Dec-27 $5.91, Dec-28 $6.19; yfinance HGZ27/HGZ28.CMX), which is contango carry, not a forecast.

**Gold**, which drives Xavantina, is **$3,793**, down 29% from the **$5,318** peak on 2026-01-29 (GC=F).

**3.2 Cost inflation is structural, not transitory.**
- Caraíba C1 went from $2.20 (YTD-25) to **$2.81** (YTD-26) and **$2.89** in Q3-26. Caraíba mining cost per lb rose from $1.62 to $2.25, +39% (MD&A C1 reconciliation).
- 2026 C1 guidance was **raised** to $2.25-2.45 (Caraíba $2.55-2.75, from $2.30-2.50), citing BRL strength and "inflationary pressures associated with the ongoing U.S.-Iran conflict" (Q3-26 PR).
- Cost-of-sales lines 9M-26 vs 9M-25: contracted services **+115%** ($48.7M to $104.4M), salaries +34%, maintenance +44% (FS note 15). Part of this is Tucumã reaching commercial production.
- **Caraíba is the marginal asset.**
  - 9M-26 segment EBITDA (operating income $88.1M + D&D $63.5M) was **$151.6M**, against Caraíba capex of **$138.7M** ($85.4M sustaining, $42.7M growth).
  - The all-in cost (cost of production + sales + site G&A + sustaining capex - by-products) works out to about **$4.71/lb** (derived from FS note 3 and the MD&A capex table; the by-product split is approximate).
  - At realized $4.25-4.50, the bull's own bear deck, Caraíba burns cash.
- **The BRL tailwind is real and I credit it.** BRL=X is 5.69 today vs a 5.0-5.16 monthly average in Apr-Oct 2026. That cuts the USD cost base by about 7.5% in my model.

**3.3 Tucumã: grade decline, contact water and licensing are the specific threats.**
- **Grade.** Head grade has gone 1.74% (YTD-25) to 1.44% (YTD-26) to **1.30% (Q3-26)**, with recovery down from 89.2% to **85.0%** (MD&A).
  - Depleted reserves at Dec-31-2025 are **39.24 Mt at 0.82% Cu (322.3kt contained)**, priced at a $3.00/lb reserve price (AIF Table 1-14 image).
  - Open-pit **high-grade M&I is only 7.0 Mt at 2.16%** (151.6kt). Low-grade is 36.1 Mt at 0.55% (AIF Table 1-13 image).
  - At the 9M-26 blend (about 55% high-grade), the high-grade runs out around 2029-30. After that, head grade trends to about 0.6-0.7%, and 4 Mtpa x 0.65% x 87% recovery = about **23kt/yr**.
- **Water.** The AIF's own contact-water estimate rises from **227 m³/h** (start-up, wet season) to **834 m³/h at Year 5** and 945 m³/h ultimate (AIF Table 1-12). The effluent treatment plant's remaining modules were "expected to be installed by the end of H1 2026" (AIF), yet the Nov-2026 overflows still happened. **The water-management problem scales up, not down, as the pit and dumps grow.**
- **Licence.** The main **"Mine and Plant operation" licence LO 14850/51 expires 2027-05-02** (AIF Table 1-11; "remains valid until such time as renewal application is processed"). SEMAS, the regulator that just suspended the mine, will decide the renewal within about 5 months.

**3.4 Named competitors (yfinance `info`, 2026-12-09):**

| Peer | Mkt cap | EV/EBITDA (ttm) | Relevance |
|---|---|---|---|
| Hudbay (HBM) | $8.53B | 6.5x | Americas Cu-Au mid-tier; the bull's base-multiple anchor |
| Capstone (CS.TO) | C$7.07B | 8.1x | Chile/US mid-tier with growth |
| Lundin Mining (LUN.TO) | C$22.1B | 10.1x | Larger diversified |
| First Quantum (FM.TO) | C$23.6B | 15.1x | Cobre Panamá restart is a large supply swing; status **UNVERIFIED** (no search budget) |
| Teck (TECK) | $27.2B | **4.1x** | Large copper producer at ERO's multiple, so the market is not paying growth multiples to copper-heavy names at peak EBITDA |
| Atalaya (ATYM.L) | £1.21B | **3.7x** | Single-country (Spain) mid-tier at a discount, the closest analogue to a single-jurisdiction discount |
| Ivanhoe (IVN.TO) | C$9.4B | 94.8x | Shows the market pays for *tier-1 growth*, not for Ero's +16% (2026 to 2028 outlook) |

The "competition" that matters is (a) new supply from larger producers, which caps price (**UNVERIFIED** magnitudes), and (b) **Vale Base Metals**. VBM keeps 100% of Furnas until Ero completes the DFS and commits capital, then takes a carry. It sets the terms, not Ero.

**3.5 Pull-forward and customer concentration.** Copper demand narratives (electrification, AI-power capex; Stage-1 triage) are priced into the curve. Industry demand pull-forward is **UNVERIFIED** here. Per-customer revenue concentration is not disclosed in interim filings (**UNVERIFIED**). The AIF says Ero is "not dependent on a particular purchaser" (per bull; I did not re-locate the phrase).

---

## 4. Pre-mortem (written 2031-12-09): "ERO fell 75%, from $21.66 to about $5.40"

1. **Tucumã never got back to its 2026 run-rate (2027).**
   - SEMAS approved the remediation plan only in Q1-27, with conditions requiring the effluent treatment plant and expanded sump/pumping capacity before full throughput.
   - Mining restarted in Q2-27 at a reduced rate.
   - The **LO 14850/51 renewal (due 2027-05-02)** came with water-discharge conditions and a monitoring regime. A second wet-season exceedance in early 2028 triggered another partial stoppage.
   - Tucumã made about 22kt in 2027 against the 35-40kt outlook.
2. **Copper mean-reverted.** The Sep-2026 spike to $6.80 proved to be the cycle top. COMEX averaged about $4.60 in 2028-30, near its 5-year average of $4.55 at the start, as new supply arrived and China demand cooled. Realized copper of about $4.35 put Caraíba (all-in about $4.7/lb, with C1 about $2.9-3.1) into cash burn.
3. **The 2026 earnings base disappeared.**
   - The gold concentrate stockpile ran out in mid-2027.
   - Gold fell back toward $3,000, and Xavantina's mined AISC ($3,500+/oz) left it at break-even.
   - The Stream Supplement deliveries starting in 2028 took a further slice.
   - Xavantina's reserves (2.1 Mt at 6.92 g/t; technical-report horizon 2025-2031) ran out on schedule.
   - FX-hedge gains vanished once BRL weakened past the collar floor.
   - Consolidated EBITDA fell from $657M (TTM Sep-26) to about $200M in 2029.
4. **Caraíba's Pilar shaft slipped** into 2028, grades stayed at 0.9-1.0%, and Caraíba never reached the 45-50kt outlook.
5. **Balance sheet.**
   - Net debt went back above $600M by 2029.
   - The RCF (Dec-2028) was renewed smaller, and the **$400M 6.5% notes due Feb-2030** were refinanced in 2029 at about 9.5%.
   - The company also sold a copper stream on Caraíba and raised about $200M of equity at about $9 (22M shares, +21%).
6. **Furnas became a liability, not an option.**
   - The PFS slipped to 2028.
   - Brazilian three-phase licensing (preliminary licence with EIA, then installation licence, then operating licence) only started in 2028. Ero's own Tucumã took from the 2012 preliminary-licence filing to an LI in 2021 and an LO in 2024 (AIF).
   - The DFS put capex well above the $1.28B Class 5 PEA figure.
   - Facing a roughly $1B+ share (71% including the 11% carry) with no LI, the board deferred the investment decision. The $60-100M of capitalized E&E was written off.
7. **Multiple compression.** The market re-rated Ero as a sub-scale, short-reserve-life, single-country producer at 3.5-4.0x trough EBITDA, in line with Atalaya and Teck in 2026. Equity of about $650M on about 130M shares gives **about $5.0-5.5**.

**The signals were all visible in Dec-2026:**
- copper at the 85th-90th percentile;
- Tucumã grade falling quarter after quarter;
- an operating licence expiring in May-2027;
- the AIF forecasting 3.7x more contact water;
- non-recurring gold propping up Q3;
- Fidelity International selling 6% of the company;
- consensus FY27 EPS of $4.75 that even my bull case barely reaches.

---

## 5. Bull math audit

### 5.1 Errors and aggressive assumptions in the bull bridge

| # | Bull assumption | Problem (evidence) | Correction | Effect on base Y5 |
|---|---|---|---|---|
| 1 | P0 $21.99 | Stale by 1.5 hours | $21.66 (IBKR 19:41 UTC) | Multiples about 1.5% *higher*, which favors the bull. Noted for honesty. |
| 2 | **Copper deck = futures curve x0.95** ($5.45 in 2027, $5.75 in 2028, **$5.85 in 2029-31**) | Contango is storage and interest carry, not an expected price. Spot is about the 5-year 90th percentile ($6.17 p90, $4.32 median). The curve already assumes copper *rises* from a near-record level. | **Flat at spot: realized $5.35** (COMEX $5.63 x 0.95) | 2031 EBITDA $392M becomes **$319M**, and 2031 net cash $302M becomes $47M: **-0.26x** |
| 3 | **Furnas at $1,799M in 2031 (0.70x P/NAV)**, about 40% of base equity | Furnas licensing "has not yet commenced" (AIF, Mar-2026). The PFS is only "expected to be published in 2027" (Q3-26 MD&A). Pará three-phase licensing (LP, LI, LO); Tucumã took 2012 to 2021 for the LI (AIF). The base's own Furnas capex of $150M/$350M/$350M in 2029-31 needs an LI by about 2029, which is not credible. The PEA NPV8 also assumes no licensing delay: a 4-year slip costs about 27% of NPV at 8% (derived). | Pre-LI option: about **0.25x P/NAV on 60% of $3.2B, less the carry (11% x $1.28B ≈ $141M), plus Ero spend ≈ $450M** in 2031 ($250M in 2029). No Furnas construction capex and no $300M raise in the base. | **-0.57x** |
| 4 | Exit 5.5x EV/EBITDA in base | ERO trades at 4.07x TTM on peak EBITDA. Teck 4.1x and Atalaya 3.7x. Single country, a short Tucumã high-grade life, and Xavantina reserves to about 2031. Cyclicals do not get peer-average multiples on mid-cycle-plus EBITDA. | **5.0x** | **-0.08x** |
| 5 | Tucumã restart ~Q1-27, 30kt in 2027, 35-36kt in 2028-29, 28kt in 2031 | No approval or restart 6-K through 2026-12-09. LO 14850/51 expires 2027-05-02. Wet-season contact water rises 3.7x by Year 5. Head grade is falling (1.30% Q3-26). High-grade M&I is 7.0 Mt at 2.16%. | 24 / 34 / 33 / 28 / 24 kt (restart ~Q2-27; high-grade depleted ~2030) | Volume cut of about 18kt over 2027-31 |
| 6 | Caraíba 42-48kt with the Pilar shaft | Grade 1.14% to **0.90%** YoY. C1 $2.81 YTD. The shaft is "expected in 2027", with no slack. | 40 / 44 / 46 / 46 / 45 kt | Small |
| 7 | 2026 year-end net debt $300M | Q4-26 lost about 5-6 weeks of Tucumã, lower copper (Q4 COMEX about $6.0 vs Q3 $6.48), and negative provisional marks | $320M | Small |
| 8 | Tax 17% | FY25 effective rate was 19.4% ($64.1M on $331.0M; FY25 FS note 21). 9M-26's 16.5% was helped by FX gains. | 20% | Small |
| 9 | Probability chain: x1.1 for "depressed entry" | The bull itself says the 46% drawdown "tracks copper's ~18% retreat with ~2.5x leverage" plus an *unresolved* regulatory event. That is not mispricing, so the factor double-counts. | Removed | See section 8 |
| 10 | Consensus FY27 EPS $4.75 treated as "possibly stale" | My base 2027 EPS is **$1.31** and my corrected bull **$3.91**. Consensus sits above my bull case. | — | Negative-revision overhang, not a catalyst |

**Internal-consistency check:** I fed the bull's own deck, the 5.5x multiple and the $1,799M Furnas value into my cost-calibrated model. It returns **1.75x at Year 5**, against the bull's 1.74x. The bull's arithmetic is sound. **All of the gap comes from assumptions:**
- Furnas: -0.57x
- copper deck: -0.26x
- multiple: -0.08x

My operating cuts to Tucumã and Caraíba roughly offset the removal of the bull's own Furnas capex and equity raise.

### 5.2 Corrected base bridge

Model: `/tmp/claude-0/s/834364320345/scratchpad/ERO/bear/bear_model.py`.

**Calibration:** fixed plus variable costs per tonne, derived from 9M-26 segment data (FS note 3). The model reproduces 9M-26 costs exactly: Caraíba $197.1M vs actual $197.2M, Tucumã $95.1M vs $95.0M.

**Other inputs:**
- BRL adjustment x0.925; cost inflation 2.5%/yr.
- Gold $3,500, with gold revenue x0.85 for the stream.
- Xavantina mined 45koz/yr, falling to 35koz in 2031; stockpile 15koz in H1-27.
- Sustaining capex ~$170M/yr (9M-26 run-rate $177M); growth $70M falling to $35M; Furnas studies $30-80M/yr.
- SBC $18M; share count +0.7%/yr.

| Corrected base (realized Cu $5.35 flat) | 2027 | 2028 | **2029 (Y3)** | 2030 | **2031 (Y5)** |
|---|---|---|---|---|---|
| Copper (kt) | 64 | 78 | 79 | 74 | 69 |
| Revenue ($M) | 936 | 1,051 | 1,063 | 1,005 | 919 |
| Adj. EBITDA ($M) / margin | 395 / 42% | 462 / 44% | 460 / 43% | 394 / 39% | 319 / 35% |
| Net income ($M) / EPS | 139 / $1.31 | 184 / $1.72 | 190 / $1.76 | 141 / $1.29 | 84 / $0.77 |
| FCF after capex, interest and leases ($M) | 51 | 127 | 139 | 65 | -15 |
| Net debt ($M; negative = net cash) | 269 | 142 | 3 | -62 | -47 |
| Diluted shares (M) | 106.6 | 107.3 | 108.1 | 108.8 | 109.6 |
| EV at 5.0x + Furnas - net debt - stream $95M | | | 2,300 + 250 - 3 - 95 = **$2,454M** | | 1,595 + 450 + 47 - 95 = **$1,997M** |
| **Price / multiple of P0** | | | **$22.71 / 1.05x** | | **$18.20 / 0.84x** |

**Scenario table (Year 5, 2031):**

| Scenario | Prob. | Deck (realized Cu / Au) | Key differences | Y5 price | x P0 |
|---|---|---|---|---|---|
| Bear | 0.35 | $4.50 in 2027, then $4.25 / $3,000 | Tucumã restart H2-27; Caraíba cash-negative; net debt about $0.9B by 2031 with no capex cuts. Realistically capex is cut and equity is raised. | about $3-6 (distressed recap) | **~0.2x** |
| **Base** | 0.53 | $5.35 flat / $3,500 | As above | **$18.20** | **0.84x** |
| Bull | 0.12 | $6.50 / $7.00 / $7.00 / $7.50 / $7.50 (the bull's bull deck) / $4,500 | Top-of-guidance volumes; Furnas $2.5B (construction under way); 7.0x; net cash $1.0B | $83.52 | **3.86x** |
| **Probability-weighted** | 1.00 | | | about $21 | **~0.98x** (about 0% 5-year IRR, vs the bull's 1.62x) |

**Sensitivities on the corrected base:**
- Bull's futures deck: 1.10x.
- Bull's deck plus 5.5x plus the bull's Furnas value: 1.75x.
- Flat $5.35 copper with Furnas at 0.5x P/NAV (about $0.85B): about 1.0x.

**Corrected base-case Year-5 multiple of P0: 0.84x** (range 0.8-1.1x on reasonable deck and multiple choices).

### 5.3 Reverse-solve for 5x and 10x (my model; bull volumes, about $1.0B net cash, Furnas at $3.3B)

| Target | at 7.5x EV/EBITDA | at 10x EV/EBITDA |
|---|---|---|
| **5x ($108.30)** | realized Cu **≈ $8.15/lb** flat 2027-31 (COMEX ≈ $8.6; +52% vs spot realized, +30% vs the $6.59 monthly ATH) | ≈ $7.20/lb |
| **10x ($216.60)** | ≈ $14.25/lb | ≈ $12.20/lb |

This agrees with the bull's "≈$8.1/lb at 7.5x". 10x has no fundamental path. 5x needs copper about 30% above its all-time monthly high, **sustained**, *and* flawless Brazilian execution, *and* no dilution, *and* a peak-cycle multiple of 7.5x or more. That is four low-probability conditions that must all hold together.

---

## 6. Verdict: **KILL** (for the 5-10x mandate)

**Justification:**
- **(i) No scenario reaches 5x at Year 5.** My corrected bull is 3.86x, and the bull's own bull case is 4.64x.
- **(ii) The corrected base is 0.84x and the probability-weighted outcome about 1.0x.** Once copper is held at spot instead of the contango curve and Furnas is valued as the pre-licensing option it is, the base does not beat cash.
- **(iii) The touch paths need copper about 30% above its all-time monthly high, sustained.** That is the opposite of a mispriced asymmetric setup: the stock starts at a peak commodity price with a 54% TTM EBITDA margin.
- **(iv) The asset carrying 47% of operating income is under active suspension.** Its main operating licence expires 2027-05-02, its high-grade ore runs out around 2030, and its contact-water load is forecast by the company to rise 3.7x.
- **(v) Every upside path runs through a roughly $0.9B Furnas funding need plus a $400M 2030 maturity.** On a $264M liquidity base, success is likely to be diluted.

The bull analyst reached the same "NO" (P5_touch ≈ 4%). The red-team finds that answer too generous, not too harsh. This is **not** a short recommendation: at 4.1x EBITDA with 2.5x copper beta, ERO is a reasonable *copper call*. It is not a 5-10x candidate, and it should not stay on the watchlist for this mandate.

---

## 7. Three falsifiable kill criteria (next 2-4 quarters)

Each criterion is measurable from Ero 6-Ks, MD&A or COMEX data. Any one firing confirms the thesis is dead even for the bull's 3.6-4.6x best case.

| # | KPI | Threshold (kill if) | Window / source |
|---|---|---|---|
| K1 | **Tucumã restart and licence** | Mining **and** processing at Tucumã not both resumed by **2027-03-31**; **or** Tucumã Q2-27 copper production **< 6,000 t** (Q3-26: 8,958 t); **or** LO 14850/51 (expiry 2027-05-02) not renewed or extended without throughput-limiting conditions by **2027-06-30** | 6-K press releases; Q1-27 production release (~Apr-2027); Q2-27 MD&A (~Aug-2027) |
| K2 | **2027 guidance and Caraíba grade/cost** | 2027 consolidated copper guidance midpoint **< 75kt** (three-year outlook 75-85kt), **or** consolidated C1 guidance midpoint **> $2.50/lb** (2026: $2.25-2.45), **or** Caraíba processed grade **< 0.95%** in both Q2-27 and Q3-27 (YTD-26: 0.90%), meaning the Pilar-shaft step-up has not arrived | 2027 guidance 6-K (likely Feb-2027); Q2/Q3-27 MD&A |
| K3 | **Cash generation and balance sheet** | Net debt (company definition) **> $400M** at 2027-06-30 or 2027-09-30 (Sep-26: $353.5M); **or** any new equity issuance or stream/royalty sale before a Furnas investment decision; **or** COMEX copper quarterly average **< $5.00/lb** in any 2027 quarter | Q2/Q3-27 PR "Net debt" line; 6-K / SEDAR+; HG=F |

---

## 8. Adjusted probabilities

### Outside-view anchor

From `05_calibration/base_rates.json`, start cap $150M-5B, 7 windows from 2011 to 2021. These are survivors only, so they are biased upward.

| Measure | Range | Median |
|---|---|---|
| P(touch ≥5x within 60 months) | 2.8-7.9% | **5.8%** |
| P(touch ≥10x) | 0.5-2.4% | **1.0%** |
| P(terminal ≥5x) | 0.9-5.9% | **2.6%** |
| Median terminal multiple | | 1.24x |

### P5_touch adjustment chain

| Step | Factor | Running | Evidence |
|---|---|---|---|
| Anchor | | 5.8% | Median touch ≥5x, $150M-5B start |
| Survivorship | x0.8 | 4.6% | Anchor uses currently listed stocks only |
| Volatility / operating leverage | x1.3 | 6.0% | ERO.TO realized vol 53% since 2017 (65% last year); IBKR IV 65%. Above the cohort average. Slightly below the bull's x1.4 because the cohort already contains high-vol small caps. |
| Peak-cycle starting point | x0.5 | 3.0% | COMEX $5.63 vs 5-year median $4.32 and 10-year median $3.77 (HG=F); TTM adj. EBITDA margin 54%. 5x needs realized ≥ $8.15/lb at 7.5x (5.3), i.e. +30% above the all-time monthly high, sustained. At the actual copper ATH (Sep-2026) ERO reached only 1.88x today's price. |
| No nonlinear volume step in the window | x0.85 | 2.6% | 2028 outlook is +16% (80-90kt). Furnas licensing not started (AIF); Tucumã's own licensing took 2012 to 2024. |
| Live regulatory / permit / grade risk at 47% of operating income | x0.8 | 2.1% | Tucumã suspended (6-K 2026-11-27); no restart 6-K by 2026-12-09; LO expiry 2027-05-02; contact water x3.7 by Year 5; high-grade M&I 7.0 Mt |
| Success-path dilution | x0.9 | **1.8%** | About $909M Furnas share (71% of $1.28B) and $400M of 2030 notes vs $264M liquidity; Nov-2023 equity precedent |
| *(Bull's x1.1 "depressed entry")* | *removed* | | The drawdown is commodity- and event-driven (the bull's own attribution) |
| **Final P5_touch** | | **≈ 0.02** | |

**Cross-checks:**
- **GBM upper bound.** Risk-neutral drift (rf 4%) with σ 45/55/62% gives P5_touch of 6.5% / 9.9% / 11.9%; adding a 5% equity premium gives 10-15%. This ignores that the equity is anchored to copper, that copper mean-reverts from record levels, and that 5x needs a fundamental impossibility unless copper re-rates. Treat it as a ceiling, not an estimate.
- **Fundamental route.**
  - P(COMEX ≥ ~$8.6, sustained for long enough to show in EBITDA, by 2031) is about **10-15%** (judgment). A driftless 22%-vol GBM gives about 39% for an *instantaneous* touch, before mean reversion and the sustain requirement.
  - Multiply by P(Tucumã running, no material dilution, ≥7.5x multiple at peak | copper there) of about **15-25%**.
  - Result: **1.5-3.8%**, centered near 2.5%.
- **Reconciliation.** The chain gives 1.8% and the fundamental route about 2.5%. I adopt **0.02**, half the bull's 0.04.

**P5_terminal** (needs ≥ $108.30 on 2031-12-09):
- Chain: 2.6% x 0.8 x 1.1 (vol helps terminal less than touch) x 0.5 x 0.85 x 0.8 x 0.9 = **0.70%**, so **0.007**.
- Consistency: no corrected scenario reaches 5x at Year 5 (bull 3.86x), so P5_terminal must sit in the far tail of the bull bucket: 0.007 ≤ P(bull) = 0.12, and ≤ P5_touch.

**P10_touch:**
- Chain: 1.0% x 0.8 x 1.3 x **0.2** = **0.21%**, so **0.002**.
- The x0.2 reflects that there is no fundamental path. 10x needs realized copper ≥ $12.20/lb even at 10x EBITDA (5.3), and the implied equity value of about **US$23.7B** ($216.60 x 109.6M shares) would exceed Lundin (C$22.1B ≈ US$15.5B) and First Quantum (C$23.6B ≈ US$16.5B) today, at CADUSD 0.6991 (yfinance, 2026-12-09). An acquisition at ≥5x P0 is effectively 0: change-of-control precedent for mid-tier miners is a premium of tens of percent (a generalization, **UNVERIFIED**).

**Summary: P5_touch 0.02 | P5_terminal 0.007 | P10_touch 0.002.** The CIO bar (P5_touch > 50%) fails by a factor of about 25.

---

## 9. Data gaps / UNVERIFIED

- **Event status.** Whether the Tucumã remediation plan was filed on or before 2026-12-03, and whether SEMAS has responded. The web-search budget was exhausted, so EDGAR (no 6-K after 2026-12-01) is the only check. Pará rainy-season timing is also UNVERIFIED.
- **LO renewal.** Status of the LO 14850/51 renewal application (AIF says the permit remains valid while renewal is processed).
- **Furnas.** Licensing timeline (I use the Tucumã precedent) and the final carry. The free carry is "up to 11.0%" (AIF); the exact capex categories it covers are UNVERIFIED.
- **Caraíba reserves.** The Dec-2025 Caraíba reserve table (image, not extracted). Caraíba reserve life is UNVERIFIED.
- **Holdings and filings.** Canadian base shelf on SEDAR+; insider trades on SEDI; Cobre Panamá status; industry cost curve; copper incentive price.
- **Stream cost.** The stream-supplement cost of capital (20-26%) depends on an assumed 5-7 year delivery schedule from 2028.
- **Model choices.** Bear-case capex flexibility (the model holds capex flat, which overstates distress). The BRL cost-share assumption (80%). Tucumã fixed/variable split (fitted to one 9-month period).
- **Analyst data.** Analyst targets and estimates on yfinance carry no timestamps.

## 10. Sources

- **IBKR** `get_price_snapshot` conid 491932200: last $21.66 at ts 1796845277 (2026-12-09 19:41:17 UTC), bid/ask, prior close, misc_statistics, IV 0.651, HV 0.762. `get_option_parameters` / `get_option_data` (Jan-19-2029 chain) and snapshots of the 22.5/30/40/50 calls (2026-12-09).
- **SEC 6-K acc. 0001628280-26-068971** (2026-11-02): [Q3-26 interim FS](https://www.sec.gov/Archives/edgar/data/1853860/000162828026068971/erocopper-fsx2026q3.htm) (notes 3, 4, 6, 7, 9, 10, 11, 13-21), [MD&A](https://www.sec.gov/Archives/edgar/data/1853860/000162828026068971/erocopper-mdax2026q3.htm) (operations, C1 reconciliations, capex, liquidity, share data), [press release](https://www.sec.gov/Archives/edgar/data/1853860/000162828026068971/erocopper-pressreleasex202.htm) (guidance, adjusted EBITDA reconciliation).
- **SEC 6-K acc. 0001171843-26-007735** (2026-11-27): [Tucumã suspension](https://www.sec.gov/Archives/edgar/data/1853860/000117184326007735/exh_991.htm). **SEC 6-K acc. 0001171843-26-007812** (2026-12-01): [remediation plan update](https://www.sec.gov/Archives/edgar/data/1853860/000117184326007812/exh_991.htm).
- **SEC 6-K acc. 0001628280-26-015324** (2026-03-05): [Q4-25 press release](https://www.sec.gov/Archives/edgar/data/1853860/000162828026015324/erocopper-pressreleasex202.htm) (Q4-25 adjusted EBITDA $186.7M; FY25 $409.7M).
- **SEC 40-F acc. 0001628280-26-022073** (2026-03-30): [FY25 audited FS](https://www.sec.gov/Archives/edgar/data/1853860/000162828026022073/ero-20251231.htm) (KPMG opinions and CAM, notes 21, 22, 26), [40-F](https://www.sec.gov/Archives/edgar/data/1853860/000162828026022073/ero-20251231_d2.htm), [AIF](https://www.sec.gov/Archives/edgar/data/1853860/000162828026022073/a991-2026aif.htm) (2023 bought deal; Stream Supplement; three-year outlook; Tucumã permits Table 1-11, contact water Table 1-12, Dec-2025 resources/reserves Tables 1-13/1-14 [images `imagea.jpg`, `image1a.jpg`]; Xavantina reserves; Furnas 11% free carry; licensing history).
- **SEC Schedule 13G/A** acc. 0000318989-26-000206 (FIL Limited, filed 2026-12-07, event 2026-11-30: 2,961,022 shares, 2.8%); acc. 0000318989-26-000148 (FIL, filed 2026-08-06, event 2026-06-30: 9,319,597 shares, 8.9%); acc. 0000315066-26-001997 (FMR LLC, 4.3%).
- **SEC EDGAR submissions JSON** CIK0001853860 (fetched 2026-12-09): filing list; no F-10/F-3/424B; no 6-K after 2026-12-01.
- **yfinance** (fetched 2026-12-09):
  - HG=F (monthly since 2000; daily 2y), HGZ26/HGH27/HGZ27/HGZ28.CMX, GC=F, BRL=X.
  - ERO and ERO.TO full daily history.
  - ERO earnings_estimate / eps_trend / eps_revisions / upgrades_downgrades / analyst_price_targets.
  - Peer `info`: HBM, CS.TO, LUN.TO, FM.TO, FCX, TECK, SCCO, IVN.TO, ATYM.L, SFR.AX.
- **Stage-1 inputs:** `01_screen/shortlist.json` (ERO), `01_screen/data/shortlist_enriched/ERO.json` (XBRL annual series used for the 2020-2025 margin history), `ERO_press_release_scan.json` (empty), `01_screen/data/triage/web_notes.json`, `01_screen/screen_report.md` §4-5.
- **Calibration:** `05_calibration/base_rates.json` (start_cap_150M_5B, 7 windows).
- **Scratch model:** `/tmp/claude-0/s/834364320345/scratchpad/ERO/bear/bear_model.py`.
