# LEGN (Legend Biotech Corporation): Stage-4 Reconciliation (CIO desk)

## Header

| Field | Value |
|---|---|
| Ticker | LEGN (Nasdaq ADS; 1 ADS = 2 ordinary shares. The Q3-26 6-K note 11 describes the June-2026 deal as 7,700,000 ADS = 15,400,000 ordinary shares.) |
| **P0** | **$17.02 per ADS**. Source: IBKR `get_price_snapshot`, conid 425569443 (SMART), status REALTIME, last-trade ts 1796849996 = **2026-12-09 20:59:56 UTC**. Bid/ask 17.00/17.08, prior close 16.88, +0.83% on the day. |
| 5x / 10x P0 | **$85.10 / $170.20 per ADS**. 5x is about $17.0B of diluted equity (200.15M ADS x $85.10). |
| Scale at P0 | Market cap (basic) $3.30B (193.97M ADS; yfinance `sharesOutstanding` 193,969,017). EV ex-leases is about $2.49B after cash and time deposits of $852.5M and the Janssen advance of $44.1M (Q3-26 6-K balance sheet, 2026-09-30). |
| Date | 2026-12-09 |
| Inputs reconciled | `02_dossiers/LEGN_bull.md` (P5_touch 0.065), `03_redteam/LEGN_bear.md` (P5_touch 0.030), and the Stage-1 pack `01_screen/data/shortlist_enriched/LEGN.json` (stale at YE25; see Errors) |

**Bottom line.** Bull and bear already agree that LEGN fails the >50% bar. The real dispute is how badly it fails, and whether the "profitability inflection" and the take-out optionality deserve credit. On the decision-relevant facts the bear wins most points. My final P5_touch is **3.5%**. Verdict: **Kill**.

---

## Contradictions resolved

