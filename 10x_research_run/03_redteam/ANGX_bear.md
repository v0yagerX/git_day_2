# ANGX (Angel Studios, Inc.): Stage-3 Short-Seller Red-Team

**Mandate:** destroy the bull thesis in `02_dossiers/ANGX_bull.md`. Every number below was re-pulled in this task from primary sources (SEC EDGAR 10-Q/10-K/8-K/S-4A, SEC XBRL companyfacts, IBKR, yfinance, web), unless it is marked UNVERIFIED. Scratch model: `/tmp/claude-0/s/834364320345/scratchpad/ANGX/bear/bear_model.py`.

| Field | Value |
|---|---|
| **P0** | **$4.42.** IBKR `get_price_snapshot` conid 812853295 (SMART), status **REALTIME**, last ts 1796843909 = **2026-12-09 19:18:29 UTC**. Bid/ask $4.42/$4.43; prior close $4.40; volume 1.36M; 52-week high/low $5.75/$2.045. Cross-check: yfinance `currentPrice` $4.415 (2026-12-09). The bull used $4.50 (18:49 UTC), so every bull multiple is overstated by ~1.8% vs this P0. |
| 5x / 10x price | **$22.10 / $44.20.** At $22.10 every option is in the money. Treasury-stock-method (TSM) shares are 226.9M, or 233.3M including the pending Homestead and HB LLC stock (derivation in Section 2). That means **~$5.0-5.2B of equity at 5x and ~$10.1B+ at 10x.** The all-time-high close is $16.00 on 2025-09-15 (yfinance, a post-de-SPAC low-float spike). |
| Vol context | IBKR implied vol 70.5% annualized; 30-day historical vol 83.8%. Realized vol since listing 108% (yfinance daily closes). 90-day average dollar volume $8.7M (IBKR). |
| **Verdict** | **KILL** for the 5-10x mandate. **P5_touch 4.0%, P5_terminal 1.3%, P10_touch 0.7%.** Corrected base-case Y5 multiple **0.93x** (bull: 1.94x). |

---

## 1. Accounting and quality of earnings

Sources:
- 10-Q Q3-26: accn 0001865200-26-000100, filed 2026-11-10.
- FY25 10-K: accn 0001865200-26-000020, filed 2026-03-12.
- SEC XBRL companyfacts, CIK 1865200, fetched 2026-12-09.

**Verified quarterly trajectory ($M; SEC XBRL, re-pulled):**

| Quarter | Revenue | Gross margin | S&M % rev | Op. income | AR | DSO (days) | Deferred rev. |
|---|---|---|---|---|---|---|---|
| Q3-25 | 76.5 | 55.1% | 84.5% | -38.0 | 24.7 | 29 | 50.7 |
| Q4-25 (FY25 less 9M-25) | 109.9 | 60.2% | n/a | -71.2 | 51.1 | 42 | 66.5 |
| Q1-26 | 115.1 | 61.8% | **49.2%** | -2.7 | 30.8 | 24 | 74.7 |
| Q2-26 | 111.7 | 53.7% | **54.7%** | -18.5 | 30.4 | 25 | 82.5 |
| Q3-26 | 159.0 | 62.9% | **57.9%** | -10.3 | 38.5 | 22 | 98.5 |

**Findings, ranked by severity:**

1. **Operating cash flow is a working-capital artifact.**
   - 9M-26 OCF was +$29.1M (10-Q cash-flow statement). Working-capital changes contributed **+$42.2M** of it:
     - deferred revenue +$32.0M
     - **accrued licensing royalties +$29.4M** (cash owed to filmmakers and not yet paid)
     - AR +$12.6M (unwind of the Q4-25 *David* receivable)
     - offsets: royalty advances -$10.6M, AP/accrued -$12.3M, licensing receivables -$4.0M, other items -$4.8M
   - **OCF ex-working-capital = -$13.1M.** Subtracting capitalized software ($8.7M) and PP&E ($0.65M) gives **FCF ex-working-capital = -$22.5M for 9M-26.**
   - Accrued royalties owed to filmmakers rose from $35.7M to **$65.1M** in nine months (current $49.8M + long-term $15.3M; 10-Q balance sheet). That stretch reverses when the films' payment cycles come due.
   - FY25 OCF was **-$83.3M** (XBRL).
2. **Adjusted EBITDA flatters GAAP.**
   - 9M-26 adjusted EBITDA was -$10.9M vs a GAAP operating loss of -$31.5M and a GAAP net loss of -$42.7M (10-Q MD&A reconciliation).
   - The add-backs are D&A $9.1M (including amortization of capitalized software), SBC $11.3M (2.9% of revenue, +45% YoY), digital-asset losses, and a $1.03M "misc. gain on acquisition".
   - That gain is a remeasurement of Angel's prior stake in TTS, a related party.
