# ANGX: Stage-2 Bull Dossier (archetype A)

## 0. Header

| Field | Value |
|---|---|
| Ticker | ANGX (NYSE), IBKR conid 812853295 |
| Company | Angel Studios, Inc. ("Angel"). CIK 1865200; formerly Southport Acquisition Corp (SPAC). The de-SPAC closed 2025-09-10 and was accounted for as a reverse recapitalization. FY = calendar year. Emerging growth company. Dual class: Class B carries 10 votes per share. |
| Archetype | A |
| **P0** | **$4.50**. Source: IBKR `get_price_snapshot` last (SMART, status REALTIME), ts 1796842169 = **2026-12-09 18:49:29 UTC**. Bid/ask $4.50/$4.51; prior close $4.40; volume 1.22M. IBKR 52-week range: $2.045-$5.75 (open 52 weeks ago $5.14). Cross-check: yfinance currentPrice $4.505 (2026-12-09). |
| Date | 2026-12-09 |
| 5x / 10x price | **$22.50 / $45.00.** At those prices nearly all 29.4M options are in the money, so the share count is ~227-230M (Section 1). That means **~$5.1B / ~$10.3B of equity**. The all-time-high close is $16.00 (2025-09-15, yfinance), so 5x sits 1.4x above any close ever printed. |
| One-line thesis | Angel is a values-driven, audience-curated studio whose paid Angel Guild (2.94M members, +86% YoY; Guild ARR ~$484M) has made revenue double (TTM $495.8M, +104%). Guild marketing efficiency is improving: Guild S&M fell from 75% to 55% of Guild revenue. At ~1.8x EV/FY26E sales, the bull case is real. A 5-10x, though, needs ~30-45% compounding for five years in a niche, royalty-heavy model (royalties ~24% of revenue), with dilution held at ≤2-3% a year. That would reverse a ~14.5%/yr share-count CAGR. **Verdict: the honest answer to ">50% for 5-10x" is NO (P5_touch ~8%).** |

Context the bull must face up front (yfinance daily closes, IBKR misc statistics, SEC filings, all fetched 2026-12-09):
- **Price history.** The stock listed after the 2025-09-10 de-SPAC and closed at a $16.00 peak on 2025-09-15. It fell to $2.18 (2026-04-10), when the company sold **16.445M shares at $2.10** in an underwritten deal (10-Q Q3-26 Note 7). It has since recovered to $4.50.
- **Financing dependence.** Before 2026 the company funded itself through equity and notes. The debt carries a **$30M minimum-liquidity covenant** (8-K 2026-02-23, accn 0001865200-26-000016), against $45.6M of cash at 9/30/26. A **$150M at-the-market (ATM) program** has been in place since 2025-12-05 (8-K accn 0001104659-25-118883).
- **The insider tape is genuinely constructive.** Director Steven Sarowitz bought **2.0M shares for ~$9.28M** on the open market between Aug and Nov 2026, at $3.71-$5.33. CEO Neal Harmon and CCO Jeffrey Harmon bought ~$1.2M (Form 4s; Section 4).

---

## 1. Verified Financial Baseline

