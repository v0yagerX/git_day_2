# LEGN (Legend Biotech Corporation): Stage-3 Short-Seller Red-Team

**Role:** independent red-team. The only mandate is to break the bull thesis. Every bull number that matters was re-pulled from primary sources (SEC 6-K/20-F/424B5/S-8, IBKR, yfinance). Where a figure could not be verified, it is marked UNVERIFIED and left out of the math.
**Date:** 2026-12-09. **Bull dossier audited:** `02_dossiers/LEGN_bull.md`.

## 0. Reference price and scale

| Item | Value | Source / timestamp |
|---|---|---|
| **P0** | **$16.87 per ADS** (1 ADS = 2 ordinary shares) | IBKR `get_price_snapshot`, conid 425569443 (SMART), status REALTIME. Last-trade ts 1796843896 = **2026-12-09 19:18:16 UTC**. Bid/ask 16.78/16.88, prior close 16.88. |
| 5x / 10x P0 | **$84.35 / $168.70** per ADS | derived |
| 52-week range | $15.145 to $37.50. Open 52 weeks ago: $26.01 | IBKR misc_statistics, 2026-12-09 |
| Volatility | 30-day historical 84.6%; underlying IV 80.6%. Jan-19-2029 call mid-IVs are 77-84% (strikes 17.5/30/35/37.5), with very wide markets (e.g. 30C bid 2.5 / ask 7.5). | IBKR snapshots, 2026-12-09 |
| All-time-high close | $76.50 (2023-07-28). Lowest close $15.25 (2026-11-20). | yfinance full history, fetched 2026-12-09 |
| Best 5-year forward multiple in LEGN's history | **3.11x** from any start date since the June-2020 IPO (best start 2021-03-09). The stock has never 5x'd in any window, even across the Carvykti approval and the 2023 hype peak. | yfinance daily closes, computed 2026-12-09 |
| Basic shares | 387,938,033 ordinary = 193.97M ADS | Q3-26 6-K note 11 (acc. 0001801198-26-000026, filed 2026-11-10) |
| Market cap (basic) | **$3,272M** | 193.97M x $16.87 |
| Cash + time deposits / Janssen advance | $852.5M (460.7 + 391.8) / $44.1M | Q3-26 6-K balance sheet, 2026-09-30 |
| EV (ex-leases) | **$2,464M**, i.e. 1.81x TTM revenue of $1,358.5M | derived |

Bull numbers re-verified and confirmed: TTM revenue $1,358.5M (FY25 XBRL `Revenue` $1,028.9M less 9M-25 $722.5M, plus 9M-26 $1,052.1M). TTM operating income $35.1M. TTM net income -$0.2M. Q3-26 NTS ~$710M (+36%; US +19%, ex-US +86%) per the Q3-26 PR (Ex. 99.1). Janssen advance $44.1M at 7.49%. June-2026 offering of 15.4M ordinary at $29.35/ADS, net $211.6M. S-8 for 19.1M shares. Price reaction to the Q3 print ($24.29 to $20.41) per yfinance.

---

## 1. Accounting and quality of earnings

Sources: Q1/Q2/Q3-26 6-Ks (acc. 0001801198-26-000014 / -000022 / -000026), FY25 20-F (acc. 0001801198-26-000008), SEC XBRL companyfacts CIK0001801198 (fetched 2026-12-09; it holds no 2026 periods, so all 2026 figures are from the 6-K documents).

**Bottom line:** I found no fraud-pattern accounting. EY LLP (PCAOB ID 42) has audited FY23-25 with no auditor change, and there is no material-weakness or going-concern qualification. The problem is that the "profitability inflection" is low quality. It is flattered by one-offs, built on partner-reported data, and its true cash cost is booked partly outside operating cash flow.

