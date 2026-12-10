# TWI (Titan International, Inc.): Stage-4 Reconciliation (CIO desk)

| Field | Value |
|---|---|
| Ticker | TWI (NYSE), IBKR conid 13073, CIK 899751. FY = calendar year. |
| **P0** | **$4.54**: IBKR `get_price_snapshot` last, SMART, status REALTIME, ts 1796849996 = **2026-12-09 20:59:56 UTC**. The same last-trade timestamp as the bear's snapshot, so no trade has printed since. Bid/ask $4.09/$4.70 (wide, after the close). Prior close $4.46. IBKR misc_statistics: 52w high/low $11.68/$4.10, 13w high $7.92, open 52 weeks ago $8.27. |
| P0 cross-check | yfinance `currentPrice` $4.55 (2026-12-09), +0.2%. |
| 5x / 10x price | **$22.70 / $45.40**. On 65.97M fully diluted shares (TSM) that is **$1.50B / $3.00B** of equity, against $299.5M today. |
| Date | 2026-12-09 |
| Inputs | Bull: `02_dossiers/TWI_bull.md` (P0 $4.525 @ 18:32 UTC). Bear: `03_redteam/TWI_bear.md` (P0 $4.54 @ 20:59 UTC). Stage-1: `01_screen/data/shortlist_enriched/TWI.json`. |
| **Verdict** | **KILL.** **P5_touch 3.1%, P5_terminal 0.9%, P10_touch 0.2%.** Resolved base Y5 = **1.30x P0** (range 0.96-1.63x). Probability-weighted Y5 ≈ **1.09x**. |

**Where the two sides already agree (verified, not disputed):**
- No fraud signal. Clean receivables: continuing AR fell from $207.1M to $187.4M YoY while sales fell 6.2% (10-Q Q3-26 Note 3).
- No converts, warrants, preferred or ATM (10-Q Note 9 debt table).
- Fully diluted shares are 65.97M: 64,606,569 cover shares + 1,032,955 RSUs (10-K FY25 Note 21, verified) + 332,370 rabbi-trust shares.
- The $400M 7.00% notes mature 2028-04-30, and the revolver springs ~91 days earlier (10-Q Note 9, verified). The notes' fair value was $399.3M, **99.8% of par** (10-Q fair-value note, verified), so the bond market is not pricing distress.
- **Both sides say the honest answer to ">50% for 5x" is NO.** The bull puts P5_touch at 4.0%, the bear at 2.8%. The disputes below decide the size of the base case and how far below the bar TWI sits.

---

## 1. Contradictions resolved

**Primary sources re-verified in this task (all fetched 2026-12-09):**
- 10-Q Q3-26 full text (accn 0000899751-26-000083).
- Q3-26 8-K Ex-99.1 (accn 0000899751-26-000084).
- ITM-sale 8-K Ex-99.1 (accn 0000899751-26-000069).
- 10-K FY25 full text (accn 0000899751-26-000007).
- SEC XBRL companyfacts CIK0000899751: annual 2009-2025 and dei cover-page share history.
- IBKR snapshot.
- yfinance 1.8 monthly prices since 1993 and consensus (secondary source).