| Metric | Value | Source | Period/date |
|---|---|---|---|
| Price (P0) | $4.50 | IBKR snapshot conid 812853295 (REALTIME) | 2026-12-09 18:49:29 UTC |
| Basic shares outstanding | **196,506,402** = 140,162,784 Class A + 56,343,618 Class B (10 votes each) | 10-Q Q3-26 cover, accn 0001865200-26-000100 | as of 2026-11-06 |
| Stock options outstanding | **29,439,343** | 10-Q Q3-26 EPS note (anti-dilutive table) | 2026-09-30 |
| Option strikes | The 10-Q gives no strikes. The FY25 10-K shows 31,957,791 options at **WAEP $3.61**. Of those, 19.58M carry strikes ≤ $2.66 (incl. 11.57M at $2.66 and 2.36M at $0.06) and 12.37M carry strikes of $5.18-$8.23. | 10-K FY25 Note (option table), accn 0001865200-26-000020 | 2025-12-31 |
| Unvested RSUs/PSUs | 4,002,208 | 10-Q Q3-26 EPS note | 2026-09-30 |
| Warrants | 1,040,931 outstanding: 163,322 at $6.13 plus 877,609 at $7.29 (expire 2030-09-11). Another 585,073 at $7.29 vest only if Trinity tranches 3-4 are drawn. | 10-Q Notes 5 and 7 | 2026-09-30 |
| Convertible | $6.18M (PIK-accreted) note, convertible at **$6.13**, matures **2027-05-01**, = 1,007,828 shares. The holder is controlled by director S. Sarowitz. | 10-Q Note 5 | 2026-09-30 |
| Contingent / pending share issuance | (a) TCP acquisition: 1,118,358 issued shares are still subject to forfeiture. (b) **Pending Homestead (Black Autumn) merger:** stock consideration based on a valuation "up to $28.2M", priced at $6.13 per share, i.e. ~4.6M shares plus "Homestead Royalty Shares" (amount UNVERIFIED). (c) HB LLC (Harmon Brothers) term sheet: up to $6.3M in stock. **All are related-party transactions.** | 10-Q Note 2; S-4/A accn 0001104659-26-096126 (2026-08-14) | 2026-09-30 / 2026-08-14 |
| **Fully diluted shares (TSM at P0)** | **210.49M** = 196.51 basic + 9.98 net option shares + 4.00 RSUs. Option shares were computed from the 10-K strike buckets scaled by 29.44/31.96 (estimate). Warrants and the convert are out of the money at $4.50. With everything exercised or converted the count is **232.6M**. At the 5x price ($22.50) TSM gives **~227M**. | derived | 2026-12-09 |
| Diluted WASO (Q3-26) | 189,346,763 (= basic; all potential shares anti-dilutive) | XBRL us-gaap:WeightedAverageNumberOfDilutedSharesOutstanding | Q3-26 |
| Market cap | **$884.3M basic / $947.2M fully diluted (TSM)** | P0 x shares | 2026-12-09 |
| Cash (+ST investments) | **$45.56M**. No ST investments. | 10-Q balance sheet; XBRL CashAndCashEquivalentsAtCarryingValue | 2026-09-30 |
| Bitcoin | 304 BTC: carried at $25.4M at 9/30/26, **~$15.5M at the 2026-12-09 BTC price of $50,838**. That implies a ~$10M Q4 mark-to-market loss. | Ex-99.1 Q3-26; yfinance BTC-USD | 2026-09-30 / 2026-12-09 |
| Debt (principal) | **$78.6M** (carrying $75.5M): Trinity term loan $60.0M at 13.5% (interest-only until Nov-2027, final maturity 2030-10-01; $40M undrawn, subject to ARR/equity conditions); convert $6.2M; P&A notes $1.9M; **related-party revolving P&A loans $10.5M** (Angel P&A LLC, owned by insiders, 10-15% simple return, commitment through Feb-2027). No royalty/synthetic-royalty financing. | 10-Q Note 5 and Note 8; MD&A liquidity | 2026-09-30 |
| Debt-like items (not in EV) | Minimum royalty guarantees **$51.4M** ($41.7M of it in **2028**). The 10-Q calls a shortfall "reasonably possible". Third-party loan backstops: $23.7M maximum (liability $8.9M). Accrued licensing royalties owed to filmmakers: $65.1M. Disney settlement note of $62.5M, contingent (cancelled after 14 years of compliance; no liability booked). | 10-Q Note 6; balance sheet | 2026-09-30 |
| Enterprise value | **$980.2M** = FD market cap $947.2M + $78.6M debt - $45.6M cash. This excludes BTC ($15.5M) and equity-method stakes ($44.3M, incl. $33.7M Giant Slayer/DAVID). On basic shares: $917.3M. | derived | 2026-12-09 |
| TTM revenue | **$495.76M, +104.3% YoY** (prior TTM $242.66M). Q3-26: $159.0M (+107.7%). | XBRL RevenueFromContractWithCustomerExcludingAssessedTax (Q4-25 + Q1-Q3-26) | TTM to 2026-09-30 |
| Revenue mix (9M-26) | Guild $289.7M (75.1%); theatrical $49.7M; content licensing $36.7M; other $9.6M | 10-Q Note 1 revenue table | 9M-26 |
| Gross margin | **60.0% TTM** (61.2% prior TTM). Q3-26: 62.9%; Q2-26: 53.7%. | XBRL rev - CostOfRevenue | TTM / quarterly |
| Operating margin (GAAP) | **-20.7% TTM** (-$102.7M), vs -50.1% prior TTM. 9M-26: -8.2% (-$31.5M). Q3-26: -6.5%. | XBRL OperatingIncomeLoss; Ex-99.1 | TTM / 9M-26 |
| Adj. EBITDA (company) | 9M-26 -$10.9M (Q1 ~+$4.0M derived, Q2 -$11.7M, Q3 -$3.2M). FY26 guide: loss **< $25M**, reiterated and not raised. | Ex-99.1 Q3-26 and Q2-26 | 2026-11-10 |
| FCF | **-$13.4M TTM (-2.7% margin)** = OCF -$1.76M minus PP&E -$0.78M minus capitalized software -$10.90M. 9M-26 FCF is **+$19.7M**, but working capital drives it: deferred revenue +$32.0M, **accrued royalties owed to filmmakers +$29.4M**, PIK interest +$6.3M. | 10-Q and 10-K cash-flow statements; derived | TTM to 2026-09-30 |
| SBC as % of revenue | **2.66% TTM** ($13.2M). Q3-26: 2.7% ($4.27M, rising). The plan carries a 3%/yr evergreen through 2034. | XBRL ShareBasedCompensation; 10-K plan note | TTM |
| 3-year share count CAGR | **+14.5%/yr**: 133.72M outstanding at 12/31/23 (recast, 10-K equity statement) to 196.51M at 11/6/26. Diluted WASO FY23 to Q3-26: +11.6%/yr. **Since 12/31/24: +18.1%/yr** (144.40M to 196.51M). | 10-K FY25; 10-Q cover | Dec-2023 to Nov-2026 |
| Accumulated deficit | $284.3M (NOL shield, UNVERIFIED amount); total equity only **$10.1M** | 10-Q balance sheet | 2026-09-30 |
| Valuation | EV / TTM sales **1.98x**; EV / FY26E sales ($545.6M) **1.80x**; EV / FY27E sales ($682.5M) **1.44x**; EV / Guild ARR (~$484M) 2.0x. EV/EBITDA is not meaningful (negative). | derived; yfinance revenue_estimate | 2026-12-09 |
| Consensus | FY26 revenue $545.6M (+69.7%); **FY27 $682.5M (+25.1%)**, range $594.6-764.0M (5 analysts). FY27 normalized EPS -$0.23 (1 analyst). Price targets: mean $8.2, median $9.0, range $6-9 (5 analysts, all Buy/Strong Buy). | yfinance revenue_estimate / earnings_estimate / info / recommendations | fetched 2026-12-09 |
| Short interest / ownership | 7.28M shares short = 6.2% of float; 3.97 days to cover. Insiders 4.8%, institutions 36.0% (of Class A). The Harmon family controls the Class B votes. | yfinance info | fetched 2026-12-09 |
| Employees | 290 full-time, 21 part-time | 10-K FY25 | 2025-12-31 |