| # | Issue | Evidence (primary) | Why it matters |
|---|---|---|---|
| 1.1 | **The "inflection" is mostly one-offs** | TTM OI is $35.1M. Q2-26 includes a **$56.0M Janssen milestone** at ~100% margin (Q2-26 6-K note 3; Q1-26 6-K note 12 says three EU approval milestones). Q3-26 includes a **$24M one-time SBC forfeiture credit** (CFO on the Q3 call, per Mitrade transcript 2026-11-11). Q3-26 SBC was **-$9.6M** vs +$19.3M in Q1 and +$17.3M in Q2 (6-K ANI reconciliations). **Underlying TTM OI is -$44.9M.** 9M-26 OI of $54.7M becomes about **-$25M** underlying. Quarterly OI: Q1-26 -$49.8M, Q2 +$57.7M (+$1.7M ex-milestone), Q3 +$46.8M (~+$22.8M ex-credit, **6.3% margin**). | The bull's x1.4 "verified profitability inflection" rests on two non-recurring items. Underlying profitability is one quarter old and is a 6% margin. |
| 1.2 | **No gross-margin operating leverage** | Collaboration GM (collab revenue less cost of collab revenue): Q1-25 62.6%, Q2-25 56.8%, Q3-25 56.8%, Q4-25 57.0%, Q1-26 41.2%, Q2-26 58.3%, **Q3-26 58.4%**. FY23 42.3%, FY24 55.2%, FY25 58.0%. Derived from 6-K/20-F income statements. Collab revenue rose 61% (Q2-25 $219.7M to Q3-26 $353.2M) with GM flat. | The bull's 60-61% (base) and 63-65% (bull) are not evidenced. The capacity build (Raritan: ROU assets $311.6M, up from $285.2M; a new Janssen lease from Feb-2026) adds fixed cost that will de-lever if volume disappoints. |
| 1.3 | **Revenue depends on partner-reported data** | "The net trade sales figure is based on information provided to Legend Biotech by Janssen, and Legend Biotech has not independently verified the accuracy of such sales figure" (6-K 2026-10-13, acc. 0001171843-26-006593). About 98% of 9M-26 revenue is Janssen-sourced (collab $977.7M + Janssen license $55.7M of $1,052.1M). | Single-counterparty revenue and cost allocation. Legend books 50% of J&J-reported sales and 50% of J&J-allocated costs. Legend has limited visibility into gross-to-net and cost allocations. |
| 1.4 | **Cash cost of the franchise is partly outside OCF** | 9M-26 OCF is **-$141.9M**. The bull adds back the $196.1M non-cash offset of profit share against the Janssen advance (fair). The bull's "adjusted TTM FCF +$9M" omits two items. (a) "Prepayment to collaborator for collaboration assets" of **$46.6M** (9M-25: $30.3M), booked in *investing*. (b) Lease principal of $7.5M, booked in *financing*. **9M-26 FCF = -141.9 + 196.1 - 20.6 capex - 46.6 - 7.5 = -$20.5M.** That includes the $56M milestone, and is net of a $56M drawdown of the collaboration payable ($71.1M to $15.1M, note 12). | On a full cash basis Legend is roughly breakeven ex-milestone. It is not a cash compounder yet. The 2027 "cash conversion inflection" is worth about $50-100M/yr (the bull agrees), not a re-rating catalyst. |
| 1.5 | **Non-IFRS "Adjusted net income" excludes real costs** | ANI adds back D&A, including **right-of-use depreciation (i.e. lease cost of the manufacturing sites)** of $28.2M in 9M-26 vs $10.2M in 9M-25, plus SBC and FX. 9M-26 ANI is **$108.4M vs IFRS NI of $30.6M** (gap $77.8M, or 254% of NI). Q3-26 ANI ($55.6M) was close to NI only because SBC was negative. | The "adjusted profitability" headline (Stage-1 triage cited "Q2-26 adj. NI $63M", which matches the Q2 6-K) overstates economic earnings. |
| 1.6 | **SBC is a real, recurring cost** | FY25 SBC $64.6M (6.3% of revenue; XBRL `ExpenseFromSharebasedPaymentTransactionsWithEmployees`). Normalized run-rate is about $70M/yr (Q1-26 + Q2-26 = $36.6M). Key-management SBC was $15.5M in FY25 (XBRL). | Q3-26 SBC reversal will not recur. New-CEO grants (UNVERIFIED size) will add. |
| 1.7 | **Tax is a live risk** | 9M-26 ETR is **41%** ($21.2M on $51.8M pre-tax). Q2-26 was $22.3M on $55.5M, including a cumulative catch-up for the unsigned PRC advance pricing agreement (note 9: final outcome "may result in a tax liability that is materially different"). The 20-F also cites a 2024 "income tax reserve for an uncertain tax position related to the PRC". | The bull's 18-20% long-run tax rate is an assumption. I use 23%. |
| 1.8 | **Related-party revenue and costs (GenScript group)** | FY25 related-party sales/royalties were **$26.6M** (Zhenjiang ProBio $17.6M + Nanjing ProBio $9.0M; 20-F note 25). That is a 10% royalty on ProBio's sublicensing income: 2.6% of FY25 revenue and 32% of FY25 license & other revenue. It fell to $1.6M in 9M-26. Also: a GenScript master services agreement (plasmids, viral vectors, etc.), a Piscataway lease, a government-affairs services agreement, and an **RSU Scheme that permits awards to employees and directors of GenScript's other subsidiaries** (20-F Item 6). | FY25 revenue growth (+64%) was helped by a non-repeatable related-party line. Legend shareholders can bear equity costs for a 45% holder's staff. |
| 1.9 | **Receivables / DSO** | Trade receivables are $0 at Q3-26 ($13.1M at YE25). "Other collaboration receivables": $227.8M (YE25), $174.0M (Q1), $186.1M (Q2), $205.8M (Q3). Against quarterly collab revenue that is **~75 / 53 / 52 / 53 days**. The YE25-to-2026 improvement is mostly the non-cash netting against the Janssen advance ($57.3M Q1, $71.9M Q2, $66.9M Q3). | Not a red flag in itself. The DSO "improvement" is an artifact of debt netting. Watch whether receivables re-inflate once the advance is fully recouped in 2027. |
| 1.10 | **Inventory** | Collab inventories $39.8M vs $32.0M (+24%); WIP $1.1M to $7.4M. Reserve fell from $18.7M to $14.7M. CF shows reserve *credits* of $6.1M (Q1) and $4.1M (9M). Inventory days are stable at ~25. | Minor. Reserve releases slightly flatter 2026 COGS. No build-up. |
| 1.11 | **FX noise** | FY25 "Other expense" was -$164.8M, mostly unrealized FX remeasurement (20-F); 9M-26 -$8.9M. | Reported NI is volatile and not a clean valuation base. |
| 1.12 | **Capitalized R&D / intangibles** | No intangible assets on the Q3-26 balance sheet. R&D is expensed. | Clean. |

---

## 2. Dilution and capital-structure traps