| # | Issue | Bull | Bear | Ruling | Resolved input |
|---|---|---|---|---|---|
| 1 | **Pro-forma net debt at ITM close** (Jan-2027) | ~$154M: $394.7M less $241M ($207M price + $23M adjustments + $11M pre-close dividend). Modelled at $155-165M. | ~$175M (range $170-185M). The $11M dividend is double-counted; Q4-26 burn, fees and FX are ignored. | **Bear** (note 1) | **$185M** (range $175-195M) |
| 2 | **Continuing earnings run-rate and FY31 base EBITDA margin** | Base adj. EBITDA margin 7.5% (FY29) / **8.0%** (FY31) | Run-rate is 5.0% ex-refunds (FY26E 3.0-3.7%); FY31 **6.5%** | **Bear** (note 2) | **6.5%** |
| 3 | **FY31 base revenue** | $1.70B (4.1% CAGR) | $1.60B (2.8% CAGR); revenue flat 2012-2025 | **Split**, on evidence, not by default (note 3) | **$1.65B** |
| 4 | **FCF conversion, FY31 net debt and dilution** | Base FCF $27M (FY29) / $44M (FY31); FY31 net debt **$71M**; dilution 1.0%/yr | Cumulative FY27-31 FCF -$37M; FY31 net debt **$227M**; dilution 1.5%/yr (2.0% at P0) | **Bear** (note 4) | Cumulative FCF **-$33M**; FY31 net debt **$218M**; **1.5%/yr**, giving 71.07M shares |
| 5 | **What 5x requires: market-cap ceiling and peak multiple** | Highest cap ever ~$1.26B (2022). Bull case 7.0x / 6.5x. | Peaks were $1.32B (2011) and $1.24B (2022). TWI's own peak-year multiple was ~5.1x, so use 5.5x. | **Bear** on the facts. Peak multiple set at the verified **6.2x** at the 2022 high, with 7.0x as upside (note 5). | 5x = $1.50B, 13% above the all-time peak. Needs **$217-269M** of peak EBITDA at 6.2-7.0x. |
| 6 | **Post-ITM perimeter and bull-case revenue capacity** | Bull case $2.0-2.1B continuing revenue | "$2.1B would exceed the continuing-ops peak", so cap at $1.95B | **Bull** (note 6) | Peak continuing revenue of ~$2.0-2.1B is within the demonstrated perimeter. Peak *margin* is the binding constraint. |
| 7 | **Calibration** | 4.0% / 2.0% / 0.4%. Own-history 13.7%. Structural factor ×0.5. | 2.8% / 0.9% / 0.2%. Own-history 15.3% (23% in the drawdown bucket). Structural factor ×0.4. | **Split**: the bear's chain structure plus the bull's perimeter evidence (note 7) | **3.1% / 0.9% / 0.2%** |

### Notes

**1. Pro-forma net debt at the ITM close (independently verified). Bear wins.**
- **Disposal group.** 10-Q Note 2 lists ITM's held-for-sale assets as AR $93.9M, inventories $161.6M, prepaid $15.5M, PP&E $99.8M, ROU $9.5M, intangibles, DTAs and other assets, less a $38.5M valuation allowance, for a total of $351.3M. **There is no cash line.** Any ITM cash therefore sits inside the consolidated $172.8M. ITM's liabilities include $12.5M of debt ($3.4M short-term + $9.06M long-term).
- **Price composition** (ITM-sale 8-K Ex-99.1, 2026-09-21):
  - Initial price $207M.
  - Up to $6M of earnout.
  - Adjustments on "ITM's specified net asset and financial position at closing", which the company estimates at about **$23M**.
  - $49M of dividends: **$38M "received in recent years"** and **$11M "expected prior to closing"**.
  - The 10-Q restates the price as "approximately **$211 million** ... based upon current exchange rates" and says it adjusts for "working capital, transaction expenses, cash, and indebtedness".
- **The arithmetic.** The $11M pre-close dividend moves cash from ITM to the parent inside the same consolidated cash line. At close the group receives price plus adjustments and loses whatever cash ITM still holds. The cash inflow against 9/30 net debt is therefore **$211M + $23M + $11M - X**, where X is ITM's 9/30 cash. X must be at least $11M, or the dividend is debt-funded, which the debt adjustment then nets out. So the inflow is **≤ $234M, not the bull's $241M**.
- **Q4-26 continuing cash burn of about -$20M** (estimate):
  - Adjusted EBITDA is guided at -$10M to -$3M. This is derived from the verified consolidated Q4 guide of break-even to +$7M (Ex-99.1, CFO) less ITM's "around $10 million"; the ITM figure is from the call transcript and not re-verified.
  - The October coupon is ~$14M. 9M-26 interest paid was $24.2M, consistent with only the April coupon so far.
  - Capex, taxes and Jackson severance (~$3M still to come per 10-Q Note 14) add further outflows.
  - A seasonal working-capital release partly offsets these.
- **Fees** of ~$5M are UNVERIFIED.
- **Result:** $393.4M (Ex-99.1 net debt table, verified) + ~$20M + ~$5M - ~$234M ≈ **$185M**. The range is $175-195M, depending on X, the Q4 burn and EUR FX.
- The bull explicitly flagged its $154M as "before Q4-26 cash flow and fees". The only true *error* is the $11M double-count. The disclosed omissions still belong in the resolved number.