| # | Issue | Bull position | Bear position | Ruling | Primary evidence (fetched by me today unless marked) |
|---|---|---|---|---|---|
| 1 | **Quality of the "profitability inflection"** (drives the bull's x1.4) | Q2/Q3-26 operating income of $57.7M / $46.8M is a verified inflection, worth x1.4 | Mostly one-offs. Underlying TTM operating income is -$44.9M; underlying Q3 margin is ~6% | **BEAR** (verified) | Q2-26 6-K: license revenue includes "milestones of $56.0 million achieved under the Janssen Agreement"; Q2 operating income 57.7, so ex-milestone it is +1.7. Q3-26 6-K: operating income 46.8; SBC **-9.6** in Q3 vs +27.1 for 9M (so Q1+Q2 = 36.7, about 18.4 per quarter); admin expense fell $19.9M "primarily driven by... forfeiture of certain unvested equity awards and the resulting reversal". Normalising Q3 SBC to the run-rate gives Q3 underlying operating income of about **$18.9M (5.2%)**. The bear's $24M transcript figure gives $22.8M (6.3%). TTM = Q4-25 -19.6 (FY25 XBRL -136.5 less 9M-25 -116.9) + 9M-26 54.7 = 35.1. Less 56 and 24 = **-44.9**. |
| 2 | **US demand trajectory and NTS path to FY31** | +15/+12/+10/+7/+5% to $4.29B NTS. The 2L/3L mix shift and NCCN referral guidance support it. | +13/+10/+7/+4/+2% to $3.81B. US has stalled; anito-cel arrives. | **BEAR** (verified) | US collaboration revenue (= 50% of US NTS; 6-K note 3): Q2-26 **$236.0M**, Q3-26 **$236.1M**, so **+0.04% QoQ**. YoY is +31.7% in Q2 and +19.4% in Q3 (Q2-25 179.2, Q3-25 197.8). Ex-US collaboration revenue: Q1 82.0, Q2 90.1, Q3 117.1 (+30% QoQ). Total collaboration revenue +8.3% QoQ. Q3 NTS "approximately $710 million", +36% (6-K MD&A). Anito-cel BLA PDUFA **2026-12-23** (Gilead/Kite PR 2026-11-04, via web search). yfinance consensus FY27 Legend revenue is $1,679M (+17.6%); management calls this the "higher end" (secondary transcript). The bull's FY28-29 +12%/+10% ignores a launched, Gilead-funded competitor. The bear path is still +41% over five years. |
| 3 | **Diluted share count and dilution rate** | 200.15M ADS (IAS-33 diluted). Options 3.597M at WAEP $11.769/ord, "mostly OTM". RSUs 6.544M. 2.0%/yr. | Options in the money (WAEP $4.03). RSUs 13.2M. Fully loaded ~215M ADS. 2.5%/yr. | **SPLIT** (verified): bull on the starting count, bear on the RSU overhang and the rate | Q3-26 6-K: diluted weighted-average shares **400.3M ord = 200.15M ADS**. The bear's own re-derivation (201-202M ADS) agrees within 1%. 424B5 (2026-06-18): **13,202,935 RSUs** and 3,311,676 options at WAEP $4.03 at 2026-03-31, so the bear is right that the RSU count doubled. 20-F XBRL: 3,597,000 options at WAEP **$11.769** at 2025-12-31, so the bull reported the audited figure correctly. The two option figures cannot both hold (see Errors) and are immaterial (<0.5% of shares). Issued shares rose 369,886,369 to 387,938,033 in 9M-26, of which 15.4M was the June offering. Non-offering issuance was **2.65M ord (~0.7% in 9 months)**. SBC of ~$70M/yr at $8.51/ord implies ~2.1%/yr gross. I adopt **2.5%/yr** because equity was raised in June 2026 ($211.6M net at $29.35/ADS; greenshoe "expired unexercised") and a new 19.1M-share pool was registered on the S-8 (not re-fetched). Effect vs 2.0% is about 2.4% on Year-5 value. |
| 4 | **Cash-flow quality** | Adjusted TTM FCF ≈ +$9M once the $196.1M non-cash debt offsets are added back | 9M-26 FCF ≈ -$20.5M after also deducting the $46.6M collaboration-asset prepayment and $7.5M lease principal | **BEAR** (verified) | Q3-26 6-K cash-flow statement: OCF -141.9, non-cash repayment of debt 196.1, PP&E -20.6, "prepayment to collaborator for collaboration assets" -46.6, lease principal -7.5. So -141.9 + 196.1 - 20.6 - 46.6 - 7.5 = **-20.5**, and that still includes the $56M milestone. The bull disclosed the $46.6M but left it out of FCF. Agreed by both: the Janssen advance has only $44.1M left (note 10: "would be recouped by Janssen within the next 12 months"), so profit share turns to cash in 2027. |
| 5 | **Exit multiple, Year 5** | 12x EV/EBIT base; 20x + $3-5B pipeline in the bull case | 10x base; 16x + $2B in the bull case | **BEAR** (verified peer set) | yfinance `info`, 2026-12-09, EV/EBITDA: INCY 9.8x, HALO 12.0x, NBIX 15.2x, EXEL 15.5x, UTHR 15.9x, BMRN 18.7x (matches the bull's table). INCY is the closest analog (a single franchise nearing LOE) and trades at 9.8x **EBITDA**. In FY31 the resolved base has LEGN growing +2%, on 50% economics, with composition-of-matter life to 2036-37 (20-F per both sides; not re-fetched) and a partner that also sells a 100%-owned competing regimen. 10x EBIT is fair for that. At 12x the base becomes 1.37x, which does not change the verdict. |
| 6 | **Gross margin and tax** | Collaboration GM 60-61% (base) and 63-65% (bull); tax 18-20% | GM 59-60%; tax 23% | **BEAR** (verified; low materiality) | Collaboration GM, my calculation from 6-Ks: Q2-25 56.8%, Q3-25 56.8%, Q1-26 41.2%, Q2-26 58.3%, Q3-26 58.4%. That is +1.6pp YoY on +35% collaboration growth, so leverage is slow. 9M-26 tax is $21.2M on $51.8M pre-tax (41%). Q2-26 6-K: PRC advance pricing agreement "not yet been executed". |
| 7 | **Take-out optionality** | x1.3: J&J is the natural buyer; Gilead paid $7.8B for Arcellx | x1.05: only bids ≥5x P0 count; the 2seventy precedent was at depressed prices | **BEAR** (arithmetic mine; deal values not re-verified) | A bid only counts at ≥$85.10/ADS, i.e. ≥**$17.0B** diluted equity (my arithmetic). That is ~2.2x the $7.8B Arcellx price both sides cite from Gilead PRs (not re-fetched), and it would be paid for the *other half* of a product whose US sales just went flat QoQ. A normal 50-100% premium to P0 gives $25-34. Small credit only. |

**Notes on the rulings**
- **Where the bull is right.** Three points survive.
  - The cash-conversion step-up in 2027 is real (the remaining advance is $44.1M).
  - The balance sheet is real: $852.5M of cash and time deposits against $44.1M of debt-like advance.
  - The clinical franchise is real: the Q3-26 6-K MD&A states cilta-cel "is the first CAR-T cell therapy to demonstrate overall survival benefit when compared to standard therapies in patients with RRMM".
  - None of these closes the gap to 5x.
- **Where the bear overreaches.**
  1. Calling the bull's option data "wrong". The bull's figure is the audited 20-F number.
  2. Calling the US "stalled" on one flat quarter. YoY US is still +19%, and ex-US +30% QoQ kept total collaboration revenue up 8% QoQ.
  3. The pre-mortem's ~$4 outcome. That is a tail scenario, not the bear-case centre (~0.7x).
- **New since both reports** (web search, 2026-12-09):
  - Legend announced first patient dosed in an investigator-initiated trial of **LB2505** (BCMA in-vivo CAR-T, China) on 2026-11-30.
  - Legend hosts an ASH investor webcast on 2026-12-13 covering CARVYKTI and LB2501.
  - Both are early optionality. Neither has a disclosed economic split, and per the call LB2501 is subject to the J&J collaboration (secondary source).

---

## Errors found

1. **Bear: "Options: bull misstated / Wrong" is overclaimed.** The bull's 3.597M options at WAEP $11.769 is the 20-F XBRL value at 2025-12-31 (`NumberOfOutstandingShareOptions` 3,597,000; `WeightedAverageExercisePriceOfShareOptionsOutstanding...` 11.769). The 424B5's 3,311,676 at $4.03 (2026-03-31) cannot be reconciled with it.
   - Aggregate strike would fall from $42.3M to $13.3M while the option count fell by only 0.29M.
   - That would require the removed options to carry a ~$100/ord strike. The highest annual grant WAEP was $31.41 (FY24 XBRL).
   - 9M-26 exercises were 726,462 shares for $1.2M of proceeds (~$1.65/ord), which would *raise* the WAEP, not lower it.
   - One of the filings uses a different basis or is in error. The bear relied on the unreconciled one. Impact on shares is <0.5%.
2. **Bull: stale RSU count.** The bull quoted 6.544M (YE25) when the 424B5 shows 13,202,935 at 2026-03-31. The bull's math was not contaminated, because it used the Q3-26 IAS-33 diluted count (400.3M ord), which already includes the RSUs.
3. **Bull: "adjusted TTM FCF ≈ +$9M" understates cash burn.** It omits the $46.6M collaboration-asset prepayment (investing) and $7.5M of lease principal (financing), both verified in the Q3-26 6-K, and includes the non-recurring $56M milestone.
4. **Bull: x1.4 "verified profitability inflection" contradicts its own table.** The bull's section 1 states ex-one-off TTM operating margin is -3.4%. A multiplier above 1 is not supported by its own numbers.
5. **Bear: best 5-year forward multiple.** The bear states 3.11x (start 2021-03-09). My recomputation from yfinance auto-adjusted daily closes (max close within 1,826 days of each start) gives **3.25x from 2021-03-04**. Minor, and the direction is unchanged: LEGN has never 5x'd in any 5-year window.
6. **Bear: AquaPoint framing.** "16.6% of float" divides a ≥5% holder's stake (15.1M ADS) by yfinance `floatShares` (91.0M), which normally *excludes* large holders. As a share of ADS outstanding it is ~7.8%. The overhang is real but the percentage is overstated. (I did not re-verify the AquaPoint stake.)
7. **Stage-1 pack (`LEGN.json`) is stale.**
   - It shows debt of $319.1M, which was the YE25 Janssen advance. It is now **$44.1M** (Q3-26 6-K).
   - Its cash figure omits time deposits: 901.9 cash at YE25 vs 460.7 cash + 391.8 deposits now.
   - Its quarterly `RevenueFromContractsWithCustomers` series captures only part of revenue, so the YoY values (-39%, -62%, +94%) are artifacts. Both analysts flagged this correctly.
8. **P0 drift.** Bull P0 was $16.84 and bear $16.87; my P0 is **$17.02** (20:59:56 UTC). The 5x hurdle is therefore $85.10, not $84.20 or $84.35.
9. **Arithmetic checks that passed (no error).**
   - TTM revenue $1,358.5M.
   - Underlying TTM operating income -$44.9M.
   - US Q3 NTS ≈ $472M (+19%).
   - Bull chain 6.0 → 6.63%; bear chain 6.0 → 3.08%.
   - Bear 9M FCF -$20.5M.
   - Net cash $808.4M.

---

## Resolved base case (Year 5 = FY2031)

**Model** (`/tmp/claude-0/s/834364320345/scratchpad/LEGN/judge/model.py`):
- FY26E NTS $2.70B (Q1-Q3 $1,964M per the company PRs, plus ~$740M for Q4 implied by the yfinance Q4 revenue consensus of $375.7M).
- NTS growth +13/+10/+7/+4/+2% (ruling 2).
- Legend share 49.75% of NTS, plus $40M of other license revenue.
- Collaboration GM 59% in FY27 and 60% thereafter (ruling 6).
- Opex $0.78/0.80/0.83/0.85/0.88B (the Q3-26 run-rate ex-credit is about $0.76B: R&D 95.3 + admin 14.8 + S&D 55.0 + 24 credit, per quarter).
- Tax 23%. Interest at 3% on net cash. FCF = 85% of net income.
- Start net cash $808.4M (Q3-26 6-K: 852.5 - 44.1; leases of $123.3M excluded).
- Start diluted shares 200.15M ADS, growing 2.5%/yr (ruling 3).
- Exit at 10x EV/EBIT (ruling 5).

| Row | FY2029 (Y3) | **FY2031 (Y5)** |
|---|---|---|
| Carvykti NTS (100%) | $3.59B | **$3.81B** |
| Legend revenue | $1.83B | **$1.94B** |
| EBIT / operating margin | $0.28B / 15.2% | **$0.29B / 15.1%** |
| Net income / FCF | $0.24B / $0.20B | **$0.26B / $0.22B** |
| Diluted ADS | 215.5M | **226.5M** |
| Exit multiple → EV | 10x → $2.78B | **10x → $2.93B** |
| Net cash | $1.30B | **$1.74B** |
| Equity value | $4.08B | **$4.68B** |
| **Price / multiple of P0 ($17.02)** | **$18.93 / 1.11x** | **$20.65 / 1.21x** |

**Sensitivities (Y5).**

| Case | Price / multiple of P0 |
|---|---|
| 12x exit | $23.24 / 1.37x |
| Bull's NTS path ($4.30B) at 10x | $28.19 / 1.66x |
| Bull's NTS path at 12x | $32.09 / 1.89x |
| Bear scenario (NTS falling to $2.8B, 1.0x EV/Sales + $1.18B cash) | ~$11.57 / 0.68x |
| Corrected bull (CARTITUDE-5 positive, NTS $5.0B FY29 / $6.2B FY31, GM 64%, 21% tax, 16x EBIT + $2B pipeline) | $92.34 / **5.43x** |

**What 5x needs at Y5** ($85.10 x 226.4M ADS ≈ $19.3B equity, with ~$1.7B net cash): EBIT of **$1.76B at 10x, $1.46B at 12x, $1.10B at 16x, or $0.88B at 20x**. Compare a resolved-base FY31 EBIT of $0.29B and an underlying TTM operating result of -$44.9M.

**Scenario weights.** Bear 0.38 / Base 0.55 / Bull 0.07.
- Bull is held at 0.07 because CARTITUDE-5 is a genuine dated binary on a product with a verified OS benefit.
- Bear is raised from the bull's 0.35 because US collaboration revenue was flat QoQ (verified) and anito-cel's PDUFA is in 14 days (verified).
- Expected Y5 multiple = 0.38 x 0.68 + 0.55 x 1.21 + 0.07 x 5.43 = **1.30x**.

---

## Final probabilities and chain

**Anchor.** `05_calibration/base_rates.json` ($150M-$5B starts, survivor-biased upward): P(touch ≥5x in 60 months) 2.8-7.9%, typical ~6%. P(touch ≥10x) 0.5-2.4%. P(terminal ≥5x) 0.9-5.9%.

| Step | Factor | Running P5_touch | Verified, name-specific reason |
|---|---|---|---|
| Anchor | | 6.0% | base_rates.json, typical value |
| Volatility | x1.2 | 7.2% | Realized volatility 77% (1y) and 58% (3y) from yfinance daily closes, computed today. This mechanically raises touch odds. (The bull's x1.4 bundled volatility with the profitability inflection, which ruling 1 rejects.) |
| Fundamental ceiling | x0.5 | 3.6% | 5x ($85.10) is above the all-time-high close ($76.50, 2023-07-28, yfinance). The best 5-year forward touch since the IPO is 3.25x. The resolved base is 1.21x. 5x needs ≥$1.1B EBIT at 16x vs underlying TTM -$44.9M. |
| Competition | x0.8 | 2.88% | US collaboration revenue flat QoQ ($236.0M → $236.1M, 6-Ks). Anito-cel PDUFA 2026-12-23 (Gilead PR). The partner's 100%-owned Tec+Dara 2L approval (2026-03-05; FDA via the bull, not re-fetched). |
| Governance / supply | x0.9 | 2.59% | CEO change (Q3-26 6-K: "Appointed Ingrid Zhang as CEO"). June-2026 raise at $29.35 with the greenshoe "expired unexercised" (6-K note 11). GenScript ~45%. Softer than the bear's x0.85 because the AquaPoint float share is overstated (Error 6). |
| Dated binary and convexity | x1.3 | 3.37% | CARTITUDE-5 frontline readout, event-driven, "soonest 2027" (secondary). ASH LB2501 data and investor event 2026-12-13. LB2505 first patient dosed 2026-11-30. Short interest 15.7% of float (yfinance). This is the bull path's entry ticket and is not double counted: the x0.5 ceiling prices the base path only. |
| Take-out ≥5x | x1.05 | **3.5%** | A bid needs ≥$17.0B of equity, >2x the Arcellx price. |

**Scenario consistency.**
- Bull: 0.07 x P(touch | bull) 0.45 = 0.0315. The corrected bull is only 5.4x by FY31 and ~4x by FY29.
- Base: 0.55 x 0.005 = 0.0028 (spike only).
- Bear: 0.38 x 0 = 0.
- Total ≈ **0.034**, which matches the chain at 0.035.

| Probability | Bull dossier | Red-team | **Final (judge)** | Check |
|---|---|---|---|---|
| **P5_touch** | 0.065 | 0.030 | **0.035** | Within the base-rate range, below the typical 6% |
| **P5_terminal** | 0.04 | 0.015 | **0.02** | = P(bull) 0.07 x P(still ≥5x on 2031-12-09 \| bull) ~0.30. ≤ P(bull) ✓ ≤ P5_touch ✓ |
| **P10_touch** | 0.015 | 0.004 | **0.005** | = 0.07 x ~0.07 (needs NTS ≥$7-8B plus 20x and a pipeline credit; the corrected bull tops out at 5.4x) + ~0.001 spike. ≤ P5_touch ✓ |

A pure-volatility GBM bound (σ 58%, both analysts) gives ~14% P5_touch. I do not use it, because it ignores the binding value ceiling shown above.

---

## Verdict: **KILL** (for the 5-10x mandate)

- **P5_touch is 3.5% against the CIO bar of >50%.** The bull itself conceded FAIL at 6.5%.
- **The resolved base case is 1.21x in five years.** The probability-weighted outcome is 1.30x.
- **Only a ~7% CARTITUDE-5 frontline path reaches ~5x, and only by FY31.** Even that path needs 16x EBIT plus a $2B pipeline credit.
- **Why not Watchlist Only.** A positive CARTITUDE-5 does not lift P5_touch anywhere near 50%. It moves the bull path from optionality to plausibility, but the value ceiling (50% economics, partner-controlled, LOE 2036-37) still caps it around 5x.
- **Revisit only if both of these happen:**
  1. CARTITUDE-5 reports a met PFS endpoint.
  2. US collaboration revenue re-accelerates above ~$260M per quarter (i.e. US NTS above ~$520M) by mid-2027.
- **The bear's kill triggers K1-K3 stand as the monitoring criteria.**

**Graveyard entry.** LEGN's 5x hurdle ($85.10/ADS, about $17B of diluted equity) sits above its all-time high. Reaching it needs $1.1-1.8B of FY31 EBIT, against an underlying TTM operating loss of ~$45M, a resolved base case of ~1.2x, and US Carvykti collaboration revenue that went flat QoQ ($236.0M to $236.1M) just as a Gilead-backed BCMA CAR-T nears approval. Only a ~7% CARTITUDE-5 frontline path reaches ~5x, and only late, so P5_touch of ~3.5% fails the >50% bar by more than an order of magnitude.

---

## Sources

- **IBKR** `get_price_snapshot`, conid 425569443 (SMART): last $17.02, ts 1796849996 = 2026-12-09 20:59:56 UTC, bid/ask 17.00/17.08, prior close 16.88, status REALTIME.
- **SEC 6-K Q3-2026**, `legn-20260930.htm`, acc. 0001801198-26-000026 (filed 2026-11-10). Fetched 2026-12-09.
  - Income statement: collaboration revenue 353.2; operating income 46.8 (9M 54.7); tax 9M 21.2 on 51.8.
  - Note 3: US collaboration revenue 236.1 vs 197.8; ex-US 117.1.
  - EPS note: diluted WASO 400.3M.
  - ANI reconciliation: SBC -9.6 (Q3) / 27.1 (9M).
  - Cash flow: OCF -141.9; non-cash debt repayment 196.1; capex -20.6; collaboration-asset prepayment -46.6; lease principal -7.5; offering net 211.6.
  - Balance sheet: cash 460.7, time deposits 391.8, advance 44.1, leases 11.8 + 111.5.
  - Note 10: recoupment within 12 months.
  - Note 11: 387,938,033 shares; 7.7M ADS offering; greenshoe unexercised.
  - MD&A: NTS ~$710M +36%; OS-benefit statement; CEO appointment; admin-expense forfeiture reversal.
- **SEC 6-K Q2-2026**, `legn-20260630.htm`, acc. 0001801198-26-000022 (filed 2026-08-11): US collaboration revenue 236.0 (H1 452.4); collaboration revenue 326.1; cost of collaboration revenue 136.0; operating income 57.7; milestones $56.0M; tax 22.3; PRC APA not executed; NTS ~$657M.
- **SEC 424B5**, `d150521d424b5.htm`, acc. 0001193125-26-275977 (filed 2026-06-18): 3,311,676 options at WAEP $4.03/ord and 13,202,935 RSUs at 2026-03-31; pools of 3,804,644 / 5,064,664.
- **SEC XBRL companyfacts** CIK0001801198 (fetched 2026-12-09): FY25 options outstanding 3,597,000, WAEP $11.769; FY24 grant WAEP $31.41; FY25 operating income -136.5; Revenue FY25 1,028.9.
- **SEC submissions JSON** CIK0001801198 (fetched 2026-12-09): filing list, including the S-8 acc. 0001171843-26-006498 (2026-10-07). Not re-read.
- **yfinance 1.8** (fetched 2026-12-09):
  - LEGN: ATH close $76.50 (2023-07-28); min close $15.25 (2026-11-20); realized volatility 77% (1y) / 58% (3y); best 5-year forward touch 3.25x.
  - LEGN estimates: `revenue_estimate` (Q4-26 $375.7M; FY26 $1,428M; FY27 $1,679M); `eps_trend` (FY27 0.884 → 0.303).
  - LEGN `info`: float 91.0M; short 12.84M = 15.7% of float; 14 analysts, mean target $40.93.
  - Peers EV/EBITDA: INCY 9.8, EXEL 15.5, BMRN 18.7, NBIX 15.2, UTHR 15.9, HALO 12.0.
- **Web search** (2026-12-09):
  - Gilead/Kite ASH 2026 PR (2026-11-04), anito-cel PDUFA 2026-12-23: https://www.gilead.com/news/news-details/2026/gilead-and-kite-advance-leadership-with-new-data-across-pipeline-and-portfolio-at-ash-2026
  - Legend ASH investor event (2026-12-13): https://finviz.com/news/427588/legend-biotech-to-host-investor-event-during-the-68th-american-society-of-hematology-annual-meeting-and-exposition
  - LB2505 first patient dosed (2026-11-30): https://finviz.com/news/427825/legend-biotech-announces-first-patient-dosed-in-investigator-initiated-trial-of-lb2505-an-investigational-bcma-targeted-in-vivo-car-t-therapy
- **Used as cited by the analysts, not re-verified by me:**
  - The Q3-26 call transcript (Mitrade): $24M credit, "double-digit 2027", "$5B+" peak, CARTITUDE-5 "soonest 2027".
  - Gilead/Arcellx $7.8B and the CVR.
  - Tec+Dara FDA approval of 2026-03-05.
  - The 20-F composition-of-matter dates and the 180-day termination right.
  - The AquaPoint stake and the 2seventy precedent.
- **Calibration anchor:** `/home/user/git_day_2/10x_research_run/05_calibration/base_rates.json`
- **Judge model:** `/tmp/claude-0/s/834364320345/scratchpad/LEGN/judge/model.py`