| Item | Finding | Source |
|---|---|---|
| Shares, basic | 369,886,369 (2025-12-31) to **387,938,033** (2026-09-30): **+4.9% in nine months**. Offering 15.4M + options 0.73M + RSU vesting 1.93M. | Q3-26 6-K note 11 |
| **Equity raise at the top, then a guide-down** | 7.7M ADS at **$29.35** on 2026-06-17 (net $211.6M). That was 17% below the 06-15 close of $35.48, while the company held $834.6M of cash and time deposits (Q1-26 6-K) and described itself as approaching self-funding. Stated use: pipeline "including LB2501". Within five months the stock was at $17 after a CEO exit (2026-07-22) and the Q3 print. The prospectus warns that "significant additional capital may be needed in the future". | 424B5 acc. 0001193125-26-275977; yfinance closes |
| **Options: bull misstated** | Bull: 3.597M options, WAEP $11.769/ord, "mostly out of the money". **424B5: 3,311,676 options at 2026-03-31, WAEP $4.03/ord (= $8.06/ADS), so in-the-money** at P0 ($8.435/ord). Treasury-method net is about +1.7M ord. | 424B5 p. S-8/S-19 |
| **RSUs: bull used a stale count** | Bull: 6.544M (20-F, as of 2025-12-31). **424B5: 13,202,935 RSUs outstanding at 2026-03-31.** About 6.7M RSUs were granted in Q1-26 alone (1.8% of shares in one quarter). | 20-F Item 6; 424B5 |
| Unallocated pools | 3,804,644 (option scheme) + 5,064,664 (RSU plan) at 2026-03-31, **plus 19,100,000 new RSU-plan shares** registered on S-8 on 2026-10-07. Total ~28.0M ord = **7.2% of basic**. | 424B5; S-8 acc. 0001171843-26-006498 |
| **Fully diluted, re-derived** | Basic 387.94M + options ~2.6M (3.31M less 0.73M exercised) + RSUs ~11-13M (13.2M less vesting and CEO forfeitures; the 9/30 count is UNVERIFIED) = **~402-404M ord = ~201-202M ADS**. That is consistent with the Q3-26 IAS-33 diluted WASO of 400.3M. **Fully loaded with pools: ~430M ord = ~215M ADS (+11% vs basic).** | derived |
| Shelf / ATM | F-3ASR 333-278050 (effective 2024-03-19; 3-year life implies renewal around March 2027) and F-3 333-257625 (2021) are both still incorporated by reference in 2026 6-Ks. The base prospectus permits "at-the-market" sales. **No ATM sales agreement found** in the 20-F or the June-2026 424B5. | 424B5; 6-K 2026-10-15 |
| Debt | Janssen advance $44.1M (principal $12.6M + interest $31.5M; 7.49%; no maturity; recouped from profit share and milestones). Lease liabilities $123.3M. **No converts, warrants, preferreds, term loans or royalty financing.** The board can issue up to **1,000,000 blank-check preference shares** without a vote (20-F risk factor). | Q3-26 6-K note 10; 20-F |
| **Holder overhangs** | GenScript holds 174.5M ord (~45% post-offering; three of 11 board seats per the 424B5) and has *deconsolidated* Legend (HKEX/Nasdaq.com report), so a sale is now a pure capital-allocation decision for GenScript. **AquaPoint L.P. holds 30.27M ord (15.1M ADS) in official liquidation**; the joint official liquidators hold dispositive power (20-F Item 7A). That is about **16.6% of the 91.0M-ADS float** (yfinance `floatShares`), a forced seller. FMR (24.2M ADS) cut its position 16.8% in Q3-26 (yfinance institutional holders, as of 2026-09-30). | 20-F; 424B5; yfinance 2026-12-09 |
| Short interest | **12.84M ADS short = 15.7% of float, 5.1 days to cover** (as of 2026-11-13; prior month 13.90M) | yfinance `info` 2026-12-09 |
| Insider signal (balanced) | New CEO Ingrid Zhang bought 20,000 ADS at $16.11 (2026-11-17); director Salovey bought 20,000 at $17.50-18.54 (2026-11-13). Earlier, directors and executives sold at $18.53-28.88 (Jun-Sep 2026). | yfinance `insider_transactions` (Form 4 feed) |

**Dilution conclusion.** The bull's 2.0%/yr dilution is too low. The 3-year issued-share CAGR is already 2.2-2.4%/yr. The RSU grant rate doubled in Q1-26. A new 19.1M-share pool was just registered. The company issued equity in 2026 despite "self-funding" messaging. I use **2.5%/yr**. There is no convertible or warrant wall. The real capital-structure trap is **supply**: ~45% held by a parent that has deconsolidated and ~17% of the float in a court-ordered liquidation. Any rally meets a natural seller.

---

## 3. Competitive and margin-compression risk

**3.1 Growth is decelerating every quarter, and the US has stalled.**
- NTS YoY: +62% (Q1-26), +50% (Q2-26), +36% (Q3-26) (company PRs).
- From 6-K note 3, US collaboration revenue (= 50% of US NTS): Q1-25 $159.0M, Q2-25 $179.2M, Q3-25 $197.8M, Q4-25 $210.1M, Q1-26 $216.4M, Q2-26 $236.0M, **Q3-26 $236.1M**.
  - Sequential growth: +12.7%, +10.4%, +6.2%, +3.0%, +9.1%, **+0.04%**.
  - US YoY: +36% (Q1-26), +32% (Q2), +19% (Q3). If Q4-26 is flat with Q3, US YoY falls to about +12%.