**2. Earnings run-rate and FY31 margin (independently verified). Bear wins.**
- **9M-26 continuing adjusted EBITDA is $63.2M on $1,096.6M of sales, or 5.76%** (Ex-99.1 reconciliation). The company adds back only FX, restructuring and the life-insurance loss.
- **The $8.8M of IEEPA tariff refunds is booked as a reduction of COGS** (10-Q Note 1: "$3.5 million" in Q3 and "$8.8 million" in 9M) and is not adjusted out. **Ex-refunds the run-rate is $54.4M, or 4.96%.** The 9M-25 comparable was $62.1M on $1,086.8M, or 5.71%.
- **FY26E continuing is ~$53-60M**: 9M $63.2M plus a Q4 of -$10M to -$3M. **Ex-refunds it is ~$44-51M (3.2-3.7%).**
- **History.** Consolidated EBITDA margin (GAAP OpInc + D&A, XBRL):
  - The 2010-2025 **median is 5.66%**.
  - It exceeded 10% in only **4 of 16 years** (2011, 2012, 2022, 2023).
  - It was **≤5.1% in 8 of the last 12 years**.
  - This history *includes* ITM, which earned 8.8% adjusted in 9M-26 ($30.46M on $346.8M; Ex-99.1, 10-Q Note 2) versus 5.8% for what Titan keeps.
- **Why 6.5%.** Adding back average one-off charges (~0.5pp) puts the consolidated through-cycle *adjusted* margin at ~6.2%. A 6.5% continuing margin in FY31 is already a recovery assumption. The bull's 8.0% sits at about the 70th percentile of a history that included a higher-margin unit now being sold.

**3. FY31 revenue (inputs verified; the ruling is judgment). Split, on evidence.**
- The bear's fact is right: consolidated revenue was $1,820.7M in 2012 and $1,828.4M in 2025 (XBRL).
- That comparison spans portfolio churn and two troughs (2016 $1,265.5M; 2020 $1,259.3M). The 10-K pro forma (note 6) shows the current perimeter generated ~$2.0B in 2023.
- From a ~$1.40B FY26 continuing base (9M $1,096.6M verified; Q4 $290-315M derived), 2.5%/yr nominal pricing alone reaches ~$1.58B by FY31. A partial ag volume recovery adds to that.
- **$1.65B (3.4% CAGR)** is a mid-cycle number, not a midpoint by default. The sensitivity is small: ±$50M of revenue is about ±0.06x P0.

**4. FCF conversion, net debt path and dilution (independently verified). Bear wins.**
- **FCF history** (XBRL, OCF less capex):
  - Cumulative 2010-2025 FCF = **$359.1M on $26.13B of revenue (1.37%)**.
  - FY25 FCF was **-$24.6M on $87.9M of EBITDA**.
  - Cash taxes paid were **$20.4M (2024) and $20.5M (2025)** even as GAAP pre-tax income turned negative.
  - 9M-26 continuing FCF was **-$6.0M** (Ex-99.1).
  - Rodaros: Titan must buy the remaining 80% in 2029 for **$10-20M** (10-K FY25 Note 7, verified).
- **Resolved model fixed charges:**
  - net interest ~$26M (assumes a 2027 refi of ~$350M at ~9%, coupon UNVERIFIED, less ~$5M of interest income);
  - cash tax $13-15M;
  - capex 2.8% of sales;
  - working capital at 12% of incremental sales;
  - ~$5M/yr of cash restructuring.
  
  These total ~$95-100M/yr. At the resolved EBITDA of $65-107M, FCF is negative through FY29 and only +$9-11M in FY30-31. The bull's +$44M FY31 FCF needs $136M of EBITDA, which is the 8% margin rejected in note 2.
- **Dilution:**
  - 9M-26 SBC $3.05M plus 401(k) stock $1.265M (10-Q cash-flow statement, verified) annualize to ~$5.75M.
  - 2025 RSU grants were 533,900 at $8.90 (10-K Note 21). At $4.54 the same dollar grant is ~1.05M shares; with ~0.22M/yr of 401(k) shares that is ~1.9%/yr at today's price.
  - **1.5%/yr is used**, assuming partial price recovery. The bull's 1.0% assumes the price roughly doubles quickly. The impact is small (~0.03x).