---

## 2. SEC filing and unit-economics forensics

Sources:
- 10-Q Q3-26: accn 0001865200-26-000100, filed 2026-11-10.
- Q3-26 release: 8-K Ex-99.1, accn 0001865200-26-000098.
- Q2-26 release: accn 0001865200-26-000068.
- FY25 10-K: accn 0001865200-26-000020, filed 2026-03-12.
- Q3-26 webinar transcript, 2026-11-11 (Earnings Whispers).

**Quarterly trajectory (SEC XBRL, $M):**

| Quarter | Revenue | GM | Op. income | OPM | OCF | Guild members (M) | Guild rev | Guild S&M % of Guild rev |
|---|---|---|---|---|---|---|---|---|
| Q3-25 | 76.5 | 55.1% | -38.0 | -49.6% | -32.1 | 1.58 | 59.2 | 75.0% |
| Q4-25 | 109.9 | 60.2% | -71.2 | -64.8% | -30.9 | ~2.00 | ~69.0 (derived: 65.2% x FY25 rev, less 9M-25) | ~74% (derived) |
| Q1-26 | 115.1 | 61.8% | -2.7 | -2.3% | +1.9 | ~2.21 (derived) | 83.4 (derived) | n/a |
| Q2-26 | 111.7 | 53.7% | -18.5 | -16.6% | +16.9 | 2.61 | 90.7 | 52.8% |
| Q3-26 | 159.0 | 62.9% | -10.3 | -6.5% | +10.3 | 2.94 | 115.6 | 55.2% |

- **The step-change in operating loss is real.** Quarterly losses went from -$38 to -$71M in H2-25 to -$3 to -$19M in 2026. Most of the improvement is Guild marketing efficiency: 9M-26 Guild S&M was 51.2% of Guild revenue, vs 79.5% in 9M-25 (Ex-99.1).
- **Incremental margins.** The TTM to Q3-26 vs prior TTM comparison is only **+7.5%** (ΔOI +$18.9M / ΔRev +$253.1M), dragged down by the Q4-25 David holiday-slate loss of -$71.2M. 9M-26 vs 9M-25 is **+35.2%** (ΔOI +$61.4M / ΔRev +$174.2M). Q4-26 (holiday slate of Drummer Boy, Hershey and Zero A.D.) is therefore the key test of whether Q4-25 was a one-off.
- **RPO / backlog.** No RPO tag in XBRL. The 10-Q states that RPO "consist primarily of Angel Guild memberships", reflected in deferred revenue. **Deferred revenue was $98.5M, +94% YoY** ($50.7M at 9/30/25; $66.5M at 12/31/25), driven by prepaid annual memberships. This is a genuine quality signal for recurring revenue.
- **Net dollar retention / churn.** **Not disclosed. UNVERIFIED.** Management said annual members "retain better than monthly" but gave no churn, cohort or CAC-payback data, even when analysts asked directly (Lake Street, Q3 webinar 2026-11-11). This is the single largest diligence gap. TTM ARPU per member is $13.73/month (10-Q MD&A), +$0.10 QoQ. Q3 Guild revenue per average member was ~$13.89/month (derived).
- **Customer concentration.** This is a consumer subscription business, and neither the 10-Q nor the 10-K discloses a >10% customer. Concentration runs through content and creators instead. **Royalties to filmmakers are 24.1% of 9M-26 revenue** ($92.9M), and Angel carries **$51.4M of minimum royalty guarantees**. There is also partner/channel exposure: content licensing is $36.7M in 9M-26, and Young Washington was licensed to rival Wonder Project's Prime Video channel (PR Newswire, 2026-10-01).
- **Unit-economics stack (Q3-26, 10-Q MD&A tables):**
  - Guild revenue $115.6M; Guild cost of revenue $20.1M (17.4%, incl. $4.3M payment fees and $5.8M of free premium-member tickets).
  - Total royalties $33.9M (21.3% of total revenue; split by line not disclosed).
  - Guild S&M $63.8M (55.2%); theatrical S&M $24.5M against $29.0M of theatrical revenue; other S&M $3.8M.
  - G&A + R&D + legal $18.2M (11.5% of revenue).
  - **Total S&M was 57.9% of revenue in Q3-26** (84.5% in Q3-25).
  - Implied Guild contribution after S&M is only mid-single-digit % if ~22% royalties apply. The model is still buying growth.
- **DSO.** Trade AR of $38.5M on Q3 revenue gives **~22 days**, vs ~30 days in Q3-25 and ~43 days in Q4-25 (derived). That is healthy for a mostly card-paid subscription base. Licensing receivables add $16.3M (current plus long-term).
- **Inventory.** Immaterial: physical inventory is not separately reported in 2026, and was $1.5M at 9/30/25 per the XBRL pack. Content assets jumped to **$29.1M from $6.3M** (TTS/TCP acquisitions). Goodwill: **$31.5M (new)**.
- **Quality-of-cash flags.**
  - 9M-26 OCF of +$29.1M includes +$29.4M of accrued royalties (cash owed to filmmakers and not yet paid) and +$32.0M of deferred revenue. Ex these, OCF would be ~-$32M.
  - $9.3M of "advances to acquisition target" (Homestead, related party) sits in investing cash flow.
  - The 9M-26 GAAP net loss is flattered by digital-asset swings: Q3 had a +$7.6M BTC gain, and Q4 will carry a ~-$10M BTC mark.