- An analyst on the Q3 call noted US sales were flat sequentially, and management did not dispute it.
- Management guided 2027 to "double-digit growth" and said "the current net trade sales consensus for 2027 would be at the higher end of the scenarios". The reasons given were OUS launch delays, slower earlier-line US share gains, and "faster uptake of bispecifics" (CFO Santos / Alan Bash, Mitrade transcript 2026-11-11; secondary source).
- yfinance FY27 Legend revenue consensus is $1,679M (+17.6%). The FY27 EPS trend fell from $0.884 (90 days ago) to $0.303 (fetched 2026-12-09).

**3.2 The partner is a competitor.**
- J&J owns 100% of **Tecvayli + Darzalex Faspro**, FDA-approved for RRMM after ≥1 prior line on 2026-03-05 (FDA notice, per bull; FDA URL cited there). It also owns 100% of Talvey and Darzalex, but only 50% of Carvykti.
- Management itself blamed "strong uptake of the bispecifics in earlier lines" and "TECVAYLI's approval earlier this year" (Q3 call).
- J&J books Carvykti sales, runs ex-China commercialization, and **may terminate the Janssen Agreement without cause, in its entirety or region-by-region, on 180 days' notice** (20-F Item 4/10).
- J&J also controls whether LB2501 (in-vivo) is shared: "subject to the collaboration agreement" (Q3 call; secondary).

**3.3 A funded second BCMA CAR-T arrives in 15 days.**
- Gilead closed its $7.8B Arcellx acquisition on 2026-04-28. Terms: $115/share plus a $5 CVR payable on **≥$6.0B cumulative anito-cel net sales from launch through YE2029** (Gilead PRs 2026-02-23 and 2026-04-28; confirmed via WebSearch 2026-12-09).
- The anito-cel PDUFA is **2026-12-23** (AJMC 2026-07-09; PDUFA trackers). Gilead's own CVR hurdle shows it underwrites a multi-billion BCMA CAR-T in the same slots.
- Cross-trial safety (not head-to-head): anito-cel iMMagine-1 reported **zero delayed neurotoxicity / parkinsonism** at ~16 months of follow-up. Carvykti carries parkinsonism and cranial-nerve-palsy warnings (BioSpace; Myeloma.org).
- Kite's existing CAR-T network (Yescarta/Tecartus) gives Gilead immediate site coverage.
- iMMagine-3 (2L+, ~450 patients) is running.

**3.4 More cell-therapy and modality competition inside the 5-year window.**
- **BMS arlo-cel** (GPRC5D CAR-T): the registrational QUINTESSENTIAL trial met its ORR primary endpoint (BMS PR / OncLive, 2026-09-08). A phase 3 in 1-3 prior lines reads out ~2028.
- **In-vivo BCMA CAR-T** (no apheresis, no lymphodepletion, potentially off-the-shelf economics):
  - ESO-T01 (EsoBiotec / AstraZeneca; Nature Medicine phase 1, 2026)
  - KLN-1010 (Kelonia; 100% ORR / MRD-negative at 1 month, n=18, EHA 2026; TargetedOnc 2026-06-11)
  - TPST-4903 (Tempest; OncLive 2026-12-01)
- These are small, early datasets. A registrational in-vivo program inside the window would compress the *value* of an autologous ex-vivo franchise well before it hits revenue.

**3.5 Precedent: the first BCMA CAR-T was displaced within ~2 years, and its 50% partner was bought out for scraps.**
- BMS/2seventy's Abecma sales fell **14% in 2024 to ~$402-406M** as Carvykti took share, especially after Carvykti's 2L label (Fierce Pharma / BioPharma Dive, citing BMS annual report).
- BMS then bought its 50/50 US partner 2seventy bio for **$5/share ($286M equity, ~$102M net of cash)** in March 2025 (MedCity News, pharmaphorum).
- BMS/2seventy also scrapped Abecma's frontline trial citing enrollment challenges (Fierce Pharma headline; date UNVERIFIED).
- Legend is now in 2seventy's former seat: a 50% partner of a product facing a better-tolerated challenger backed by a mega-cap.

**3.6 Margin compression mechanics.**
- (a) Fixed manufacturing capacity is built for **up to 10,000 patients/yr** (FY25 PR via bull; 15,000 treated cumulatively), so share loss de-levers COGS.
- (b) Ex-US is the growth engine (ex-US collab revenue $117.1M, +83% YoY in Q3-26, note 3). EU pricing is structurally lower (UNVERIFIED magnitude), so mix shift caps GM.
- (c) R&D is falling now only because "patient dosing phases of major trials substantially concluded" (Q3 MD&A). In-vivo programs "moving into Phase I and later studies" will push it back up (Q3 call).
- (d) Customer concentration is about 98% Janssen.
- Pull-forward: the 2L label (April 2024, per the Q3 MD&A) and the capacity unlock drove a 2024-26 surge. The current deceleration looks like digestion of that step-change, not a temporary blip.

---

## 4. Pre-mortem (written 2031-12-09): "LEGN fell 75%, from $16.87 to ~$4.20"

1. **2027: the "double-digit" year delivered +9%.**
   - Anito-cel was approved on 2026-12-23 with no delayed-neurotoxicity boxed language. Kite's treatment centres switched a large share of 4L+ and then 2L-3L community-referred patients within four quarters. The "cleaner, outpatient-friendly" pitch won the referral argument that NCCN's "CAR-T preferred" language had opened.
   - US Carvykti NTS, flat at ~$472M/qtr since Q2-26, declined in H2-27.
   - Ex-US growth (+86% in Q3-26) halved as EU launches matured at lower prices.
   - Q1-27 was the first quarter of US YoY decline, and the stock broke $12.