3. **Software capitalization increased by an elective early adoption.**
   - Angel early-adopted **ASU 2025-06 (mandatory only from 2028)** retrospectively to 1/1/2025. The 10-Q says this "required the capitalization of software costs not previously capitalized", and it cut the accumulated deficit by **$12.9M** (10-Q Note 1).
   - In 9M-26, **$8.7M of development spend was capitalized vs $12.8M of R&D expensed: 40.6% capitalized.** Capitalized software net is $15.4M.
   - Those costs never touch adjusted EBITDA.
4. **Growing capitalized and contingent royalty items.**
   - **Royalty advances** (an asset): $24.4M, up from $13.8M at 12/31/25 (+77%; XBRL AdvanceRoyaltiesCurrent).
   - **Deferred guarantee cost:** an $8.9M asset booked against an equal "Angel Backstop" guarantee liability. It has no P&L impact "as long as full recovery is projected".
   - **Third-party loan backstops:** maximum $23.7M, plus **a new $4.3M backstop (Rode to Ruin) after quarter-end** (10-Q Note 9).
   - **Minimum royalty guarantees: $51.4M unrecognized, $41.7M of it in 2028.** The 10-Q says a shortfall is "reasonably possible", and the company is "unable to reasonably estimate the amount".
5. **Revenue-recognition judgment areas.**
   - **Guild revenue includes complimentary-ticket allocations.** Premium-tier fees are partly allocated to "complimentary theatrical tickets… recognized as tickets are redeemed" in release periods, so Guild revenue per member rises in hit quarters. Derived Guild revenue per average member was **~$13.89/mo in Q3-26 (Young Washington) vs ~$12.52/mo in Q2-26.**
   - **The ticket spend recycles into Angel's own box office.** Angel paid $5.8M for free Premium tickets in Q3 (Guild cost of revenue), and Angel then earns its distributor share of those tickets as theatrical revenue. Size of the gross-up: UNVERIFIED (exhibitor split not disclosed).
   - **Content licensing is partly estimated.** It includes "amounts due and not yet reported… based on estimates" and multi-year fixed fees recognized upfront. Long-term licensing receivables rose to $7.0M from $2.6M.
6. **Related-party roll-ups created goodwill out of Angel's own suppliers.**
   - **TTS (Tuttle Twins)** closed 2026-08-20: 4,200,695 shares + $6.2M cash; acquisition value $30.2M; **goodwill $16.2M.** As of 2026-08-07, **related parties owned 41.2% of TTS units** (S-4/A accn 0001104659-26-096126).
   - **TCP (Wingfeather)** closed 2026-09-17: 5,232,230 shares; acquisition value $27.5M; **goodwill $15.3M.**
   - The 10-Q states that **"substantially all of the acquired businesses' revenue was derived from the Company"**. Angel bought two entities whose revenue was its own royalty payments.
   - **Acquired content is amortized slowly:** the content library was booked at fair value ($24.2M in the film group) and is amortized by watch-time over up to 10 years. **Only $0.13M** of film-group amortization was booked in Q3.
7. **Insider-owned lender at a very high effective rate.**
   - Angel P&A LLC is "wholly owned by one or more of the Company's directors, officers, and stockholders". It earns **10-15% per draw on draws that mature in 80-120 days** (10-Q Note 8). That implies a ~30-55% annualized rate (derived).
   - Its balance fell from $53.5M to $10.5M, and the remaining notes mature Oct-Dec 2026.
   - The convertible holder (controlled by director S. Sarowitz) earns a ~30.9% effective rate (10-Q Note 5).
8. **SBC appears understated by the option model.**
   - FY25 option grants were valued at **49-50% expected volatility** (10-K option note).
   - Realized volatility since listing is 108% and IBKR implied vol is 70.5%, so option fair value, and therefore SBC, is likely understated.