- **Governance and related-party flags.**
  - The Harmon family has 10-vote Class B control.
  - Stock-funded acquisitions of insider-linked content entities: Tuttle Twins (TTS) for 4.2M shares plus $6.2M cash; Wingfeather/TCP for 5.23M shares; pending Homestead (board member Benton Crane is its chairman); and HB LLC (Harmon Brothers).
  - Insider-owned P&A lender (Angel P&A LLC).
  - A May-2025 convert with ~30.9% effective interest went to an entity controlled by a now-director.
- **Balance-sheet fragility.**
  - Equity is $10.1M; cash is $45.6M against a $30M liquidity covenant.
  - Trinity amortization starts Nov-2027, and $41.7M of royalty minimums fall in 2028.
  - Management said on 2026-11-11 that Angel can grow "in line with consensus expectations without further drawing on its credit line". The $150M ATM remains a standing dilution channel.

---

## 3. The nonlinear 1-5 year catalyst

The specific inflection is the **Guild flywheel crossing into operating profitability while membership compounds**. Theatrical releases act as paid customer-acquisition events: a release sells Guild memberships alongside tickets. Membership growth then compounds a high-gross-margin recurring base, and Guild S&M as a share of Guild revenue falls (75% in Q3-25 to 55% in Q3-26). If Guild S&M reaches ~30-35% of Guild revenue at 5M+ members, consolidated operating margin moves from roughly -7% to the low/mid-teens. That is a nonlinear EPS inflection. **What the market may under-model:** deferred revenue (+94%) and ARR (~$484M) imply FY27 Guild revenue alone near ~$500M+, before theatrical or licensing revenue. The consensus FY27 total of $682.5M (+25%) is therefore not aggressive, but it is not obviously beatable by a wide margin either.

Trackable, dated items:

| Date | Event | KPI to track |
|---|---|---|
| Dec-2026 / Jan-2027 | Holiday slate. Drummer Boy opened at ~$9.4M on 2,850 screens (The Numbers via web, Nov-2026), ~$17.4M domestic after two weeks (Koimoi). Hershey and Zero A.D. (Christmas 2026) to follow. | Domestic box office vs the $47M Young Washington; Q4 Guild net adds vs ~420K in Q4-25 |
| 2026-12-31 | Trinity tranche 3 ($20M) availability deadline, conditional on minimum ARR and equity proceeds (10-Q Note 5) | Whether drawn; warrants vest |
| ~Mar-2027 (FY25 10-K was filed 2026-03-12) | Q4/FY26 results | FY26 adj. EBITDA loss < $25M (guide); Guild members ≥ ~3.2M; FY26 revenue vs $545.6M consensus |
| Apr-2027 (CinemaCon) | 2027 slate announcement. Management: "We don't foresee going to theaters with more than 12 titles in a year" (webinar 2026-11-11). FING! wide release in early 2027; Fablehaven slated for 2027 (angel.com press). | Slate size, tentpole quality |
| 2027-05-01 | $6.2M convert matures (converts at $6.13 if in the money) | Cash vs equity settlement |
| FY2027 | Consensus: first year of positive adj. EBITDA is plausible (analyst framing on the Q3 call, not guidance). GAAP EPS consensus is still -$0.23. | Quarterly GAAP operating income > 0 |
| Nov-2027 | Trinity principal amortization begins (final maturity 2030-10-01) | Cash vs $30M covenant |
| 2027-2028 | International: Spanish-language/LatAm, UK and Canada tests ("crawl, walk, run"; no dated launch) | Non-US member disclosure |
| 2028 | $41.7M of minimum royalty guarantees fall due | Shortfall accruals (currently "reasonably possible") |

Honest framing: none of these is a binary, de-risking event such as a regulatory approval. The catalyst is a multi-year compounding trend that must continue to be visible in quarterly KPIs. It also arrives with a known deceleration: Q3 net adds were 335K vs 390K in Q2, YoY member growth slowed from 99% to 86%, and consensus FY27 growth is +25%.

---

## 4. Moat and competitive reality

**Top 3 direct competitors (with evidence):**
1. **Wonder Project (Prime Video channel; Amazon-distributed).**
   - Launched 2025-10-05 at $8.99/month or $89.99/year, below Angel's ~$13.73 ARPU (10-Q).
   - Reported 500,000 sign-ups in its first three weeks (single syndicated trade report via AOL; UNVERIFIED by a second source).
   - It owns *House of David*.
   - Angel licensed *Young Washington* to it (PR Newswire, 2026-10-01). That is revenue now, but it also arms a direct competitor with Angel's biggest 2026 title.
2. **Great American Pure Flix** (Great American Media; Sony is a partner).
   - The incumbent faith SVOD, with historically ~250-350K subscribers (Wikipedia / CBN coverage; dated, UNVERIFIED for 2026).
   - Angel's 2.94M members already dwarf this, which supports a "category leader" claim.
3. **Lionsgate / Kingdom Story Company and Sony (Affirm/TriStar) in faith theatrical.**
   - *I Can Only Imagine 2* (Lionsgate/Kingdom Story) opened #3 in Feb-2026 (Hallels, 2026-02-23).
   - Reporting indicates Sony owns one faith studio and part of another, while Lionsgate and Amazon back others (AP/Washington Times, 2025-12-17).
   - Netflix (EV $253B, 31% op margin, yfinance) is the scaled general-entertainment substitute.

