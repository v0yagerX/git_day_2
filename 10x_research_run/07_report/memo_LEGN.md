### 2. LEGN - Legend Biotech Corporation (research memo: Kill, not on the watchlist; does not meet the >50% bar)

**This is a research memo (Kill; not on the watchlist), not a buy recommendation.** The reconciliation explains why it is not Watchlist Only (`resolve_LEGN.md`). The final verdict is **Kill** for the 5-10x mandate: reconciled P5_touch is **3.5%** against the >50% CIO bar, and the reconciled base case is **1.21x P0** at Year 5 (`07_report/resolve_LEGN.md`). LEGN ranks #2 of 12 on reconciled P5_touch, but ranks 2-11 lie within ~1.5 points and judges applied the survivorship haircut inconsistently (LEGN's chain has none; with it LEGN would be ~2.7%), so the rank is not meaningful. It says the other names are weaker, not that LEGN is a 5x candidate.

**Reference price and scale.**
- **P0 = $17.02 per ADS** (1 ADS = 2 ordinary shares): IBKR `get_price_snapshot`, conid 425569443 (SMART, REALTIME), last-trade ts 1796849996 = 2026-12-09 20:59:56 UTC, bid/ask 17.00/17.08. I re-queried it for this memo and IBKR returned the same print.
- **5x = $85.10; 10x = $170.20.** Basic market cap is $3.30B. EV ex-leases is about $2.49B: $852.5M of cash and time deposits, less the $44.1M Janssen advance (Q3-26 6-K, 2026-09-30, via resolve).

#### Core variant perception

**The bull's variant view** (`02_dossiers/LEGN_bull.md` s.7) is that the market is extrapolating one soft US quarter. It prices Legend's 50% of Carvykti at ~1.8x TTM EV/Sales, while Carvykti did ~$710M of Q3-26 net trade sales (NTS: J&J-booked sales on a 100% basis), +36% YoY. The bull's underpriced positives:
- 2L/3L patients rose to 50% of US apheresis (29% in Q1-25), and NCCN now prefers CAR-T where it is viable.
- The Janssen advance is down to $44.1M, so Legend's profit share turns to cash in 2027.
- Ex-US collaboration revenue grew 30% QoQ in Q3-26.
- Carvykti is the first CAR-T with an overall-survival benefit in RRMM (Q3-26 MD&A).
- EV is under a third of the $7.8B Gilead paid for Arcellx, and the sell-side mean target of $40.93 is ~2.4x P0.

**The reconciled verdict: the view holds only partly, and it does not reach 5x.** The bear won rulings 1, 2 and 4-7; ruling 3 was split (resolve).
- **The "profitability inflection" came from one-offs:** a $56.0M milestone in Q2-26 and an SBC forfeiture reversal in Q3-26. Underlying TTM operating income is **-$44.9M**, and 9M-26 FCF is **-$20.5M** even with the milestone included.
- **US collaboration revenue stalled** at $236.0M (Q2-26) to $236.1M (Q3-26), just ahead of Gilead/Kite's anito-cel PDUFA on 2026-12-23.
- **Even the bull's sales path is only about 2x:** it is worth 1.66x at 10x EBIT or 1.89x at 12x (resolve sensitivities).
- **5x is above the stock's history:** $85.10 is above the $76.50 all-time-high close (2023-07-28), and LEGN's best 5-year forward touch since its IPO is 3.25x.

#### Verified 5x/10x math bridge