2. **J&J optimized for J&J.**
   - With Tecvayli+Darzalex approved at first relapse (2026-03-05) and 100% of the economics, J&J's myeloma field force led with the bispecific regimen in community 2L.
   - Carvykti became a referral-centre product. J&J stopped pushing capacity (the Raritan 10,000-patient site ran at roughly half utilization), so Legend's 50% share of fixed COGS ate the margin. Collaboration GM slid from 58% to 52%.
3. **CARTITUDE-5 was late and not decisive.**
   - The event-driven readout slipped to 2028. PFS was positive, but OS was immature and frontline adoption was slow (the Abecma frontline program had already failed to enroll).
   - The FDA's label debate over secondary T-cell malignancies and late deaths in an older, transplant-ineligible population took 18 months.
   - By the time frontline revenue arrived (2030), the first in-vivo BCMA programs had entered registrational trials. Investors capitalized Carvykti as a declining asset with composition-of-matter protection only to 2036-37 ("if issued", 20-F).
4. **The balance sheet was spent, not returned.**
   - Legend "invested in programs that strengthen leadership in cell therapy" (Q3-26 call): in-vivo LB2501/LB2505 R&D rose to ~$450M/yr.
   - J&J opted into LB2501 under the existing collaboration, capping the platform's upside at 50%.
   - The PRC APA closed with a back-tax assessment.
   - Net cash peaked at ~$1.1B in 2028, then fell. A 2029 follow-on at ~$9/ADS (the S-8 pool and shelf were in place) diluted holders a further 8%.
5. **Supply never stopped.**
   - AquaPoint's liquidators sold 15.1M ADS into every rally in 2027-28.
   - GenScript, having deconsolidated Legend, sold blocks to fund its own businesses.
   - The 15.7% short base pressed on each guidance cut.
6. **The end-game was 2seventy's.**
   - In 2031 J&J offered to buy the other half of Carvykti at a modest premium to a depressed price. The BMS/2seventy template was $5/share.
   - Legend traded near cash at ~0.5x EV/Sales on ~$1.2B of declining collaboration revenue: about $4.20/ADS, a ~$0.95B market cap on ~225M ADS.

**Root cause in one line:** a 50%-economics, single-asset, partner-controlled franchise peaked at about $3-3.5B NTS, not $5B+. The cheap 1.8x EV/Sales multiple in 2026 was not a mispricing. It was the market correctly discounting a decelerating asset whose partner owned a competing regimen.

---

## 5. Bull math audit

### 5.1 Errors and aggressive assumptions