**Why an incumbent cannot simply crush them (bull arguments, partially evidenced):**
- **Community-funded, crowd-curated pipeline.** Guild members vote on releases. The company reports cumulative filmmaker royalties of **$323.4M** (10-Q MD&A), which makes Angel a destination for independent values-driven filmmakers. The royalty share (~24% of revenue) is the cost of this moat, and it caps gross margin near 60-63%.
- **Theatrical as acquisition channel.**
  - In 2026: 10 theatrical releases; Young Washington $47M domestic.
  - In 2025: *David* opened at ~$22M, a record for a faith-based animated opening, and grossed ~$80.4M domestic (The Numbers, via web).
  - Releases come with A-range CinemaScores (Drummer Boy "A", per Fiction Horizon) and high audience scores (Popcornmeter claim in Ex-99.1, sourced by the company).
- **Counter-cyclical growth claim.** Angel added ~335K net members in Q3-26 while US premium SVOD lost 1.7M (Antenna, as cited by the company in Ex-99.1).

**Why the moat is thinner than the bull wants:**
- Amazon can bundle a faith channel at a lower price (Wonder Project), and Netflix/Amazon can license or commission the same genre.
- Angel's best titles are also licensed out.
- Angel has no exclusive talent lock beyond first-look deals (one $3.0M first-look deal is in the 10-K).
- Its acquisitions buy content IP from insider-linked entities rather than building defensible technology.

**Hiring, reviews, supply chain:**
- 290 FT employees at 12/31/25 (10-K). No 2026 headcount data (UNVERIFIED); Q3 G&A rose $1.0M on "support staff".
- In-house AI ad-targeting platform (management, per the Earnings Whispers review); no external validation.
- App-store reviews: UNVERIFIED (not checked).
- Supply-chain positioning is not a meaningful variable for this business.

**Insider buying (Form 4s parsed from EDGAR, 2026-12-09):**
- **Sarowitz (director)** bought 246,153 + 107,662 (Aug 12-13), 57,922 (Aug 14), 10,979 (Sep 1), 132,639 + 355,998 (Sep 9-10), 88,647 (Sep 11), 150,108 (Nov 13) and 849,892 (Nov 16). Total **2,000,000 shares, ~$9.28M, avg $4.64** (accns 0001865200-26-000075/079/083/085/087/102).
- **J. Harmon (CCO)**: 230,080 shares, ~$0.95M (accn -000080).
- **N. Harmon (CEO)**: 58,229 shares, ~$0.25M (accns -000074/-000081).
- Offsetting this: the Harmons gifted ~5.07M shares each on 2026-06-29 (accns -000050/-000052), and officers' Nov-2026 RSU settlements carried tax withholding (code F, not open-market sales).

---

## 5. Reverse-engineered math bridge

**Common inputs.**
- Start: FY26E revenue $545.6M (consensus; 9M actual $385.8M + Q4E $159.7M).
- Start net debt ~$17.5M: debt $78.6M - cash $45.6M - BTC $15.5M.
- Shares start at 210.49M FD (TSM) for bear and base. Bull starts at 229.95M "all-in" (basic + all 29.44M options + RSUs), because at $30-50 every option is in the money; ~$106M of exercise proceeds are credited to cash.
- FCF = net income + D&A (2.5% of revenue) + SBC (2.5%) - capex/software (2.0%) + deferred-revenue build (15% of Δrevenue). This is roughly the 9M-26 relationship, excluding the one-off royalty-accrual build.
- Cash taxes ~0 until NOLs are exhausted (accumulated deficit $284M).
- Model: `/tmp/claude-0/s/834364320345/scratchpad/ANGX/model.py`.

**Exit-multiple anchors (yfinance, 2026-12-09):**

| Company | EV/Sales | EV/EBITDA | Op. margin | Growth |
|---|---|---|---|---|
| Gaia (niche SVOD) | 0.62x | n/m | -8.7% | -11.8% |
| CuriosityStream | 1.96x | 6.2x | 10.1% | +12.9% |
| Disney | 2.69x | 12.2x | | |
| WBD | 2.98x | 13.8x | | |
| Roku | 3.93x | | | +24% |
| Netflix | 5.10x | 15.9x | 31.3% | +11.8% |
| Spotify | 6.71x | | | +16% |
| ANGX own history | ~1.8x today (EV/FY26E) | | | |

ANGX's own range runs from ~10x TTM sales at the Sept-2025 de-SPAC spike ($16, on ~$242M TTM revenue, derived) down to <1x at the April-2026 low ($2.18).