**Common inputs** (all from the reconciliation's judge model, `model.py`, cited in resolve): P0 $17.02; start net cash $808.4M ($852.5M less $44.1M; $123.3M of leases excluded); start diluted shares 200.15M ADS (Q3-26 IAS-33 diluted 400.3M ordinary). Legend takes 49.75% of NTS plus $40M a year of other licence revenue. Tax is 23% (21% bull), FCF is 85% of net income, and interest is 3% on net cash.

| Row | Bear Y3 (FY29) | Bear Y5 (FY31) | Base Y3 (FY29) | **Base Y5 (FY31)** | Bull Y3 (FY29) | Bull Y5 (FY31) |
|---|---|---|---|---|---|---|
| Carvykti NTS (100%) | $3.12B | $2.82B | $3.59B | **$3.81B** | $5.00B | $6.16B |
| Legend revenue | $1.59B | $1.44B | $1.83B | **$1.94B** | $2.53B | $3.10B |
| EBIT / operating margin | $0.12B / 7.6% | $0.02B / 1.5% | $0.28B / 15.2% | **$0.29B / 15.1%** | $0.65B / 25.8% | $0.97B / 31.1% |
| Net income / FCF | $0.12B / $0.10B | $0.04B / $0.04B | $0.24B / $0.20B | **$0.26B / $0.22B** | $0.54B / $0.46B | $0.82B / $0.69B |
| Diluted ADS (dilution assumption) | 215.5M (+2.5%/yr) | 226.5M (+2.5%/yr) | 215.5M (+2.5%/yr) | **226.5M (+2.5%/yr)** | 212.4M (+2.0%/yr) | 221.0M (+2.0%/yr) |
| Exit multiple → EV | 1.0x EV/Sales → $1.59B | 1.0x EV/Sales → $1.44B | 10x EBIT → $2.78B | **10x EBIT → $2.93B** | 16x EBIT + $2B pipeline → $12.45B | 16x EBIT + $2B pipeline → $17.47B |
| Net cash | $1.08B | $1.18B | $1.30B | **$1.74B** | $1.66B | $2.94B |
| Implied price / **multiple of P0** | $12.39 / **0.73x** | $11.57 / **0.68x** | $18.93 / **1.11x** | **$20.65 / 1.21x** | $66.42 / **3.90x** | $92.34 / **5.43x** |

**Where each column comes from.**
- **Base:** every row is from the "Resolved base case" table in `07_report/resolve_LEGN.md`.
- **Bear Y5:** NTS ~$2.8B, the 1.0x EV/Sales basis, $1.18B of net cash and $11.57 / 0.68x are from the resolve sensitivity table. The other rows are from the judge model's bear path, re-run by me on 2026-12-09.
- **Bear Y3:** the same path at 1.0x EV/Sales (my arithmetic). Cross-check: the bull dossier's bear Y3 of $12.52 is 0.74x at this P0 (`LEGN_bull.md` s.5).
- **Bull:** the resolve "corrected bull" (CARTITUDE-5 positive in 2027, frontline label in 2028, GM up to 64%, 21% tax, 16x EBIT plus a $2B pipeline credit) gives 5.43x. Y3 and the detail rows are from the judge-model re-run, consistent with resolve's "~4x by FY29" and the red-team's $67.75 / $94.35 (`LEGN_bear.md` s.5.2).
- **The bull dossier's own "10x-bull"** reached 9.32x (NTS $7.0B, 20x EBIT plus $5B of pipeline, at P0 $16.84); the reconciliation rejected both its NTS path and its multiple (rulings 2 and 5).
- **Scenario weights** (resolve) are Bear 0.38 / Base 0.55 / Bull 0.07, for an expected Y5 multiple of **1.30x** (~5.4% a year).

**What must be true for 5x ($85.10).** About $19.3B of Year-5 equity needs FY31 EBIT of **$1.10B at 16x** ($0.88B at 20x, $1.76B at 10x), against a base of $0.29B and an underlying TTM loss of $44.9M. That means a positive CARTITUDE-5 PFS readout in 2027, a 2028 frontline label, NTS of ~$5.0B by FY29 and ~$6.2B by FY31 (~2.4x TTM NTS of $2.52B), GM ~64%, no material share loss to anito-cel or J&J's Tec+Dara, and a 16x + $2B rating. The alternative is a take-out at ≥$85.10/ADS: at least $17.0B of diluted equity, ~2.2x the $7.8B Arcellx price.

**What must be true for 10x ($170.20).** About $37B+ of equity on ~220M ADS needs Carvykti NTS of $8B+ by FY31 (~3.2x TTM and above management's "$5B+" peak), GM ≥65%, 20x EBIT and ≥$5B credited to an in-vivo platform J&J can co-own (`LEGN_bull.md` s.5). The alternative is a take-out at ≥~$34B, more than 4x Arcellx. No reconciled scenario reaches 10x.

#### Key bear counterarguments

1. **The earnings are low quality.** Underlying TTM operating income is -$44.9M without the $56.0M milestone and the ~$24M SBC credit. 9M-26 FCF is -$20.5M after the $46.6M collaboration-asset prepayment and $7.5M of lease principal. The 9M-26 tax rate is 41% because the PRC advance pricing agreement is unsigned (resolve rulings 1, 4 and 6).
2. **The US has plateaued, and the partner competes.** US collaboration revenue is flat QoQ ($236.0M to $236.1M) and up only 19% YoY. J&J owns 100% of Tec+Dara (approved 2026-03-05 for patients with ≥1 prior line; via the bull, not re-fetched) but only 50% of Carvykti. J&J can terminate on 180 days' notice (20-F per the red-team; not re-verified). Management calls 2027 consensus the "higher end" of its scenarios (secondary transcript).
3. **A funded challenger is arriving.** Anito-cel's PDUFA is 2026-12-23, after Gilead paid $7.8B for Arcellx with a CVR that pays on ≥$6.0B of cumulative anito-cel sales through YE2029. Arlo-cel's pivotal trial was positive, and in-vivo BCMA programs are in the clinic. Precedent: Abecma lost share, and BMS bought its 50% partner 2seventy for $5/share (`LEGN_bear.md` s.3).
4. **A structural value ceiling.** 5x sits above the all-time high. Legend has 50% economics on one partner-controlled asset, with composition-of-matter protection to 2036-37. The closest analog, INCY, trades at 9.8x EV/EBITDA (resolve ruling 5).
5. **Supply, governance and dilution.** GenScript holds ~45% and has deconsolidated Legend. AquaPoint's liquidators control 15.1M ADS, ~7.8% of ADS outstanding (resolve Error 6). There were two CEO changes in 2026 and an equity sale at $29.35 in June. RSUs were 13.2M at 2026-03-31, and a 19.1M-share S-8 pool was added; the model uses 2.5%/yr dilution.

**Does the upside justify the risk?**
- **At the CIO bar, no.** P5_touch is 3.5% against >50%. Only the ~7% CARTITUDE-5 path reaches ~5x, and only by FY31.
- **At a 2x bar held to the end of Year 5 ($34.04 on 2031-12-09), still no.** That needs ~$7.7B of equity and $0.50-0.60B of FY31 EBIT at 12x-10x (my arithmetic), against a base of $0.29B. The bull's NTS path at 12x stops at 1.89x, so only the 7% bull scenario clears 2x: P(terminal ≥2x) is about 7-10%. The probability-weighted outcome is 1.30x, ~5.4% a year.
- **At a 2x touch bar, it is marginal and still below 50%.** The stock traded at $37.50 in the past 52 weeks (IBKR via the bull, 2.2x P0) and sold equity at $29.35 in June, and a 100% take-out premium is exactly $34.04. But the GBM the analysts used for their 5x cross-check (σ 58%, μ 8%; I reproduced their 13.6%) gives **48.5%** for a 2x touch, and that is an upper bound because it ignores the value ceiling. I did not calibrate a P2_touch.

#### Three falsifiable kill criteria

These are the red-team's K1-K3, which the reconciliation keeps as the monitoring criteria. Any trip confirms the Kill.

| # | KPI (from SEC filings) | Kill threshold | Window |
|---|---|---|---|
| K1 | US collaboration revenue: 6-K note 3, line "United States of America" (= 50% of US NTS). Q4-26 = FY26 20-F total less 9M-26 of $688.5M (Q1 $216.4M + Q2 $236.0M + Q3 $236.1M). | **≤ $245.0M in both Q4-26 and Q1-27**, i.e. under ~4% growth on Q3-26's $236.1M | Q4-26 (FY26 20-F, ~Mar-2027) and Q1-27 (6-K, ~May-2027) |
| K2 | Carvykti NTS for H1-2027: Q1-27 + Q2-27 as stated in Legend's earnings PRs | **< $1.40B** (under +11.6% on H1-26's $597M + $657M = $1,254M) | By the Q2-27 6-K (~Aug-2027) |
| K3 | CARTITUDE-5 topline (J&J/Legend PR or 6-K) | **No announcement that the PFS primary endpoint was met by 2027-12-31** | Q1-Q4 2027 |

**Re-rating trigger (resolve).** Revisit only if CARTITUDE-5 meets its PFS endpoint **and** US collaboration revenue exceeds ~$260M per quarter by mid-2027.

#### Catalyst calendar

| Date | Event | KPI to watch |
|---|---|---|
| 2026-12-12 to 12-15; investor webcast 2026-12-13 | ASH 2026 (7 Legend presentations) | LB2501 in-vivo CD19/CD20 first-in-human data; whether J&J shares the economics ("subject to the collaboration", secondary source) |
| 2026-12-23 | Anito-cel (Gilead/Kite) PDUFA, 4L+ RRMM | Approval and label: any delayed-neurotoxicity or parkinsonism language, compared with Carvykti's warnings |
| ~Mar-2027 (UNVERIFIED; FY25 results came 2026-03-10) | FY26 20-F / Q4-26 results | K1 first leg; FY27 NTS outlook vs "double-digit"; year-end RSU count |
| ~Mar-2027 (UNVERIFIED) | Three-year life of F-3ASR 333-278050 (effective 2024-03-19) ends | A new shelf or any ATM sales agreement, as a dilution signal |
| ~May-2027 (UNVERIFIED) | Q1-27 6-K | K1 second leg; first full anito-cel launch quarter; collaboration GM vs the 56% watch line |
| By 2027-09-30 | Janssen advance ($44.1M) fully recouped (note 10: "within the next 12 months") | Operating cash flow positive without the non-cash debt offsets |
| ~Aug-2027 (UNVERIFIED) | Q2-27 6-K | K2 (H1-27 NTS < $1.40B?); US collaboration revenue vs the ~$260M re-rating line |
| 2027, event-driven (UNVERIFIED; "soonest 2027", secondary transcript) | CARTITUDE-5 frontline PFS topline | K3; the only route to the bull scenario |
| ~Nov-2027 and ~Dec-2027 (UNVERIFIED) | Q3-27 6-K; ASH 2027 | US trend after three anito-cel quarters; LB2501/LB2505 updates (LB2505 first patient dosed 2026-11-30) |
| ~2028 (UNVERIFIED) | BMS arlo-cel phase 3 in 1-3 prior lines (`LEGN_bear.md` s.3.4) | A GPRC5D CAR-T moving into earlier lines |

#### Probability

**P5_touch / P5_terminal / P10_touch:** Bull (`02_dossiers/LEGN_bull.md` s.6) 6.5% / 4.0% / 1.5%; Red-team (`03_redteam/LEGN_bear.md` s.8) 3.0% / 1.5% / 0.4%; **Reconciled (`07_report/resolve_LEGN.md`) 3.5% / 2.0% / 0.5%**.

**Reconciled adjustment chain:** 6.0% anchor (`base_rates.json` typical for $150M-$5B starts, survivor-biased upward) → x1.2 for realized volatility of 77% (1y) / 58% (3y) = 7.2% → x0.5 for the value ceiling (5x above the all-time high; base 1.21x) = 3.6% → x0.8 for competition (US flat QoQ; anito-cel PDUFA) = 2.88% → x0.9 for governance and supply (CEO change; June raise at $29.35; GenScript ~45%) = 2.59% → x1.3 for the dated binary (CARTITUDE-5; short interest 15.7% of float) = 3.37% → x1.05 for a take-out of ≥$17.0B = **3.5%**.

**Consistency checks:** bull 0.07 x 0.45 + base 0.55 x 0.005 ≈ 3.4%, matching the chain. P5_terminal = 0.07 x 0.30 ≈ 2.1% (resolve: ~2%) ≤ P(bull). P10_touch 0.5% ≤ P5_touch.