**5. Market-cap ceiling and peak multiple (independently verified). Bear wins on the facts.**
- **Prior market-cap peaks** (yfinance split-adjusted monthly highs × SEC dei cover shares):
  - May-2011: $31.42 × 42.12M = **$1.323B**.
  - May-2012: $29.95 × 42.24M = $1.265B.
  - Jun-2022: $19.81 × 62.66M = **$1.241B**.
  - The 5x target ($1.498B) is **13% above the all-time peak**.
- **EV/EBITDA on reported EBITDA**, recomputed (year-end close × next cover shares + LTD - cash, XBRL):

| Year | 2021 | 2022 (peak EBITDA $248.5M) | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|
| At year-end | 8.0x | **5.0x** | 5.8x | 8.5x | 10.1x |
| At the year high | 8.4x | **6.2x** | 6.6x | 14.3x | 12.4x |

- The market capitalizes TWI's *peak* EBITDA at 5-6.6x, not 7x+.
- **What 5x requires.** At the time of the peak, with net debt of $0-150M, 5x needs **$217-238M of EBITDA at 7.0x, or $245-269M at 6.2x.** That is roughly the **2022 all-in consolidated record of $248.5M**, which included ITM, earned by the continuing perimeter.
- **The base multiple is 6.0x on mid-cycle EBITDA.** Both sides agree, and it sits between the peak-year (5.0-6.6x) and trough-year (8.5-14x) multiples.

**6. Post-ITM perimeter and bull-case revenue capacity (independently verified). Bull wins on this narrow point.**
- 10-K FY25 (Titan Specialty/Carlstar acquisition note) gives "Pro forma revenues $1,947,755 [2024] / $2,436,992 [2023]", against reported $1,845.9M / $1,821.8M. **Carlstar was therefore ~$615M of 2023 revenue.**
- ITM runs at ~$440M/yr ($331.2M in 9M-25; 10-Q Note 2). Its 2023 revenue is UNVERIFIED.
- The continuing perimeter therefore did **~$2.0B of revenue in 2023**. A $2.0-2.1B bull-case revenue is *not* beyond demonstrated capacity, contrary to the bear.
- The same pro forma shows **Carlstar added ~$0 of 2023 pro forma net income** ($83.8M pro forma vs $83.7M reported). Revenue capacity exists; peak *margin* (11-12% needed) is the binding constraint, and it was only reached with ITM inside.
- This ruling lifts P(touch 5x | bull scenario) to ~50%. Under the resolved bull path (FY30 peak EBITDA $236M, net debt ~$7M), the price is $21.51 (4.74x) at 6.2x and $24.31 (5.35x) at 7.0x.

**7. Calibration. Split.**
- **Own history** (my replication: yfinance monthly, 343 start months 1993-2021, forward 60-month High vs start Close; drawdown measured against the prior 36-month High):
  - P(touch ≥5x) = **13.7%**, matching the bull.
  - In the -60% to -80% drawdown bucket, which contains TWI today at -68%: **17.9% (n = 95)**. That is not the bear's 23% (n = 86).
  - The hits come from only 3 independent episodes: 2001-04, 2009 and 2019-20. All started from far smaller, more levered equity.
- **Pipeline conditional cell.** `conditional_rates.json` contains a cell TWI technically sits in: "cap=150-300M & dd60-80% & px<$5", with p_touch5 = 34.5% in-sample (n = 342). Neither analyst cited it. It is a data-snooped best of 800 cells, and `survivorship_check.json` shows outcome-selection alone takes a null model from 11.1% to 30.5% in the neighbouring extreme cell. Deflated by that ratio (×0.36), it implies ~12%, consistent with the ×1.4 uplift used below. It is not evidence for >50%.
- **Structural factor ×0.45 rather than the bear's ×0.4.** The "smaller business" premise is partly refuted by note 6. The all-time-high cap and the ≤6.6x peak-multiple facts (note 5) are verified, so it stays below the bull's ×0.5.

---

## 2. Errors found