| Line | Bear FY29 (Y3) | Bear FY31 (Y5) | Base FY29 | Base FY31 | 10x-Bull FY29 | 10x-Bull FY31 |
|---|---|---|---|---|---|---|
| Revenue growth path | +10%, +5%, +3%, then +2% | | +25% (consensus FY27), +18%, +14%, +11%, +9% | | +47%, +44%, +39%, +34%, +30% | |
| Revenue ($M) | 650 | 681 | 918 | 1,111 | 1,599 | 2,799 |
| Implied Guild members (approx., at ~$14-15/mo and Guild ~75-80% of revenue) | ~3.0-3.3M | ~3.0-3.3M | ~4.2M | ~4.9M | ~7.2M | ~12.4M |
| Operating margin | 0% | 2% | 8% | 12% | 15% | 22% |
| EBIT ($M) | 0 | 14 | 74 | 133 | 240 | 616 |
| Interest ($M) | 12 | 12 | 7 | 3 | 3 | -5 (net interest income) |
| Tax ($M) | 0 | 0 | 0 | 13 | 0 | 93 |
| Net income ($M) | -12 | 2 | 67 | 117 | 237 | 528 |
| FCF ($M) / FCF margin | 11 / 1.6% | 24 / 3.6% | 111 / 12.1% | 164 / 14.8% | 352 / 22.0% | 709 / 25.3% |
| Diluted shares (M); yearly dilution | 250.7 (6%/yr: ATM, SBC, roll-ups) | 281.7 | 233.4 (3.5%/yr: SBC/evergreen, small M&A) | 250.0 | 244.0 (2%/yr on 229.95 all-in) | 253.9 |
| Net debt (+) / net cash (-) ($M) | +33 | -8 | -212 | -514 | -731 | -1,955 |
| Exit multiple | 0.7x EV/S (Gaia 0.62x) | 0.7x EV/S | 1.4x EV/S (= 17.5x EV/EBIT) | 1.5x EV/S (= 12.5x EV/EBIT; DIS/WBD EBITDA-range) | 4.5x EV/S (Roku-Netflix range at ~39% growth; = 30x EV/EBIT) | 4.0x EV/S (= 18.2x EV/EBIT; Netflix-like at 22% OPM and 30% growth) |
| EV ($M) | 455 | 476 | 1,285 | 1,666 | 7,197 | 11,195 |
| Equity value ($M) | 422 | 484 | 1,497 | 2,180 | 7,928 | 13,149 |
| **Implied price** | **$1.68** | **$1.72** | **$6.42** | **$8.72** | **$32.49** | **$51.79** |
| **Multiple of P0 ($4.50)** | **0.37x** | **0.38x** | **1.43x** | **1.94x** | **7.22x** | **11.51x** |

**Sensitivity grid at FY31** (245M shares, +$300M net cash):

| FY31 revenue | 2.0x EV/S | 3.0x | 4.0x | 5.0x |
|---|---|---|---|---|
| $1.2B | 2.45x | 3.54x | 4.63x | 5.71x |
| $1.5B | 2.99x | 4.35x | 5.71x | 7.07x |
| $1.8B | 3.54x | 5.17x | 6.80x | 8.44x |
| $2.1B | 4.08x | 5.99x | 7.89x | 9.80x |
| $2.5B | 4.81x | 7.07x | 9.34x | 11.61x |
| $2.8B | 5.35x | 7.89x | 10.43x | 12.97x |

**What MUST be true for 10x ($45; ~$10.3B equity) by 2031:**
1. Revenue of **≥ $2.5-2.8B in FY31**, i.e. a ~37-39% CAGR from FY26E's $545.6M. That requires **~12M+ paying Guild members** (vs 2.94M today; ~35%/yr member CAGR), with ARPU held ≥ ~$14-15/month despite cheaper rivals ($8.99 Wonder Project). In practice it also means successful international expansion, because the US values-audience is unlikely to supply 12M payers on its own.
2. Operating margin of **≥ 20-22%**: Guild S&M falls from 55% to ~25-30% of Guild revenue, while royalties stay ≤ ~22% and theatrical stays at ≤ 12 releases a year near break-even.
3. Dilution of **≤ ~2%/yr** from 2027 onward. That means no more ATM/underwritten raises, and the related-party roll-ups stop. The history is +14.5%/yr.
4. The market pays **≥ 4x EV/sales (~18x+ EV/EBIT)** for a royalty-heavy niche streamer, i.e. a Netflix-like multiple.
5. No adverse event among the identified tail risks: royalty-guarantee shortfall, covenant breach, Disney settlement trigger, or key-title IP disputes.

**Minimum conditions for 5x ($22.50; ~$5.1-5.5B equity) by 2031:**
- FY31 revenue of **≥ ~$1.8B (27% CAGR) at ≥ 3x EV/S with ~15% operating margin**, or ≥ $1.5B at ≥ 4x.
- Both require ≥ ~7-8M Guild members and dilution held to ≤ 3%/yr.
- Neither is in consensus. Consensus has FY27 growth at +25%; extrapolating its decay gives ~$1.1B in FY31, the base case.
- A 5x touch without fundamentals would need a 2025-style speculative spike: the stock hit ~10x TTM sales at $16 in Sept-2025 on a tiny post-redemption float. The share count is now 196.5M and the float is 114.8M.

---

## 6. Probabilities

**Scenario probabilities (sum = 1.00):**
- Bear **0.40**: growth stalls, dilution continues, 0.37-0.38x.
- Base **0.58**: consensus-like decay, 1.4-1.9x.
- 10x-Bull **0.02**: ~7x by Y3, ~11.5x by Y5.
- Probability-weighted Y5 multiple: 0.40 x 0.38 + 0.58 x 1.94 + 0.02 x 11.51 = **~1.51x**, inside the empirical median band of 1.1-1.8x.