| # | Bull assumption | Problem | Corrected |
|---|---|---|---|
| 1 | P0 $16.84 (18:03 UTC) | Fine; refreshed | **$16.87** (IBKR 19:18:16 UTC). Effect negligible. |
| 2 | Options: 3.597M at WAEP $11.769/ord, "mostly out of the money" | **Wrong.** The 424B5 shows 3,311,676 options at WAEP **$4.03/ord**, in the money | +~1.7M ord TSM shares. Small, but shows the dilution section was not sourced from the latest filing. |
| 3 | RSUs 6.544M | **Stale** (YE25). 13,202,935 at 2026-03-31 (424B5). | RSU overhang ~2x the bull's figure; new 19.1M-share pool. |
| 4 | Dilution 2.0%/yr (base), 1.5% (bull) | Too low given 2026 issuance, the doubled RSU grants, the new pool, and a demonstrated willingness to raise equity | **2.5%/yr** (base) |
| 5 | Collaboration GM 60-61% (base), 63-65% (bull) | GM has been flat at 57-58% for 5 quarters while collab revenue grew 61%. Management guides Q4-26 to "high-50s". | **59% (FY27-29), 60% (FY30-31)** |
| 6 | Tax 20% (base), 18% (bull) | 9M-26 ETR 41%. PRC APA unsigned; 2024 PRC uncertain-tax reserve | **23%** |
| 7 | NTS growth +15/+12/+10/+7/+5% to $4.29B FY31 | FY27 +15% sits at the upper half of a "double-digit" guide whose consensus (~+20%) management calls the "higher end". The US was flat QoQ in Q3-26. The base also ignores the anito-cel launch (2027), arlo-cel (2027-28), Tec+Dara 2L (2026), and in-vivo (2029+). | **+13/+10/+7/+4/+2% to $3.81B FY31** (still above TTM $2.52B, and below mgmt's "$5B+" peak, which is promotional) |
| 8 | Opex $0.79-0.86B | Q3-26 ex-credit run-rate is ~$756M/yr. In-vivo spend rising; S&D scales with revenue | **$0.78 / 0.80 / 0.83 / 0.85 / 0.88B** |
| 9 | Exit 12x EV/EBIT at FY31 (base); 20x + $3-5B pipeline (bull) | At FY31 only ~5-6 years of composition-of-matter life remain (2036-37, *if issued*). The asset is single, 50%, partner-controlled, with in-vivo substitution risk. The closest analog, INCY (Jakafi LOE), trades at 9.8x EV/EBITDA (bull's own peer table). The bull's $5B in-vivo value ignores that **LB2501 is subject to the J&J collaboration**. | **10x** (base); **16x + $2B pipeline** (corrected bull) |
| 10 | x1.4 for "verified profitability inflection" | Underlying TTM OI is **-$44.9M** ex the $56M milestone and $24M SBC credit. Underlying Q3-26 margin ~6% | Drop to x1.0. Keep only a volatility uplift (x1.2). |
| 11 | x1.3 take-out optionality | P5_touch counts only take-outs **≥$84.35/ADS (≥~$17B equity)**, more than 2x Gilead/Arcellx's $7.8B. Precedent: BMS bought its weak 50% CAR-T partner for $5/share. A normal 50-100% premium on P0 gives $25-34, not $84. | **x1.05** |
| 12 | x1.3 for binary catalysts (CARTITUDE-5, ASH in-vivo) | Double counts the bull scenario, which *is* CARTITUDE-5 success. ASH LB2501 is a CD19/CD20 lymphoma program, 50% J&J-exposed. | x1.2 (kept for sentiment and short-squeeze spikes only) |
| 13 | "Adjusted TTM FCF ≈ +$9M" | Excludes $46.6M of collaboration-asset prepayments (investing) and lease principal (financing) | 9M-26 FCF ≈ **-$20.5M** after debt-offset addback, incl. the $56M milestone |
| 14 | Scenario weights Bear 35 / Base 58 / Bull 7 | Base overweighted given decelerating US data and a funded competitor launching in 15 days | **Bear 40 / Base 54 / Bull 6** |

### 5.2 Corrected base bridge (model: `/tmp/claude-0/s/834364320345/scratchpad/LEGN/bear/bear_model.py`)

Common inputs (cited): start net cash $808M; 200.15M diluted ADS (Q3-26 IAS-33); FY26E NTS $2.70B (Q1-Q3 $1,964M + ~$735M Q4E); Legend share 49.75%; other license revenue $40M/yr; interest 3%; FCF = 85% of NI.

| Step (Year-5 = FY2031) | Price / multiple of P0 |
|---|---|
| Bull base as published | $35.10 / 2.08x |
| Bull base replicated in my model | $35.76 / 2.12x |
| + tax 23% | $35.54 / 2.11x |
| + dilution 2.5%/yr (226.5M ADS) | $34.68 / 2.06x |
| + exit 10x EV/EBIT | $30.42 / 1.80x |
| + NTS growth 13/10/7/4/2% (FY31 NTS $3.81B) | $22.75 / 1.35x |
| **+ GM 59-60%, opex $0.78-0.88B: CORRECTED BASE** | **$20.76 / 1.23x** |

Corrected base detail:
- **FY29 (Y3):** NTS $3.59B, revenue $1.83B, EBIT $0.26B (14.3%), net cash $1.30B, 215.5M ADS: **$18.20 = 1.08x**.
- **FY31 (Y5):** NTS $3.81B, revenue $1.94B, EBIT $0.30B (15.2%), net cash $1.75B, 226.5M ADS: **$20.76 = 1.23x**.

**Corrected bull** (CARTITUDE-5 positive in 2027, frontline label 2028; NTS $5.0B FY29 / $6.2B FY31; GM 63-64%; opex rising to $1.03B; tax 21%; 2%/yr dilution; 16x EBIT + $2B pipeline):
- FY29: $67.75 = **4.0x**
- FY31: $94.35 = **5.6x**

Even a genuinely good outcome touches 5x only late in the window. The bull's own 9.3x needs NTS of $7B (40% above management's peak) and 20x EBIT plus $5B of pipeline value.

**What 5x requires:** ~$17.9B equity on ~212M ADS. With ~$1.5B net cash, EBIT must be **$0.82B at 20x, $1.02B at 16x, or $1.37B at 12x**. That compares with underlying TTM EBIT of about -$45M and a corrected-base FY29 EBIT of $0.26B.

Expected Year-5 multiple (corrected weights): 0.40 x 0.71 (bull's bear, accepted) + 0.54 x 1.23 + 0.06 x 5.6 = **1.28x**.

---

## 6. Verdict: **KILL** (for the 5-10x mandate)

- **Distance from the bar.** P5_touch is ~3%, against a CIO bar of >50%. The corrected base case returns 1.2x in five years. Only a ~6%-probability bull path reaches 5x, and only late.
- **What the bull concedes.** The bull itself concedes FAIL by ~8x. The red-team shows that even that 6.5% was inflated by:
  - a profitability "inflection" that is one-off driven (underlying TTM OI -$44.9M);
  - an over-credited take-out (only bids ≥$84/ADS count);
  - double-counted catalysts;
  - a stale, understated dilution base (RSUs 13.2M, not 6.5M; options in the money; a new 19.1M pool);
  - GM and tax assumptions not supported by the 6-K data.
- **Structural ceiling.** 50% economics, a partner that owns competing 100% regimens and can terminate on 180 days' notice, a funded challenger (anito-cel PDUFA 2026-12-23), and a stalled US business (Q3-26 US collaboration revenue +0.04% QoQ).
- **Supply.** ~45% GenScript (deconsolidated) and a court-ordered seller (AquaPoint, ~17% of float).
- **Not Watchlist Only.** Even a clean CARTITUDE-5 win maps to ~4x by FY29 and ~5.6x by FY31 under generous multiples. This is a 1-2x value or event idea at best, not a 5-10x candidate. The pipeline should keep searching.

---

## 7. Three falsifiable kill criteria (next 2-4 quarters)

These would prove even the bull's *base* case dead, so the 5x path would be closed outright.

| # | KPI (measurable from SEC filings) | Threshold | Window |
|---|---|---|---|
| K1 | **US collaboration revenue** (6-K note 3, "Collaboration revenue: United States of America"; = 50% of US NTS) | **≤ $245M in both Q4-26 and Q1-27** (vs $236.1M in Q3-26), i.e. US NTS growth below ~4% over two quarters. Confirms the US plateau and kills any $5B-by-2029 path. | Q4-26 (20-F/6-K ~Mar-2027) and Q1-27 (6-K ~May-2027) |
| K2 | **Carvykti net trade sales, H1-2027** (company 6-K PRs) | **< $1.40B**, i.e. < +11.6% YoY vs H1-26 ($597M + $657M = $1,254M). That is below even management's "double-digit" guide and below the bull's base (+15%). | Q1-27 + Q2-27 releases (by ~Aug-2027) |
| K3 | **CARTITUDE-5 topline** (J&J/Legend PR or 6-K) | **No announcement that the PFS primary endpoint was met by 2027-12-31** (management: "soonest ... in 2027"). Without it there is no frontline label before 2029, and no bull path. | through Q4-27 |

Secondary watch item (not a kill trigger by itself): collaboration GM below 56% in two of the next four quarters, or anito-cel approved without delayed-neurotoxicity boxed language on 2026-12-23.

---

## 8. Adjusted probabilities

### Outside-view anchor
From `05_calibration/base_rates.json` (survivor-biased, so biased upward), the $150M-$5B bucket gives:
- P(touch ≥5x in 60 months) = 2.8-7.9% (typical ~6%)
- P(touch ≥10x) = 0.5-2.4%
- P(terminal ≥5x) = 0.9-5.9%

Size cross-check: I derived the **$1-5B sub-bucket** as (150M-5B minus 150M-1B). It gives touch ≥5x of 1.8-5.6% (median ~3.4%), touch ≥10x of 0-1.6%, and terminal ≥5x of 0.5-4.0%. This sub-bucket is biased *down*, because names that 5x'd from $1-5B are now above the $10B universe cap and drop out. So it is used only as a directional flag, not as the anchor.

### P5_touch adjustment chain

| Step | Factor | Running value | Name-specific evidence |
|---|---|---|---|
| Anchor | | **6.0%** | base_rates.json, typical $150M-5B |
| Volatility | x1.2 | 7.2% | Realized vol 58% (3y) / 57% (5y) per yfinance; IBKR 30-day HV 85%; Jan-2029 option IV 77-84%. Touch odds are mechanically above a typical small/mid cap. |
| Fundamental ceiling | x0.5 | 3.6% | 5x = $84.35, above the ATH ($76.50). Requires $0.8-1.4B EBIT vs underlying TTM -$45M. The corrected bull (NTS $5B FY29 / $6.2B FY31) gives only 4.0x / 5.6x. US flat QoQ. 2027 consensus is at the "higher end" of management's scenarios. LEGN's best-ever 5-year forward multiple is 3.11x. |
| Competition | x0.8 | 2.9% | Anito-cel PDUFA 2026-12-23 with a Gilead $6B CVR hurdle. Partner-owned Tec+Dara 2L (2026-03-05). Arlo-cel pivotal positive (2026-09). In-vivo BCMA programs. The Abecma displacement precedent. |
| Governance / supply | x0.85 | 2.45% | GenScript ~45% (deconsolidated). AquaPoint liquidation ~17% of float. Two CEO changes in 2026. June raise at $29.35 before the guide-down. RSUs doubled; +19.1M S-8 pool. |
| Spike catalysts | x1.2 | 2.9% | CARTITUDE-5 readout (soonest 2027) can produce a sentiment spike before fundamentals. Short interest is 15.7% of float (squeeze convexity). New CEO and director open-market buys (Nov-2026). |
| Take-out ≥5x | x1.05 | **3.1%** | Only bids ≥$84/ADS (≥~$17B) count, more than 2x Arcellx. The partner-buyout precedent is at depressed prices (2seventy $5/share). |

**P5_touch = 0.030.**

**Scenario consistency check.** Weights are Bear 0.40 / Base 0.54 / Bull 0.06.
- Bull: 0.06 x P(touch | bull) ≈ 0.45 = 0.027
- Base: 0.54 x ≈ 0.005 = 0.003
- Bear: ≈ 0
- Total ≈ **0.030** ✓

**P5_terminal = 0.015.** Only the bull path is ≥5x at Year 5 (central 5.6x on FY31 EBIT at 16x). Its probability of still being ≥5x on 2031-12-09 is about 0.25, given forward-pricing, multiple and timing dispersion. 0.06 x 0.25 = 0.015. This is ≤ P(bull) = 0.06 ✓ and ≤ P5_touch ✓.

**P10_touch = 0.004.** 10x needs ~$36B equity (~$170/ADS). The bull's own maximal case is 9.3x; the corrected bull is 5.6x. A take-out at ≥$170/ADS (~$34B) is implausible. The 1-5B base rate is 0-1.6%, and the pure-GBM upper bound is 3-6%, which ignores the value ceiling. Chain: 0.06 (bull) x ~0.05 (tail beyond the corrected bull: NTS ≥$8B and 20x+) ≈ 0.003, plus ~0.001 for a speculative spike = **0.004** ≤ P5_touch ✓.

**Volatility-only cross-check (upper bound, not used).** A GBM touch model with σ 58% and μ 8% gives P5_touch 13.6%, P5_terminal 5.7%, P10_touch 4.0%. With σ 80% and μ 4%: 15.7% / 4.6% / 6.0%. These ignore the fundamental value ceiling, which the bridge in section 5 shows binds hard.

| Probability | Bull dossier | **Red-team** |
|---|---|---|
| P5_touch | 0.065 | **0.030** |
| P5_terminal | 0.04 | **0.015** |
| P10_touch | 0.015 | **0.004** |

---

## 9. Data gaps / UNVERIFIED

- **Call transcript.** All Q3-call quotes come from a secondary reproduction (Mitrade / Motley Fool, 2026-11-11): the $24M SBC credit, "double-digit 2027", "higher end", the "$5B+" peak, "soonest 2027", and the J&J LB2501 statement.
- **J&J brand data.** J&J's Q3-26 Carvykti, Tecvayli and Talvey dollar sales were not found. The anito-cel label and safety language at approval are unknown until 2026-12-23.
- **Share counts.** The RSU count at 2026-09-30 is not disclosed (estimated at 11-13M). New-CEO grant size is UNVERIFIED.
- **Competitors.** EU pricing levels, in-vivo competitor registrational timelines, and the Abecma frontline-trial cancellation date are UNVERIFIED.
- **Ownership.** GenScript's post-June-2026 exact stake (~45.1% per the 424B5) and any 2026 sale intent are UNVERIFIED.

## 10. Sources

- IBKR connector, 2026-12-09:
  - `get_price_snapshot` conid 425569443 (last $16.87, ts 19:18:16 UTC)
  - `get_option_parameters`
  - `get_option_data` (Jan-19-2029 chain)
  - option snapshots (mid-IV 0.77-0.84)
- SEC filings:
  - 6-K Q3-26 `legn-20260930.htm` + Ex. 99.1 `a991earningsreleaseq32026.htm`, acc. 0001801198-26-000026 (2026-11-10)
  - 6-K Q2-26 acc. 0001801198-26-000022 (2026-08-11)
  - 6-K Q1-26 acc. 0001801198-26-000014 (2026-05-12)
  - 20-F FY25 acc. 0001801198-26-000008 (2026-03-10): revenue/geography, related parties note 25, Janssen terms (180-day termination; milestones $125M manufacturing / $210M NTS / $600M development-regulatory), AquaPoint, RSU Scheme, auditor (EY, PCAOB 42), CoM patents 2036-37
  - 424B5 acc. 0001193125-26-275977 (2026-06-18): options 3,311,676 at $4.03, RSUs 13,202,935, pools, lock-up, GenScript 45.1%
  - S-8 acc. 0001171843-26-006498 (2026-10-07): 19,100,000 shares
  - 6-K 2026-10-13 acc. 0001171843-26-006593: NTS not independently verified
  - 6-K 2026-10-15 acc. 0001171843-26-006646: LB2501 IND; F-3 file numbers
  - SEC submissions JSON and XBRL companyfacts CIK0001801198 (fetched 2026-12-09)
- yfinance 1.8 (fetched 2026-12-09): price history (ATH $76.50 on 2023-07-28; realized vol; Q3-print reaction), `info` (short interest, float), `revenue_estimate`, `eps_trend`, `insider_transactions`, `institutional_holders`.
- Mitrade Q3-26 transcript: https://www.mitrade.com/insights/news/live-news/article-8-2246970-20261111
- Gilead/Arcellx deal and CVR:
  - https://www.gilead.com/news/news-details/2026/gilead-sciences-to-acquire-arcellx-to-maximize-long-term-potential-of-anito-cel
  - https://www.gilead.com/news/news-details/2026/gilead-sciences-completes-acquisition-of-arcellx-ahead-of-potential-commercial-launch-of-anito-cel
- Anito-cel PDUFA: https://www.ajmc.com/view/upcoming-2026-fda-decisions-could-expand-treatment-options-across-oncology-and-hepatitis-b
- Anito-cel safety: https://www.biospace.com/drug-development/gilead-arcellxs-anito-cels-differentiated-safety-profile-challenges-j-j-legends-carvykti
- Arlo-cel: https://www.onclive.com/view/arlo-cel-meets-orr-end-point-in-bcma-pretreated-quadruple-class-exposed-r-r-myeloma
- In-vivo BCMA:
  - https://www.targetedonc.com/view/kln-1010-in-vivo-car-achieves-100-mrd-negativity-in-r-r-myeloma
  - https://ascopost.com/articles/2026/02-february/early-findings-from-first-human-study-of-in-vivo-car-t-in-myeloma/
  - https://www.onclive.com/view/in-vivo-bcma-gprc5d-car-t-cell-therapy-elicits-responses-in-heavily-pretreated-r-r-myeloma
- Abecma / 2seventy precedent:
  - https://www.biopharmadive.com/news/2seventy-bio-bristol-myers-deal-abecma-bluebird/742142/
  - https://pharmaphorum.com/news/bms-absorbs-car-t-partner-2seventy-bio-286m
  - https://www.fiercepharma.com/pharma/bristol-myers-2seventy-scrap-abecma-first-line-myeloma-trial-citing-enrollment-challenges
- GenScript deconsolidation: https://www.nasdaq.com/articles/genscript-biotech-announces-deconsolidation-legend-biotech
- Outside-view anchor: `/home/user/git_day_2/10x_research_run/05_calibration/base_rates.json` (1-5B sub-bucket derived by subtraction)
- Stage-1 inputs reviewed: 01_screen/shortlist.json (LEGN), data/shortlist_enriched/LEGN.json, LEGN_press_release_scan.json (empty), data/triage/web_notes.json, screen_report.md sections 4-5.