1. **Bull: ITM proceeds double-count.** The $11M pre-close dividend is counted as new cash in the $241M deleveraging. ITM's disposal group has no cash line (10-Q Note 2), so that cash is already inside the consolidated $172.8M. Deleveraging is overstated by ≥$11M.
2. **Bull: Jackson TN savings placed in the wrong segment.** The bull attributes them to "Ag gross margin in 2027". 10-Q Note 19 puts **$27.15M of the $27.42M** 9M-26 restructuring charge in **Consumer** and $0.27M in Ag. The bear is right.
3. **Bull: wrong all-time-peak market cap.** "TWI's highest market cap in our data was ~$1.26B at the 2022 intra-year high" is wrong. The May-2011 high was $31.42 × 42.12M = **$1.32B**, and May-2012 was $1.265B. The 2022 peak was $1.24B on cover shares. The bull's "~20% above the prior peak" is really ~13% above the all-time peak, a direction that slightly *favours* the bull. It is immaterial to the verdict.
4. **Bear: own-history rates do not reproduce.** The bear reports 15.3% overall and 23% (n = 86) in the -60/-80% bucket. My replication gives **13.7% and 17.9% (n = 95)**. The bear overstated a *pro-bull* input; its ×1.4 uplift stands. The bear also says the terminal ≥5x hits come from "two episodes". In my replication all 13 terminal hits in that bucket are 2002-03 start months, i.e. one episode, so its ×1.2 terminal uplift is trimmed to ×1.1.
5. **Bear: perimeter claim unsupported.** "A 2031 continuing revenue of $2.1B would exceed the continuing-ops peak" is contradicted by the 10-K pro forma (2023 revenue $2,437.0M including Carlstar; ~$2.0B ex-ITM).
6. **Bull: minor EV/EBITDA history differences.** The bull's 8.1 / 5.1 / 6.0 / 8.9 / 10.1x for 2021-25 compares with my recompute of 8.0 / 5.0 / 5.8 / 8.5 / 10.1x. The gap comes from share-count and debt definitions and is not material.
7. **Bull: P0 basis.** The bull used P0 $4.525 against today's IBKR $4.54, so its multiples of P0 are overstated by 0.3%. Immaterial.
8. **Stage-1 pack: mixed bases.** It mixes consolidated and continuing bases.
   - rev_ttm of $2,066.7M (+22% TTM growth) uses a "Q4-25" of $741.7M. That equals FY25 consolidated $1,828.4M less the *recast continuing* 9M-25 of $1,086.8M.
   - Q3-26 capex of -$0.77M is the same artifact: 9M continuing $25.2M less H1 consolidated $26.0M.
   - The screen's 11.3x ceiling is invalid. Both analysts caught this.
9. **Both sides: same arithmetic, different labels.** The Q4-26 continuing EBITDA guide (-$10M to -$3M) is derived from a call-transcript ITM figure ("around $10 million") that I did not re-verify. The bull labels the derivation; the bear calls it "derived". Neither is an error, but the number is a derivation, not a guide.

No arithmetic errors in either bridge. The bull's $816M EV - $71M - $7M = $738M / 69.3M = $10.65, and the bear's corrected bridge, both recompute.

---

## 3. Resolved base case (continuing ops; $M except per share)

Resolved inputs:
- start net debt **$185M** at close;
- revenue path $1.45 / 1.52 / 1.58 / 1.62 / **1.65B**;
- adj. EBITDA margin 4.5 / 5.5 / 6.0 / 6.5 / **6.5%**;
- fixed charges as in note 4;
- Rodaros $15M in FY29;
- NCI $7.2M;
- **dilution 1.5%/yr**;
- **6.0x EV/EBITDA exit**;
- no dividend (yfinance dividendRate: none).

Model scratch: `/tmp/claude-0/s/834364320345/scratchpad/TWI/model.py`.