**Adjustment chain, P5_touch** (outside-view anchor from `05_calibration/base_rates.json`: 2.8-7.9% across start dates, typical ~6%, survivor-biased upward):
- Start **6.0%**.
- **x1.3** for extreme realized volatility, which raises the odds of a touch: IBKR 52-week range $2.045-$5.75; de-SPAC close of $16.00 to $2.18 in seven months (yfinance). → 7.8%.
- **x1.5** for verified hypergrowth in *recurring* revenue with operating leverage: TTM revenue +104% (XBRL); Guild members +86% YoY to 2.94M; deferred revenue +94%; Guild S&M 75% → 55% of Guild revenue; 9M-26 operating loss cut from -$92.9M to -$31.5M (Ex-99.1). → 11.7%.
- **x1.15** for ~$10.5M of open-market insider buying, Aug-Nov 2026, at $3.71-$5.33 (Form 4s). → 13.5%.
- **x0.75** for dilution and financing overhang: share-count CAGR +14.5%/yr; April-2026 raise at $2.10; $150M ATM; $30M liquidity covenant vs $45.6M cash; equity of only $10.1M; stock-funded related-party roll-ups (TTS, TCP, pending Homestead and HB LLC). → 10.1%.
- **x0.8** for decelerating growth and structural margin caps: consensus FY27 +25%; Q3 net adds 335K < Q2 390K; theatrical capped at 12 releases a year; royalties ~24% of revenue; **no churn disclosure**; a lower-priced Amazon-distributed competitor. → **8.1%**.
- **P5_touch ≈ 8%.**

**P5_terminal:**
- Anchor ~3% (range 0.9-5.9%) x1.5 (growth) x1.15 (insiders) x0.75 (dilution) x0.8 (deceleration) = 3.1%. No volatility credit, because terminal value needs durable fundamentals.
- **P5_terminal ≈ 3%.**
- Consistency check: the bull scenario (0.02) is the only one ≥5x at Y5. The remaining ~1% is the upper tail of the base distribution (e.g. $1.5B revenue at 4x). So P5_terminal (0.03) ≥ P(bull) (0.02).

**P10_touch:**
- Anchor ~1.2% (range 0.5-2.4%) x1.3 x1.5 x1.15 x0.75 x0.8 = 1.6%. Rounded to **2%**, at the upper end of the band, because touches are vol-sensitive.
- P10_touch (0.02) ≥ P(bull) (0.02) and ≤ P5_touch (0.08). Consistent.

**Against the CIO bar of P5_touch > 50%: FAILS by a wide margin.** Getting to 50% would require believing a ~38% five-year revenue CAGR is the *expected* case. Consensus itself sees +25% next year, and the base rate for sustaining >35% growth for five years from a ~$0.5B revenue base is in the single-digit percent.

---

## 7. Variant perception

- **Consensus is already bullish (on the sell side).** 5 analysts, all Buy/Strong Buy; mean target $8.2, median $9.0, range $6-9 (yfinance, 2026-12-09). The most recent target action is B. Riley raising to $9 on 2026-09-18 (yfinance upgrades_downgrades); Lake Street's $14 initiation dates from 2025-09-22. So "the street hates it" is *not* the variant view. The sell side's own targets imply ~2x, not 5-10x.
- **Bull variant (what consensus may miss).**
  - FY27 consensus revenue of $682.5M (+25%) looks conservative relative to the run-rate. Q3-26 Guild revenue annualizes to ~$462M, and Guild ARR is ~$484M (2.94M x $13.73 x 12, per CFO on the 2026-11-11 call). Members are still compounding (+939K in 9M-26), and theatrical/licensing added $43.4M in Q3 alone.
  - If net adds hold at ~300-400K a quarter and ARPU is stable, FY27 Guild revenue alone could be ~$560-600M. Total revenue would then approach ~$750M, near the top of the $594-764M consensus range.
  - Meanwhile, Guild S&M efficiency gains plus fixed-cost leverage (G&A/R&D/legal at 11.5% of revenue) could make FY27 the first GAAP-profitable year, vs a consensus EPS of -$0.23 from a single analyst.
  - This is an *upside to base*, worth perhaps 2-3x. It is not the path to 5-10x.
- **Bear variant (what bulls under-weight).**
  - S&M is still **58% of revenue** (Q3-26).
  - 9M-26 OCF is largely working capital: +$29.4M of unpaid royalties plus +$32.0M of deferred revenue.
  - Royalty minimums of $41.7M come due in 2028.
  - Churn is undisclosed, ARPU is under pressure from a $8.99 Amazon-channel rival, and members are concentrated in a US faith/family niche.
  - Corporate governance is founder-controlled, with recurring related-party stock deals.
  - The share count has compounded at ~14.5%/yr, and the company issued equity at $2.10 eight months ago.
- **Sell-side detail beyond yfinance aggregates** (individual models, member forecasts, churn estimates): **UNVERIFIED**, not retrieved.

---

## 8. Data gaps and UNVERIFIED items

1. **Guild churn, retention cohorts, CAC payback, and the annual vs monthly mix**: not disclosed. This is the biggest gap; the bull case depends on it.
2. **Option strike distribution at 9/30/26**: the 10-Q does not disclose it. The TSM count uses the 10-K 12/31/25 strike buckets scaled to 29.44M options (estimate; ±1-2M shares).
3. **Pending Homestead share count** (~4.6M implied from "up to $28.2M" at $6.13, plus undefined "Homestead Royalty Shares") and the HB LLC deal size and timing: UNVERIFIED.
4. **Remaining ATM capacity** under the $150M program: UNVERIFIED. The 9M-26 cash-flow statement shows $34.6M of equity issued, of which ~$32.5M net is the April underwritten deal.
5. **Q4-26 results**: not yet reported. Drummer Boy, Hershey and Zero A.D. grosses are partial and web-sourced only. October-November Guild trends: management gave none; a Roth analyst's tracker figure (~65K in 7 days) is UNVERIFIED.
6. **Split of royalties between Guild and theatrical/licensing**: not disclosed, so Guild contribution margin is only an estimate.
7. **Competitor subscriber counts**: Wonder Project's 500K is a single trade report; Great American Pure Flix's 250-350K is dated. Both UNVERIFIED for 2026.
8. **NOL balance and §382 limits after the de-SPAC**: UNVERIFIED (the accumulated deficit of $284.3M is only a proxy).
9. **Hiring trends** (only the 12/31/25 headcount of 290 FT), app-store and customer reviews: UNVERIFIED.
10. **Current BTC value**: marked with the yfinance BTC-USD close of $50,838 (2026-12-09); the company carried it at $25.4M on 9/30/26.
11. **The Stage-1 flag "Dual-class (Yahoo 140M vs SEC 189M)" is resolved.** 140.16M is Class A only; 196.51M is the total of Class A and B. The Yahoo market cap of $885M correctly uses 196.5M.
12. **Stage-1 FCF (-$1.76M TTM) omitted capitalized software.** The corrected TTM FCF is **-$13.4M**.