9. **Auditor and controls.**
   - Auditor: **Tanner LLP (Lehi, Utah), Angel's auditor since 2016.** The FY25 opinion reported **no critical audit matters**, despite guarantees, royalty minimums, revenue allocation and content accounting.
   - The post-SPAC change from BDO (Southport's auditor) to Tanner was routine (8-K Item 4.01, 2025-09-15). Southport itself had disclosed material weaknesses.
   - Angel **loses emerging-growth-company status and faces its first SOX 404(b) auditor attestation with the FY26 10-K** (10-Q Item 4).
   - No material weakness or going-concern doubt is currently disclosed. The FY25 10-K contains no "material weakness" text.
10. **Bitcoin treasury.**
    - 304.1 BTC carried at $25.4M on 9/30/26 is worth **~$15.1M** at $49,659 (yfinance BTC-USD, 2026-12-09), an **~$10.3M Q4 mark-down.**
    - The 10-Q says the company may "enter into capital raising transactions collateralized by our bitcoin holdings".
11. **What is clean.**
    - DSO (22 days) and inventory are not issues (immaterial; 10-Q).
    - The deferred-revenue build (+94% YoY) is real cash: Guild deferred revenue was $97.8M (10-Q Note 1).
    - Part of that build comes from discounted annual plans, which the CFO said on the Q3 call "come at a discount to the member". It is therefore partly price traded for cash timing.

---

## 2. Dilution and capital-structure traps

**Share-count history (XBRL CommonStockSharesOutstanding):**
- 144.40M at 12/31/24 → 169.10M at 12/31/25 → 196.32M at 9/30/26 → **196.51M at 11/6/26.** The 10-Q cover shows 140,162,784 Class A and 56,343,618 Class B (10 votes each).
- That is **+19.2%/yr since 12/31/24.** Diluted WASO grew +11.6%/yr from FY23 to Q3-26.
- The bull's 2%/yr (bull case) and 3.5%/yr (base case) assume a regime change that no filing supports.

**Dilution channels, each verified:**

| Channel | Detail | Source |
|---|---|---|
| ATM | $150M program with Oppenheimer, Texas Capital, Maxim and Roth (2025-12-05). Only $1.0M sold (196,348 shares in 2025); none in 9M-26. **~$149M of capacity = ~33.7M shares at P0 (17% of basic).** | 10-Q MD&A; 424B5 accn 0001104659-25-118876 |
| Underwritten raise | 16,445,000 shares at **$2.10** (April 2026), net $32.5M | 10-Q Note 7; 424B5 accn 0001104659-26-042149 |
| **Lender-mandated equity** | The Trinity amendment required **$30M of net equity proceeds between 1/1/25 and 6/30/26** and set a **$30M minimum liquidity level** (the April raise satisfied the timing). **Tranche 3 ($20M, deadline 12/31/26) and tranche 4 ($20M, by 6/30/27) are conditional on minimum ARR *and* new equity proceeds.** | 8-K accn 0001865200-26-000016; 10-Q Note 5 |
| Term loan | $60M drawn at the greater of Prime+6% or **13.5%**. Interest-only for 26 months; **principal amortizes from Nov-2027 (~$1.7M/month derived)**; matures 2030-10-01. Secured by substantially all assets. | 10-Q Note 5 |
| Warrants | 163,322 at $6.13 plus 877,609 vested at $7.29. A further 585,073 at $7.29 vest only if tranches 3-4 are drawn. Expire 2030-09-11. Lenders also hold **participation rights in future equity issuances**. | 10-Q Notes 5 and 7 |
| Convertible | $6.18M (PIK) at $6.13, **matures 2027-05-01**, = 1,007,828 shares. The holder is controlled by director Sarowitz. | 10-Q Note 5 |
| Options / RSUs | 29,439,343 options and 4,002,208 unvested RSUs (9/30/26). FY25 10-K WAEP $3.61; 19.58M of the 31.96M options at 12/31/25 had strikes ≤ $2.66. | 10-Q EPS note; 10-K option table |
| Evergreen | The 2025 LTIP pool (17.3M shares + rollover) **auto-increases every Jan 1 through 2034 by 3% of shares outstanding at adoption.** | 10-K equity note |
| Pending related-party M&A | **Homestead / Black Autumn:** director Benton Crane is its chairman and part-owner; stock valued "up to $28.2M" at **$6.13/share ≈ 4.60M shares, plus "Homestead Royalty Shares" (count UNVERIFIED)**. **HB LLC (Harmon Brothers):** term sheet for stock up to $6.3M (≈1.4M shares at P0; pricing basis UNVERIFIED). Crane joined the board 2025-10-22 (8-K accn 0001104659-25-103243). | S-4/A accn 0001104659-26-096126; 10-Q Note 2 |
| TCP contingent shares | 1,118,358 issued shares remain subject to forfeiture (already in the basic count) | 10-Q Note 2 |
| Film-level financing (royalty-like) | Reg A P&A vehicles are repaid first from film receipts. NCI redemptions were $5.9M in 9M-26 and $15.8M in FY25. The insider P&A lender has the next claim. | 10-Q Notes 1 and 8 |
| Blank-check preferred | 1,000,000 preferred shares authorized | 10-Q Note 7 |
| Contingent liabilities | Royalty minimums $51.4M ($41.7M in 2028); backstops up to $28.0M; Disney settlement note **$62.5M** (cancelled only after 14 years of covenant compliance; not booked) | 10-Q Note 6 |

**Re-derived fully diluted share count** (option strikes at 9/30/26 are undisclosed, so the 10-K buckets are scaled by 29.44/31.96; estimate ±1-2M):
- **At P0 $4.42 (TSM):** 196.51 basic + 4.00 RSUs + 18.04 ITM options - 8.21 buyback ($36.3M of proceeds / $4.42) = **210.3M**. FD market cap **$930M**.
- **At the 5x price $22.10:** **226.9M**; **233.3M** including Homestead (~4.6M) and HB (~1.4M) plus unvested warrants.
- **All-in, no buyback:** **238.6M** before any ATM use, evergreen top-ups or Homestead royalty shares.

**Liquidity cliff map:**
- Cash $45.6M (9/30/26) vs the **$30M covenant floor**: $15.6M of headroom.
- Q4-26 holiday slate (three releases) and an implied Q4 adjusted EBITDA loss of up to ~$14M (FY26 guide: loss of < $25M, less -$10.9M for 9M).
- Related-party P&A notes ($10.5M) mature Oct-Dec 2026.
- Convertible due May-2027; Trinity amortization from Nov-2027; $41.7M of royalty minimums in 2028; Trinity maturity Oct-2030.
- Management says growth needs no further credit-line draws (Q3 call, 2026-11-11). The ATM is still the cheapest backstop, and the lender's tranche conditions reward equity issuance.

---

## 3. Competitive and margin-compression risk

**Unit economics leave little to scale on (10-Q Q3-26 MD&A, derived):**
- Guild revenue $115.6M - Guild cost of revenue $20.1M - Guild S&M $63.8M = $31.7M (27.4%). After a pro-rata share of royalties ($33.9M total = 21.3% of revenue), **Guild contribution is ~$7.1M, about 6%.**
- **Theatrical in Q3 was negative before royalties:** revenue $29.0M vs S&M $24.5M, cost $1.6M and free Premium tickets $5.8M, ≈ -$2.9M.
- **9M-26:** S&M was **54.4% of revenue** and royalties **24.1%**. Guild S&M was 51.2% of Guild revenue.
- **The efficiency gain has stalled sequentially.** Total S&M rose from 49.2% → 54.7% → 57.9% of revenue across Q1→Q2→Q3-26, and Guild S&M rose from 52.8% to 55.2% of Guild revenue (Earnings Whispers via Finviz, 2026-11-11).

**Specific risks:**

1. **Commoditization by bigger players.**
   - **Wonder Project** (Prime Video channel; Amazon-distributed):
     - Priced at $8.99/mo or $89.99/yr, vs Angel's TTM ARPU of $13.73 (10-Q).
     - 500K sign-ups in three weeks (Variety via AOL; single source).
     - Now bundled with MGM+, BritBox and PBS KIDS (Movieguide).
     - *House of David* has been renewed for Season 3 (aboutamazon.com, updated 2026-07-13).
     - Angel's licensing of *Young Washington* to Wonder Project (PR Newswire, 2026-10-01, cited by the bull) could not be re-verified here (HTTP 403): UNVERIFIED.
   - **Sony** owns Affirm Films and holds a minority stake in Great American Pure Flix. **Lionsgate** backs Kingdom Story Company. Amazon backs Wonder Project. "Angel Studios is the only one going it alone" (AP via Washington Times, 2025-12-17; LA Business Journal).
   - **Netflix** trades at 5.1x EV/S with a 31.3% operating margin (yfinance). It can license or commission the same genre at a scale Angel cannot match.
2. **Customer and content concentration is proven, not hypothetical.**
   - In 2024 Angel lost *The Chosen*: an arbitrator terminated the license effective 2024-05-28, the appeal panel upheld it on 2025-06-13, and the parties settled in July 2025 (10-K).
   - **Revenue fell from $202.4M (FY23, the *Sound of Freedom* year) to $96.5M (FY24), -52%** (XBRL annual).
   - Today's biggest IP sits in structures where Angel is not first in line. For *DAVID*, the JV partner 2521 "first recovers its capital contribution plus a return, then the Company". Angel's $33.7M stake has earned nothing to date (10-Q Note 6).
3. **Pull-forward and promotion dependence.**
   - The 10-Q attributes the Q3 Guild S&M jump (+44% YoY) to "promotions in July and August 2026".
   - Q2 ARPU was "promotion-depressed" (Finviz).
   - Annual plans are sold at a discount to pull cash forward (CFO, Q3 call).
   - YoY member growth slowed from 99% to 86%, and net adds slowed from ~390K (Q2) to ~335K (Q3).
   - Management described a market shift "in late September and into October".
   - Analysts asked directly about CAC payback (Lake Street) and the 2027 slate count (Texas Capital), and neither question was answered (Earnings Whispers transcript, 2026-11-11). **Churn has never been disclosed.**
4. **Hit-driven theatrical economics.**
   - *Drummer Boy* has grossed **$20.9M domestic through 2026-12-08**: week-1 $12.65M on 2,850 theaters, week-4 $0.83M on 543, week-5 weekend $0.19M (The Numbers).
   - Management caps the slate at 12 releases a year (Q3 call), so theatrical cannot scale into the revenue the bull case needs.
5. **Peak margins in the base period.**
   - Q3-26's 62.9% gross margin came in a hit quarter. Q2-26 was 53.7%.
   - The best GAAP operating margin Angel has ever posted as a public company is -2.3% (Q1-26).
6. **Valuation peers show where niche SVOD settles.**
   - **Gaia: 0.62x EV/S**, revenue -11.8%, operating margin -8.7%.
   - **CuriosityStream: 1.96x EV/S** at a 10.1% operating margin and +12.9% growth.
   - FuboTV 0.34x (all yfinance, 2026-12-09).
   - The bull case requires a Netflix/Roku multiple (4.0-4.5x) on a royalty-heavy niche model.

---

## 4. Pre-mortem (written as of December 2031: ANGX trades at ~$1.10, -75% vs $4.42)

1. **Q1 2027.** The FY26 10-K shows the holiday slate underwhelmed.
   - *Drummer Boy* stalled near $21M domestic, and *Hershey* and *Zero A.D.* opened soft.
   - Q4 Guild net adds came in near 220K, roughly half of Q4-25's ~420K.
   - A ~$10M bitcoin mark-down and the first 404(b) audit added noise: auditors flagged control deficiencies around Guild ticket allocation and business-combination accounting.
   - FY26 adjusted EBITDA landed at the edge of the "< $25M loss" guide. The stock slipped back toward $3.
2. **2027.**
   - Wonder Project's bundles and Prime placement at $8.99 pulled price-sensitive faith/family viewers, so Angel leaned on discounted annual plans and the Basic-with-Ads tier. TTM ARPU drifted below $13.
   - Guild S&M stayed above 50% of Guild revenue, because churned promotional cohorts had to be replaced.
   - The 2027 CinemaCon slate leaned on *Fablehaven* and smaller titles, and two releases lost money.
   - The Homestead merger closed for ~4.6M shares plus royalty shares at a "$6.13" reference price while the stock traded at $3. The HB LLC deal followed.
   - To keep the $30M liquidity floor once Trinity amortization started in November 2027 (~$1.7M a month), management used the ATM at $2.50-3.50, selling ~25M shares.
3. **2028.**
   - The **$41.7M minimum-royalty tranche came due.** Several licensed films had underperformed, so a shortfall accrual and two Angel Backstop payments hit GAAP results.
   - Accrued royalties owed to filmmakers, inflated during 2026, had to be paid down, and OCF turned negative again.
   - Revenue growth slowed to mid-single digits at ~3.6M members. The US values audience looked saturated, and international tests ("crawl, walk, run") never scaled.
4. **2029-2030.**
   - With operating margins stuck around 0-3%, the October-2030 Trinity maturity was refinanced with a convertible plus warrants.
   - Founder-controlled Class B stock blocked any takeover premium.
   - Evergreen grants, roll-ups and ATM use took the share count past 320M.
5. **December 2031.**
   - Revenue ~$700M, roughly flat for three years, with an operating margin near zero.
   - The market priced it like Gaia: 0.5x EV/S on ~$700M, about $350M EV, less ~$50M net debt, = ~$300M of equity / 320M shares = **~$0.95-1.10.**
6. **The epitaph.** "The Guild was real, but it was a niche, and it was bought with marketing, royalties and other people's equity. Every year growth needed new shares, and every share was worth less."

---

## 5. Bull math audit

Bull base: FY31 revenue $1,111M, 1.5x EV/S, net cash $514M, 250.0M shares, $8.72 = 1.94x on $4.50 (**1.97x on my $4.42 P0**). The arithmetic checks out; the assumptions do not.

| # | Bull assumption | Problem (evidence) | Correction | Impact on base Y5 (at P0 $4.42) |
|---|---|---|---|---|
| 1 | **Net cash ~$514M by FY31** (base) and $1.96B (bull) | Needs ~$530M of cumulative FCF from a business with **9M-26 FCF ex-working-capital of -$22.5M** and FY25 OCF of -$83.3M. It also ignores the reversal of the $29.4M royalty-accrual build, the $41.7M of 2028 royalty minimums and the backstops (Section 1). | FCF margin -1% / 2% / 4% / 5% / 6% gives cumulative ~$137M; starting net debt ~$17.9M (BTC at $15.1M) → **net cash ~$119M** | 1.97x → **1.62x** (this fix alone) |
| 2 | Dilution **3.5%/yr** (base) and **2%/yr** (bull) | Basic share CAGR **+19.2%/yr** since 12/31/24. Evergreen adds 3% of adoption-date shares a year; the ATM has ~$149M (~17%) unused; lender tranches require equity; Homestead and HB are pending. | **5%/yr** (still below history) → 268.6M shares by FY31 | 1.97x → **1.84x** (alone) |
| 3 | Exit **1.5x EV/S** at 12% OPM, ~9% growth | Niche SVOD comps: Gaia 0.62x, CURI 1.96x at 10% OPM / 13% growth, Fubo 0.34x. A royalty-heavy model deserves less. | **1.1x EV/S** (= 15.7x EV/EBIT at a 7% margin) | 1.97x → **1.57x** (alone) |
| 4 | Revenue +25 / +18 / +14 / +11 / +9% → $1,111M | Q3 net adds are slowing (390K → 335K; YoY 99% → 86%); churn and CAC are undisclosed; the 2024 revenue collapse (-52%) shows hit dependence; a cheaper Amazon-bundled rival exists | +22 / +12 / +8 / +6 / +5% → **$896M** (still ~3.0M → ~4.5M members) | included in combined |
| 5 | Operating margin 8% FY29 / **12% FY31** | Requires S&M to fall from 54.4% of revenue to ~38% while royalties stay 24% and payment fees grow. Sequential S&M intensity *rose* in Q2-Q3-26. Best quarter ever: -2.3%. | **7% FY31** | included in combined |
| 6 | Bull case: 12.4M members, 22% OPM, 4.0-4.5x EV/S, 2% dilution, 2% probability | Four simultaneous top-decile outcomes, each contradicted by current evidence: 4.2x the members, Netflix-level margins on a model that pays ~24% royalties, a Netflix/Roku multiple, and an end to dilution | **1.3%** | -- |
| 7 | Base probability 58% at ~1.94x | The median Y5 outcome sits above the survivor-biased empirical median (1.1-1.8x), for a de-SPAC with 19%/yr dilution | Base 53.7% at ~0.93x; bear 45% | -- |
| 8 | FCF formula adds a deferred-revenue build of 15% of Δrevenue every year and SBC back, with no royalty-accrual reversal | It assumes a perpetual mix shift to discounted annual plans. The 2026 build partly reflects promotion-led annual sales. | Treated as cyclical | in #1 |
| 9 | P5_touch chain (6% → 8%) | No survivor-bias haircut, though the anchor file says survivors-only. x1.5 for growth that is partly priced in (5/5 analysts Buy; consensus FY27 +25%). No governance or accounting-quality factor. | See Section 8 | 8% → **4%** |
| 10 | P0 $4.50 | IBKR last at 19:18 UTC was $4.42 | $4.42 | +1.8% to the bull's multiples |

**Corrected base case (all fixes combined):**
- FY31 revenue **$896M** × 1.1x = EV $986M, + net cash $119M = equity **$1,105M**.
- 268.6M shares → **$4.11/share = 0.93x P0.**
- Y3 (FY29): $805M × 1.0x, + ~$23M net cash, / 243.7M shares → **~0.77x.**

**Sensitivity** (FY31 revenue, EV/S, dilution, net cash → Y5 multiple of P0):

| FY31 revenue | EV/S | Dilution | Net cash | Y5 multiple |
|---|---|---|---|---|
| $896M | 1.1x | 5% | $119M | 0.93x |
| $1,111M (bull path) | 1.1x | 5% | $119M | 1.13x |
| $1,111M | 1.5x | 5% | $119M | 1.50x |
| $1,111M | 1.5x | 3.5% | $300M | 1.78x |

Even the bull's own revenue path at the bull's multiple gives 1.5-1.8x once the cash and dilution assumptions are fixed. **No plausible base-case combination approaches 5x.**

**Corrected scenario set (Y5 multiples):**

| Scenario | Probability | Y5 multiple | Key assumptions |
|---|---|---|---|
| Bear | 0.45 | ~0.2x | ~$700M revenue, 0.5x EV/S, ~320M shares |
| Base | 0.537 | ~0.93x | As above |
| Bull (≥5x) | 0.013 | -- | -- |

Probability-weighted Y5 ≈ 0.45×0.21 + 0.537×0.93 + 0.013×8 ≈ **0.70x.** That is below the empirical median band, consistent with the name's negatives.

---

## 6. Verdict: **KILL**

1. **It fails the CIO bar by an order of magnitude.** P5_touch is ~4% against the >50% bar. Even the bull's own analysis concluded "honest answer is NO (P5_touch ~8%)".
2. **The corrected base case does not even return capital** (0.93x over five years). Once three unsupportable assumptions are removed ($514M of net cash, 3.5% dilution, 1.5x exit), the bull's 1.94x base falls to ~1.5-1.6x, and to ~0.9x with realistic growth and margins.
3. **The growth is real but bought.**
   - Guild contribution after S&M and royalties is ~6%.
   - 9M-26 FCF ex-working-capital is -$22.5M.
   - OCF depends on paying filmmakers late (+$29.4M) and selling discounted annual plans (+$32.0M).
4. **Structural dilution machinery is in place.**
   - A $149M ATM, lender tranches conditioned on equity raises, a 3% evergreen through 2034, and pending insider roll-ups (Homestead ~4.6M+ shares at a "$6.13" reference).
   - A 19%/yr share CAGR, with equity sold at $2.10 eight months ago.
5. **Governance and accounting quality are weak.**
   - Founder 10-vote Class B stock; an insider-owned P&A lender earning ~30-55% annualized.
   - $31.5M of goodwill from buying insider-linked suppliers whose revenue was Angel's own payments.
   - Elective early adoption of a standard that increased software capitalization; option volatility assumptions of 49-50% vs 70-108% observed.
   - A first-time SOX 404(b) audit with a regional auditor that reported no CAMs.

This is not a fraud call. The Guild membership growth, deferred revenue and insider buying are verified and real. Under Kill, ANGX should not be revisited for the 5-10x mandate unless all three kill criteria below are *inverted* for four straight quarters. Even then, the realistic ceiling is a 2-3x compounder, not 5-10x.

---

## 7. Three falsifiable kill criteria (next 2-4 quarters)

| # | KPI | Threshold that proves the thesis dead | Window / source |
|---|---|---|---|
| K1 | **Paying Angel Guild members** | **< 3.15M at 12/31/26**: Q4 net adds < ~210K in the seasonally strongest quarter, vs ~420K in Q4-25 (1.58M → ~2.0M). **Or < 3.50M at 6/30/27.** | FY26 10-K / Q4 release (~Mar 2027); Q2-27 10-Q (~Aug 2027) |
| K2 | **GAAP operating income and Guild S&M intensity** | **No quarter of positive GAAP operating income in Q1-Q3 2027, with Guild S&M ≥ 50% of Guild revenue in at least 2 of those 3 quarters.** An FY26 adjusted EBITDA loss worse than the $25M guide is an early fail. | Q4-26 release (~Mar 2027) through the Q3-27 10-Q (~Nov 2027) |
| K3 | **Dilution, liquidity and contingent liabilities** | Any one of: **basic shares > 212M** on any 10-Q/10-K cover, excluding shares issued for the Homestead merger (+8% vs 196.5M); **any ATM or underwritten equity sale below $5.00**; **quarter-end cash < $35M** (covenant floor $30M); **any accrued minimum-royalty-guarantee shortfall or Angel Backstop cash payment** | Next four quarterly filings (through ~Nov 2027) |

---

## 8. Adjusted probabilities

**Anchor** (`05_calibration/base_rates.json`, $150M-$5B start cap, 7 windows from 2011 to 2021; survivors only, so biased upward):
- P(touch ≥ 5x within 60 months) 2.8-7.9%, typical ~6%.
- P(touch ≥ 10x) median 1.03%.
- P(terminal ≥ 5x) median 2.6%.

**P5_touch = 4.0%.** Each factor is backed by a fact verified in this task:
1. Start **6.0%**.
2. **x0.80** survivor-only anchor (stated in the base-rate file) plus de-SPAC cohort: Ritter (Univ. of Florida) finds de-SPACs "have produced far worse returns for investors than IPOs". → 4.8%
3. **x1.30** volatility raises touch odds: IBKR IV 70.5%, 30-day HV 83.8%; realized 108% since listing; IBKR 52-week range $2.045-$5.75. → 6.24%
4. **x1.30** verified hypergrowth: TTM revenue +104% (XBRL); Guild revenue +95% YoY in Q3; members 1.58M → 2.94M (10-Q). Not x1.5, because the growth is decelerating and already consensus (5/5 Buy; FY27 +25%). → 8.11%
5. **x1.10** insider open-market buying: Sarowitz bought 2,000,000 shares (~$9.28M, $3.71-$5.33) Aug-Nov 2026; J. and N. Harmon ~$1.2M (yfinance insider_transactions from Form 4s). Sarowitz also controls the 30.9%-effective-rate convertible, so the credit is modest. → 8.92%
6. **x0.70** dilution and capital structure: +19.2%/yr basic share CAGR; ~$149M unused ATM; lender-mandated equity; $30M liquidity floor vs $45.6M cash; Trinity amortization from Nov-2027; Homestead/HB pending (Section 2). → 6.24%
7. **x0.75** structural margin cap and competition: royalties 24.1% and S&M 54.4% of revenue; ~6% Guild contribution; sequential S&M re-acceleration; no churn or CAC disclosure; Wonder Project at $8.99 bundled on Prime; FY24 revenue -52% after losing *The Chosen*. → 4.68%
8. **x0.85** governance and accounting quality: 10-vote founder Class B; insider P&A lender; related-party roll-ups → $31.5M goodwill; early ASU 2025-06 adoption (+$12.9M capitalized); 49-50% option vol assumption; first 404(b) with a no-CAM regional auditor. → **3.98% ≈ 4.0%**

**P5_terminal = 1.3%:**
- 2.6% x0.80 x1.00 (no volatility credit: a terminal value needs durable fundamentals) x1.30 x1.10 x0.70 x0.75 x0.85 = **1.33%**.

**P10_touch = 0.7%:**
- 1.03% x0.80 x1.30 x1.30 x1.10 x0.70 x0.75 x0.85 = **0.68%**.

**Cross-check (mechanical upper bound, not evidence of value):** a constant-volatility risk-neutral GBM gives P(touch 5x within 5y) ≈ 13.9% at IBKR's 70.5% IV, or 8.3% at 50% vol. P(touch 10x) ≈ 4.8% / 1.7%; P(terminal 5x) ≈ 4.6% / 3.4%. These assume five years of undiminished volatility and zero fundamental information. Empirical touch rates for the whole small/mid-cap universe (median ~6%) sit well below the 70% vol figure, and the name-specific negatives above push lower still. The 4% estimate sits between the empirical base rate after haircuts and this bound. It does not round up.

**Consistency checks:**
- Only the bull scenario (P = 1.3%) reaches ≥5x at Y5, so P5_terminal (1.3%) ≤ P(bull) ✓.
- P5_touch (4.0%) ≥ P5_terminal (1.3%) ✓.
- P10_touch (0.7%) ≤ P5_touch (4.0%) ✓.
- **Against the CIO bar of P5_touch > 50%: FAILS by ~12x.**

---

## Sources (all fetched 2026-12-09)

**Market data**
- IBKR `get_price_snapshot` conid 812853295 (SMART, REALTIME): last $4.42, ts 2026-12-09 19:18:29 UTC; misc statistics; IV 70.5%; HV 83.8%; 90-day average volume.
- yfinance: ANGX `info`, revenue/earnings estimates, `insider_transactions`, max-period daily history; peers NFLX, ROKU, GAIA, CURI, DIS, WBD, SPOT, CNK, IMAX, FUBO, AMC; BTC-USD.

**SEC EDGAR** (CIK 1865200)
- 10-Q Q3-26, accn 0001865200-26-000100: https://www.sec.gov/Archives/edgar/data/1865200/000186520026000100/angx-20260930x10q.htm
- 10-K FY25, accn 0001865200-26-000020: https://www.sec.gov/Archives/edgar/data/1865200/000186520026000020/angx-20251231x10k.htm
- 8-K Trinity amendment (liquidity $30M; $30M equity requirement), accn 0001865200-26-000016: https://www.sec.gov/Archives/edgar/data/1865200/000186520026000016/angx-20260217x8k.htm
- 8-K Item 4.01 auditor change, accn 0001104659-25-089732
- 8-K board expansion (Crane, Liljenquist), accn 0001104659-25-103243
- 8-K compensation actions, accns 0001865200-25-000018 and -000023
- S-4/A and filing-fee exhibit, accn 0001104659-26-096126 (TTS/TCP share registration; Homestead "up to $28.2M"; HB LLC "up to $6.3M"; related parties own 41.2% of TTS)
- Submissions JSON (filing list incl. 424B5s 0001104659-25-118876 and 0001104659-26-042149; S-3 2025-11-13)
- XBRL companyfacts: https://data.sec.gov/api/xbrl/companyfacts/CIK0001865200.json

**Web**
- Earnings Whispers Q3-26 transcript (2026-11-11): https://www.earningswhispers.com/transcript/ANGX/Q32026
- Finviz / Earnings Whispers Q3 analysis: https://finviz.com/news/421077/angel-studios-doubles-revenue-on-a-theatrical-hit-but-a-slower-guild-engine-and-unraised-guidance-temper-the-inflection-story
- Drummer Boy box office: https://www.the-numbers.com/movie/Drummer-Boy-(2026)
- Wonder Project:
  - https://www.aol.com/articles/wonder-project-subscription-offering-pulls-170000381.html
  - https://www.thewrap.com/wonder-project-subscription-service-pricing-launch/
  - https://www.movieguide.org/news-articles/wonder-project-announces-new-bundle-packages-on-prime-video.html
  - https://www.aboutamazon.com/md/news/entertainment/house-of-david-streaming-prime-video
- Faith-studio landscape:
  - https://www.washingtontimes.com/news/2025/dec/17/hollywood-found-god-faith-based-entertainment-experiencing-revival/
  - https://labusinessjournal.com/media/lionsgate-invests-faith-based-films
  - https://www.christianitytoday.com/news/2020/november/sony-acquires-pure-flix-affirm-faith-streaming-entertainmen.html
- Pay-it-forward ticket controversy (context):
  - https://www.rollingstone.com/culture/culture-features/sound-of-freedom-angel-studios-audience-business-practices-1234928374/
  - https://www.thewrap.com/sound-of-freedom-angel-studios-pay-it-forward
- De-SPAC returns: Ritter, https://site.warrington.ufl.edu/ritter/files/going-public-with-IPOs-and-SPAC-mergers.pdf

**Inputs read**
- `02_dossiers/ANGX_bull.md`
- `01_screen/shortlist.json`
- `01_screen/data/shortlist_enriched/ANGX.json` and `ANGX_press_release_scan.json`
- `01_screen/data/triage/web_notes.json`
- `01_screen/screen_report.md`
- `05_calibration/base_rates.json`

**UNVERIFIED** (excluded from the math)
- Churn, CAC payback, annual/monthly mix.
- Option strikes at 9/30/26.
- Homestead Royalty Shares count; HB LLC pricing basis.
- Young Washington licensing to Wonder Project (HTTP 403).
- Wonder Project and Pure Flix 2026 subscriber counts.
- Exhibitor split on Guild free tickets.
- *Hershey* and *Zero A.D.* grosses.