| FY31 (Y5) line | Bull base | Bear corrected base | **Resolved base** |
|---|---|---|---|
| Revenue | 1,700 | 1,600 | **1,650** |
| Adj. EBITDA margin / EBITDA | 8.0% / 136 | 6.5% / 104 | **6.5% / 107** |
| Net income (pre one-offs) | 44 | n/a | **~12** (107 - 54 D&A - 26 interest - 15 tax) |
| FCF FY31 / cumulative FY27-31 | 44 / ~+90 | n/a / -37 | **+11 / -33** (FY27 -25, FY28 -11, FY29 -17, FY30 +9, FY31 +11) |
| Diluted shares | 69.3M | 71.1M | **71.07M** |
| Exit multiple | 6.0x | 6.0x | **6.0x** |
| EV | 816 | 624 | **644** |
| Net debt at FY31 (net cash shown negative) | 71 | 227 | **218** |
| Equity value (after $7.2M NCI) | 738 | 390 | **419** |
| **Price** | $10.65 | $5.49 | **$5.89** |
| **Multiple of P0 ($4.54)** | 2.35x | 1.21x | **1.30x** |

**Sensitivities (resolved base, one change at a time):**

| Change | Y5 multiple of P0 |
|---|---|
| 7.0x exit | 1.63x |
| 5.0x exit (TWI's peak-year multiple) | 0.96x |
| 7.0% FY31 margin | 1.50x |
| $1.60B revenue | 1.24x |
| Bull's $154M starting net debt | 1.39x |
| 1.0%/yr dilution | 1.33x |
| Bull's full operating inputs ($1.70B / 8.0%) with resolved net debt and dilution | 2.13x |

**Scenarios (weights 0.40 / 0.55 / 0.05):**

| Scenario | Inputs | Y5 multiple of P0 |
|---|---|---|
| Bear | $1.46B, 5.0%, net debt ~$305M, 2%/yr dilution, 6.0x | **0.38x** |
| Base | as above | **1.30x** |
| Bull | FY30 peak $2.05B × 11.5% = $236M EBITDA, net debt ~$7M | FY30 peak 4.74x at 6.2x / 5.35x at 7.0x; FY31 (10.5% margin, 6.0x, net cash $91M) **4.38x** |

- **Probability-weighted Y5 ≈ 1.09x.** This sits inside the outside-view median 5-year terminal multiple of 1.1-1.8x. Nothing name-specific lifts the central case.
- **Current pro-forma valuation.** Pro-forma EV is ~$492M ($299.5M FD cap + $185M net debt + $7.2M NCI). That is ~8.8x FY26E continuing adj. EBITDA (~$56M) and ~10.5x ex-refunds, so not cheap on trough earnings.

---

## 4. Final probabilities and adjustment chain

**Outside-view anchor** (`05_calibration/base_rates.json`, 7 windows 2011-2021, survivors only, so biased upward):
- The task anchor for $150M-$5B caps is touch ≥5x 2.8-7.9% (typical ~6%).
- TWI's $299.5M FD cap sits in the $150M-$1B sub-bucket. Its means, recomputed: **touch ≥5x 8.44%** (3.7-11.3%), terminal ≥5x 4.49%, touch ≥10x 2.04%.
- Structural bound (`structural_bounds.json`): risk-neutral Doob bound Q(touch 5x in 5y) ≤ **25.4%**.

**P5_touch:**

| Step | Adjustment | Result |
|---|---|---|
| Base rate | $150M-$1B bucket mean | 8.4% |
| ×0.70 | Survivorship: survivors-only sample; null-model selection inflates extreme cells ~2.75x | 5.9% |
| ×1.4 | Verified cyclical trough: -68% vs 36-month high; own-history touch 17.9% in that drawdown bucket (3 episodes); pipeline cell deflated to ~12% | 8.2% |
| ×0.45 | Structural ceiling: 5x = $1.50B cap, above the $1.32B (2011) / $1.24B (2022) peaks; needs $217-269M of peak EBITDA at the verified 6.2-7.0x peak multiples, ≈ the 2022 all-in record of $248.5M. Partly offset because the Carlstar-inclusive perimeter did ~$2.0B of revenue in 2023 (note 6). | 3.7% |
| ×0.85 | Verified near-term negatives: Q4-26 continuing adj. EBITDA guided negative (derived); continuing net debt +$29.8M YoY ($363.6M to $393.4M); FY26 flattered by $8.8M of one-off refunds; FY27 consensus EPS cut to -$0.135 from +$0.29 thirty days ago (yfinance eps_trend). | **3.1%** |

- No uplift for the ITM deleveraging or Deere's FY27 guide. Both are public and priced; the Deere figures are UNVERIFIED secondary summaries.
- Takeover at ≥$22.70: no bid exists and a trough take-out would carry a 30-60% premium, so ≈0.
- **Scenario cross-check:** P(bull) 0.05 × P(touch | bull) ~0.50 = 2.5%, plus ~0.6% for paths outside the modelled bull (stock-funded M&A re-rating, restock squeeze) = **~3.1%**, consistent with the chain.

**P5_terminal:**

| Step | Adjustment | Result |
|---|---|---|
| Base rate | $150M-$1B terminal ≥5x | 4.5% |
| ×0.70 | Survivorship | 3.1% |
| ×1.1 | Cyclical trough. Own-history terminal ≥5x is 13.7% in the drawdown bucket, but **every hit is a 2002-03 start month, i.e. one episode** (my replication), so the uplift is kept small. | 3.5% |
| ×0.45 | Structural ceiling | 1.6% |
| ×0.85 | Near-term negatives | 1.3% |
| ×0.7 | Fixed date: TWI peaks mean-revert (2022 high $19.81 to 2024 year-end close $6.79, -66%; 2011 high $31.42 into the 2015-16 trough) | **0.9%** |

- Consistency: only the bull scenario (5%) reaches 5x at Y5, and only if Dec-2031 is still near the peak (resolved bull FY31 is 4.38x). So 0.9% ≈ 18% of bull paths, which satisfies **P5_terminal ≤ P(bull)**.

**P10_touch:**

| Step | Adjustment | Result |
|---|---|---|
| Base rate | $150M-$1B touch ≥10x | 2.0% |
| ×0.70 | Survivorship | 1.4% |
| ×1.4 | Cyclical trough | 2.0% |
| ×0.1 | Needs a $3.0B cap (2.3x the all-time peak) and ~$430M+ of EBITDA at 7x (1.7x the all-in record) | 0.2% |
| ×0.85 | Near-term negatives | **0.2%** |

**Checks:**
- P10_touch 0.2% ≤ P5_touch 3.1%.
- P5_touch 3.1% ≥ P5_terminal 0.9%.
- P5_terminal 0.9% ≤ P(bull) 5%.
- **CIO bar (P5_touch > 50%): NOT MET, by ~16x.** Even the risk-neutral ceiling for any stock (25.4%) is half the bar.

---

## 5. Verdict: **KILL**

1. **Both analysts concede the 5x mandate fails.** The resolved evidence moves the base case toward the bear:
   - the ITM proceeds are overstated by ≥$11M;
   - the FY26 run-rate is flattered by $8.8M of one-off tariff refunds;
   - TWI's history (median 5.7% EBITDA margin; 1.37% cumulative FCF/sales) does not support an 8% base margin with strong FCF.
   
   **The resolved base is 1.30x P0 by 2031.**
2. **The bull wins one real point.** The Carlstar-inclusive perimeter did ~$2.0B of revenue in 2023, so the business is not as shrunken as claimed. That only shows *revenue* capacity. 5x still needs record EBITDA ($217-269M) capitalized at multiples TWI has never been paid on peak earnings, giving an all-time-high market cap.
3. **Not Watchlist.** No KPI over the next 2-4 quarters can move P5_touch from ~3% toward 50%. Even perfect execution of the bull scenario gives only ~50% *conditional* odds of a 5x touch. The bear's three falsifiable kill criteria remain good monitoring triggers for a *different* (1.5-2x trough-trade) mandate:
   - continuing net debt > $200M at 2027-03-31;
   - H1-27 continuing adj. EBITDA ex-refunds < $42M;
   - the 2028 notes not refinanced by the Q2-27 10-Q, or refinanced at ≥9.5% or with equity.

**Graveyard entry:** TWI fails because 5x ($22.70, ~$1.50B FD cap) requires an all-time-high market cap. That means ~$220-270M of continuing EBITDA, about the 2022 all-in record including the ITM unit now being sold, capitalized at the 6.2-7x TWI has only ever been paid at peaks, against a FY26E continuing run-rate of ~$53-60M (~$44-51M ex one-off tariff refunds). The resolved base case is ~1.3x P0 by 2031, with net debt still ~$218M after the ITM proceeds, so P5_touch ≈ 3% misses the >50% bar by more than an order of magnitude.

---

## 6. Sources (all fetched 2026-12-09 unless noted)

**Market data**
- IBKR `get_price_snapshot` conid 13073 (last, bid_ask, prior_close, top_status, misc_statistics), ts 1796849996 = 2026-12-09 20:59:56 UTC.
- yfinance 1.8 (secondary):
  - TWI monthly OHLC since 1993-05, split-adjusted (splits 1995 ×1.5 twice, 2008 ×1.25);
  - `eps_trend` (+1y: -0.135 current / -0.015 7d / +0.29 30d);
  - info (currentPrice $4.55, targetMean $9.25 from 4 analysts, beta 1.49, short 4.95% of float, no dividend).

**SEC EDGAR** (via `common.sec_text` / `sec_json`)
- 10-Q Q3-26, accn 0000899751-26-000083 (filed 2026-10-29). Note 1 (IEEPA refunds $3.5M Q3 / $8.8M 9M, in COGS), Note 2 (ITM disposal group, $211M price, $38.5M loss, no cash line), Notes 3-5, Note 9 (debt $567.5M; maturities; revolver springing), Note 14 (Jackson $23.5M impairment + $3.9M severance; ~$3M more), Note 19 (segments: restructuring Consumer $27.15M / Ag $0.27M), fair-value note (notes $399.3M), Liquidity Outlook (cash $172.8M, of which $155.3M is held abroad), cash-flow statement (SBC $3.05M, 401(k) stock $1.265M, interest paid $24.2M, taxes paid $12.0M). https://www.sec.gov/Archives/edgar/data/899751/000089975126000083/twi-20260930.htm
- Q3-26 8-K Ex-99.1, accn 0000899751-26-000084. Consolidated guide (Q4 $410-430M / adj. EBITDA $0-7M; FY $1.85-1.87B / $91-101M); adjusted EBITDA reconciliation (continuing 9M $63.2M; discontinued 9M $30.46M); net debt table ($393.4M / $376.0M / $363.6M); FCF table. https://www.sec.gov/Archives/edgar/data/899751/000089975126000084/q326earningsreleaseex99.htm
- ITM-sale 8-K Ex-99.1, accn 0000899751-26-000069 (2026-09-21 release): $207M + $6M earnout + ~$23M adjustments; $49M of dividends ($38M historical + $11M pre-close); "$285 million total cash value". https://www.sec.gov/Archives/edgar/data/899751/000089975126000069/ex9912026.htm
- 10-K FY25, accn 0000899751-26-000007. Goodyear farm/ATV licence "scheduled to expire at the end of 2029 with annual renewal options"; Carlisle licence to 2033; top-10 customers 33% / Deere 10%; Rodaros 80% buy-in $10-20M in 2029; RSUs 1,032,955 unvested at YE25 (533,900 granted at $8.90); Titan Specialty pro forma revenue 2023 $2,436,992K / 2024 $1,947,755K. https://www.sec.gov/Archives/edgar/data/899751/000089975126000007/twi-20251231.htm
- XBRL companyfacts CIK0000899751: annual revenue (SalesRevenueGoodsNet 2010-15; RevenueFromContractWithCustomerExcludingAssessedTax 2016-25), OperatingIncomeLoss, DepreciationDepletionAndAmortization, OCF, capex, IncomeTaxesPaidNet, LongTermDebt, cash; dei:EntityCommonStockSharesOutstanding history.

**Pipeline files**
- `02_dossiers/TWI_bull.md`, `03_redteam/TWI_bear.md`, `01_screen/data/shortlist_enriched/TWI.json`.
- `05_calibration/base_rates.json`, `conditional_rates.json`, `survivorship_check.json`, `structural_bounds.json`.

**UNVERIFIED items** (flagged; excluded from the math or treated as assumptions):
- ITM's cash balance inside the consolidated $172.8M.
- Final closing adjustments, fees and FX at close.
- ITM's Q4-26 EBITDA (~$10M, call transcript).
- Whether ~$6M of Q4 refunds is inside the guide.
- 2027 refinancing coupon (modelled at ~9%).
- ITM's 2023 revenue.
- Deere FY27 outlook (secondary summaries).
- AIP stake (SC 13D/A not re-fetched).
- Sep-26 unvested RSU count.
- Section 122 tariff status.