---

## 9. Sources

**Market data**
- IBKR `get_price_snapshot`, conid 812853295 (SMART, REALTIME): last $4.50, ts 2026-12-09 18:49:29 UTC; 52-week high/low $5.75/$2.045.
- yfinance (fetched 2026-12-09): ANGX `info`, `revenue_estimate`, `earnings_estimate`, `recommendations`, `upgrades_downgrades` and 2-year daily history; peer `info` for NFLX, SPOT, GAIA, CURI, ROKU, WBD, DIS, IMAX and PSKY; BTC-USD.

**SEC EDGAR** (CIK 1865200)
- 10-Q Q3-26: accn 0001865200-26-000100 (2026-11-10), https://www.sec.gov/Archives/edgar/data/1865200/000186520026000100/angx-20260930x10q.htm
- 8-K Q3-26 Ex-99.1: accn 0001865200-26-000098 (2026-11-10), https://www.sec.gov/Archives/edgar/data/1865200/000186520026000098/angx-ex99d1.htm
- 8-K Q2-26 Ex-99.1: accn 0001865200-26-000068 (2026-08-04)
- 10-K FY25: accn 0001865200-26-000020 (2026-03-12), https://www.sec.gov/Archives/edgar/data/1865200/000186520026000020/angx-20251231x10k.htm
- 8-K credit-facility amendment ($30M liquidity covenant): accn 0001865200-26-000016 (2026-02-23)
- 8-K $150M ATM: accn 0001104659-25-118883 (2025-12-05); 424B5 accn 0001104659-25-118876
- 424B5 underwritten offering (16.445M shares at $2.10): accn 0001104659-26-042149 (2026-04-13); terms per 10-Q Note 7
- 8-K Second A&R TCP merger agreement: accn 0001104659-26-112974 (2026-10-02)
- S-4/A (Homestead $28.2M and HB LLC $6.3M term sheets): accn 0001104659-26-096126 (2026-08-14)
- Form 4s: 0001865200-26-000074, -000075, -000079, -000080, -000081, -000083, -000085, -000087, -000102 (purchases); -000050, -000052 (gifts); -000104 to -000114 (RSU settlements)
- SEC XBRL companyfacts via the Stage-1 pack `01_screen/data/shortlist_enriched/ANGX.json` (fetched 2026-12-09)

**Web**
- Q3-26 webinar transcript (2026-11-11): https://www.earningswhispers.com/transcript/ANGX/Q32026
- Q3-26 analysis (Earnings Whispers via Finviz, 2026-11-11): https://finviz.com/news/421077/angel-studios-doubles-revenue-on-a-theatrical-hit-but-a-slower-guild-engine-and-unraised-guidance-temper-the-inflection-story
- Quiver Quant (2026-11-10): https://www.quiverquant.com/news/Angel+Studios+%28ANGX%29+Stock+Falls+on+Q3+2026+Earnings
- Q3-26 press release mirror: https://www.morningstar.com/news/business-wire/20261110251735/angel-reports-third-quarter-2026-results
- Drummer Boy box office: https://www.the-numbers.com/movie/Drummer-Boy-(2026) and https://www.koimoi.com/box-office/drummer-boy-north-america-box-office-makes-history-for-angel-studios-with-3rd-biggest-live-action-debut-ever/ and https://fictionhorizon.com/angel-studios-drummer-boy-wins-over-moviegoers-with-an-impressive-cinemascore/
- David (2025): https://www.the-numbers.com/movie/David-(2025)
- Wonder Project: https://www.aol.com/articles/wonder-project-subscription-offering-pulls-170000381.html, https://www.thewrap.com/wonder-project-subscription-service-pricing-launch/, https://www.morningstar.com/news/pr-newswire/20261001da61486/young-washington-now-available-on-wonder-projects-subscription-service
- Great American Pure Flix: https://wikipedia.com/wiki/Pureflix
- Faith theatrical competition: https://www.hallels.com/articles/34904/20260223/i-can-only-imagine-2-debuts-at-3-at-box-office.htm and https://www.washingtontimes.com/news/2025/dec/17/hollywood-found-god-faith-based-entertainment-experiencing-revival/
- Fablehaven 2027: https://www.angel.com/press/release/angel-studios-to-produce-and-distribute-fablehaven-slated-for-2027-release
- Third-party bull note (paywalled; teaser only, 2026-05-12): https://guardianresearch.substack.com/p/5x-from-here-angx

**Calibration**
- `05_calibration/base_rates.json` (computed 2026-12-09)
