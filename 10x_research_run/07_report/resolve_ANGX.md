# ANGX (Angel Studios, Inc.): Stage-4 Reconciliation (CIO desk)

| Field | Value |
|---|---|
| Ticker | ANGX (NYSE), IBKR conid 812853295. CIK 1865200 (ex-Southport Acquisition Corp de-SPAC). |
| **P0** | **$4.63**. IBKR `get_price_snapshot` last, SMART, status REALTIME, ts 1796849999 = **2026-12-09 20:59:59 UTC** (last print before the close). Prior close $4.40; volume 4.53M; post-close bid/ask $4.39/$4.61. IBKR 52-week high/low $5.75/$2.045; 13-week low $3.22. Cross-check: yfinance currentPrice and 2026-12-09 daily close both **$4.64**. |
| 5x / 10x price | **$23.15 / $46.30**. Equity needed at 5x: ~$5.9B on ~255M shares (all options in the money). The 5x price is **4.0x the IBKR 52-week high**. |
| Date | 2026-12-09 |
| Inputs | Bull: `02_dossiers/ANGX_bull.md` (P0 $4.50 @ 18:49 UTC). Bear: `03_redteam/ANGX_bear.md` (P0 $4.42 @ 19:18 UTC). Stage-1 pack: `01_screen/data/shortlist_enriched/ANGX.json`. |
| Verdict | **KILL** (for the 5-10x mandate). **P5_touch 4.7%, P5_terminal 1.6%, P10_touch 0.8%.** Resolved base-case Y5 = **1.13x P0**; probability-weighted Y5 = **0.89x**. |

Both sides used stale intraday prices. At P0 $4.63, every bull multiple of P0 is overstated by 2.9% and every bear multiple by 4.8%. All multiples below are restated to $4.63.

---

## 1. Contradictions resolved

**Primary-source re-verification done in this task:**
- SEC XBRL companyfacts, CIK0001865200, fetched 2026-12-09.
- 10-Q Q3-26 full text, accn 0001865200-26-000100.
- Q3-26 press release, 8-K Ex-99.1, accn 0001865200-26-000098.
- IBKR snapshot.
- yfinance: consensus and peer multiples, both secondary.

| # | Issue | Bull | Bear | Independent evidence (this task) | Ruling | Resolved input |
|---|---|---|---|---|---|---|
| 1 | **FY31 net cash** (biggest single value driver after margin) | +$514M (FCF margin ramps to 14.8%; 15% of Δrevenue as deferred-revenue build every year) | +$119M (FCF margins -1/2/4/5/6%; royalty-accrual reversal; 2028 minimums) | See note 1 | **Split, leaning bear.** Bull's $514M rejected; bear's path is internally inconsistent. | **~+$220M** |
| 2 | **Dilution, 2027-31** | 3.5%/yr base (2% bull) | 5%/yr | See note 2 | **Bear** | **4.5%/yr** from 210.7M TSM, giving **262.6M** in FY31 |
| 3 | **FY31 operating margin** | 12% (8% in FY29) | 7% | See note 3 | **Bear (direction)** | **8%** |
| 4 | **Revenue path to FY31** | +25/18/14/11/9% → $1,111M | +22/12/8/6/5% → $896M | See note 4 | **Split**: FY27 to bull/consensus; out-years decay faster than the bull's | +25/16/12/9/7% → **$1,033M** |
| 5 | **Exit multiple** | 1.5x EV/S (= 12.5x EV/EBIT at 12%) | 1.1x EV/S (= 15.7x EV/EBIT at 7%) | See note 5 | **Split.** On EV/EBIT both sides sit at 12.5-15.7x; the EV/S gap is really the margin dispute (#3). | **14x EV/EBIT** (= 1.12x EV/S at 8%) |
| 6 | **Contingent royalty minimums / claims** | Listed as debt-like ($51.4M; $41.7M in 2028) | Treated as a cash drain the bull "ignores" in net cash | See note 6 | **Split.** The exposure is real but the bear overstated it. | $10M expected-shortfall haircut in FY28 (judgment), plus $15M of royalty-accrual normalization in FY27 |
| 7 | **Calibration** | 8% / 3% / 2% | 4% / 1.3% / 0.7% | See note 7 | **Bear (mostly)** | **4.7% / 1.6% / 0.8%** |

**Notes**

**1. Net cash.**
- 9M-26 OCF was +$29.12M (XBRL NetCashProvidedByUsedInOperatingActivities). Working-capital inflows inside it:
  - deferred revenue: +$31.96M
  - accrued licensing royalties: +$29.41M ($35.70M at 12/31/25 to $65.11M at 9/30/26; 10-Q balance sheet and cash-flow statement)
- 9M-26 software capitalization was $8.73M.
- TTM FCF ≈ OCF -$1.76M less software $10.90M (8.69 + 8.73 - 6.52, XBRL PaymentsToAcquireSoftware) less PP&E ~$0.8M ≈ **-$13.4M** (PP&E per the bull; not re-pulled).
- **Against the bull:**
  - The $514M needs a 12% margin (rejected in #3).
  - It needs a perpetual 15% deferred-revenue build.
  - It has no reversal of the one-off $29.4M accrual stretch.
- **Against the bear:**
  - Its FY31 FCF ($53.8M) is *below* its own EBIT (7% × $896M = $62.7M).
  - Yet verified non-cash add-backs exist: SBC is 2.66% of TTM revenue ($13.2M, XBRL), and TTM D&A of $16.6M exceeds capex plus software of ~$11.7M.
- **My path** (FCF FY27-31: -17 / +17 / +57 / +82 / +106):
  - EBIT, plus 3% of revenue for SBC + D&A - capex, plus 10% of Δrevenue for deferred revenue
  - less 1% of revenue for royalty advances and content stakes, less cash interest
  - less $15M (FY27) and $10M (FY28) for royalty-accrual normalization and a guarantee shortfall
- Starting net debt is ~$25.7M at YE26: $78.6M debt (10-Q debt table) - $45.56M cash (XBRL) - 304.1 BTC × $50,417 = $15.33M (yfinance BTC-USD 2026-12-09), plus ~$8M of Q4 burn (judgment).
- Result: **≈ +$220M.**

**2. Dilution.**
- Shares outstanding (XBRL CommonStockSharesOutstanding, plus the 10-Q cover):
  - 144.40M at 12/31/24
  - 169.10M at 12/31/25
  - 196.32M at 9/30/26
  - 196.51M on the cover at 11/6/26 (140,162,784 Class A + 56,343,618 Class B)
- That is **+18.1%/yr** to the cover date.
- ATM: "sold 196,348 shares … gross proceeds of $1.0 million" in 2025 and "no shares" in 9M-26 (10-Q MD&A). Roughly $149M of capacity therefore remains.
- 9M-26 equity proceeds were $34.6M (XBRL), the $2.10 raise.
- 10-Q EPS note: options 29,439,343; unvested RSUs 4,002,208; convertible 1,007,828; warrants 1,040,931.
- Pending related-party stock deals (S-4/A per both sides; not re-pulled): Homestead ~4.6M shares and HB LLC ~1.4M.
- **My derivation of 4.5%/yr** (no ATM cash credited):
  - SBC ≈ 2.5%/yr at current prices
  - pending roll-ups ≈ 3% one-time, ≈ 0.6%/yr
  - ~1.4%/yr financing cushion: Trinity amortization starts Nov-2027 and the liquidity covenant ($30M per 8-K accn 0001865200-26-000016; the 10-Q confirms only "a minimum liquidity level")
- The bull's 3.5% would require a regime change no filing shows.

**3. Operating margin.**
- **S&M as % of revenue** (XBRL SellingAndMarketingExpense / revenue):
  - 2025: Q1 106.5%, Q2 70.2%, Q3 84.5%, Q4 109.7%
  - 2026: **Q1 49.2%, Q2 54.7%, Q3 57.9%**
- **The step-down is real.** Guild S&M fell from 79.5% of Guild revenue in 9M-25 to 51.2% in 9M-26 (Ex-99.1).
- **It has reversed sequentially since Q1-26.** Guild S&M went from 52.8% in Q2 to 55.2% in Q3 (Ex-99.1).
- **Royalties are structural:** $92.9M = **24.1%** of 9M-26 revenue (10-Q cost-of-revenue table).
- **Best GAAP quarter ever:** -2.3% (Q1-26, XBRL).
- **What 12% would take:** S&M would have to fall to ~38% of revenue, with no verified trend toward it. 8% needs ~42-43%, which is still a large improvement.

**4. Revenue path.**
- The FY27 consensus of $682.5M (+25.1%; range $594.6-764.0M; yfinance 2026-12-09) is supported by run-rate: Guild ARR = 2.94M × $13.73 × 12 = **$484M** (members per Ex-99.1; TTM ARPU per 10-Q MD&A), plus ~$120-160M of non-Guild revenue. The bear's +22% for FY27 has no specific support.
- But **absolute net adds are already shrinking YoY**: ~939K in 9M-26 vs ~1,030K in 9M-25 (Ex-99.1 table). Q3 adds were ~335K vs ~390K in Q2.
- Implied YE25 members were 2.00M, so Q4-25 net adds were ~421K (derived from Ex-99.1).
- Churn and CAC remain undisclosed.
- Hit-dependence is proven: FY23 revenue $202.4M fell to FY24 $96.5M (XBRL annual, Stage-1).
- So out-years decay faster than the bull's path.

**5. Exit multiple.**
- Peers (yfinance, 2026-12-09):
  - CURI 1.96x EV/S at 10.1% OPM and +12.9% growth, but only $154M of EV
  - GAIA 0.62x
  - ROKU 3.93x
  - NFLX 5.10x at a 31.3% OPM
- 14x EBIT for a high-single-digit grower at 8% margin is fair to slightly generous.
- *Not primary-source verified* (yfinance).

**6. Royalty minimums.**
- The 10-Q guarantee note shows **$51,387,598** in total, with **$41,666,887 in 2028**. These are *unrecognized commitments*.
- Royalties earned are credited against them: "reduced the aggregate remaining commitment by … $31.0 million" in 9M-26.
- A shortfall is "reasonably possible", not probable, and "unable to reasonably estimate".
- Only a shortfall is incremental cash. The bear's framing (the 2028 $41.7M as an ignored drain) overstates it.
- The Disney settlement note ($62.5M) and Angel Backstop guarantees (maximum $23.65M, XBRL GuaranteeObligationsMaximumExposure) stay as tail risks outside the base.

**7. Calibration.**
- The anchor file is explicitly survivors-only and biased upward. A haircut is warranted, and the bull applied none.
- Growth credit should be x1.3, not x1.5: absolute adds are decelerating (note 4), and the growth is fully in consensus (5/5 Buy; mean target $8.2; yfinance).
- Details in Section 4.

---

## 2. Errors found

1. **Bear, theatrical unit economics: double count.**
   - The bear computed Q3-26 theatrical at "≈ -$2.9M" before royalties: 29.0 - 24.5 - 1.6 - 5.8.
   - Per the 10-Q MD&A, the $5.8M is the **YoY increase** in free Premium tickets, and it sits **inside the $20.07M Angel Guild cost of revenue**. The bear had already deducted that line in its Guild-contribution calculation. Theatrical cost of revenue was $1.57M.
   - Corrected theatrical before royalties: 28.96 - 24.5 - 1.57 = **+$2.9M** (the S&M split is as cited by both sides).
   - Small in dollars, but the bear's line "theatrical was negative before royalties" is wrong.
2. **Bull (and bear): increments read as levels.**
   - The bull describes Guild cost of revenue "incl. $4.3M payment fees and $5.8M of free premium-member tickets".
   - The 10-Q states both are YoY *increases*: "transaction fees of $4.3 million related to that growth" and "an increase in the amount of free movie tickets … of $5.8 million".
   - The bear repeats "Angel paid $5.8M for free Premium tickets in Q3".
3. **Bear, net-cash critique overstates royalty minimums.** The $41.7M due in 2028 is a guarantee that earned royalties offset, not an incremental outflow (10-Q note; see note 6).
4. **Bear, FCF path internally inconsistent.**
   - FY31 FCF of $53.8M is below its own EBIT of $62.7M, despite verified SBC of ~2.7% of revenue and D&A above capex.
   - Cumulative FY27-31 FCF is understated by roughly $100M (at its own margins).
5. **Bear, share CAGR labeling.**
   - "+19.2%/yr since 12/31/24" sits next to the 196.51M (11/6/26) figure.
   - 144.40M → 196.51M over 1.85 years is **18.1%/yr**. 19.2% only results from 196.32M at 9/30/26 (1.75 years). Minor.
6. **Bull, rounding up.**
   - P10_touch was computed as 1.6% and then rounded to 2%, against the do-not-round-up rule.
   - The bull's anchors were also set above the file medians: P5_terminal ~3% vs a median of 2.6%, and P10 ~1.2% vs a median of 1.03% (`base_rates.json`, $150M-5B cohort).
7. **Both: P0 staleness.**
   - The bull's $4.50 and the bear's $4.42 are 2.8% and 4.5% below the last IBKR print of $4.63.
   - The bear's statement that the bull's multiples are "overstated ~1.8%" was true only at 19:18 UTC.
8. **Checked and confirmed correct (no error):**
   - Bull TTM FCF of -$13.4M, and its correction of Stage-1's -$1.76M for capitalized software.
   - Bull EV of $980.2M.
   - Bull scenario arithmetic: $8.72 / $51.79 / $1.72.
   - Bear correction arithmetic: 1.62x / 1.84x / 1.57x / 0.93x at $4.42.
   - Bear and bull probability-chain products.
   - Bear quarterly S&M ratios.
   - Accrued-royalty build of $29.41M.
   - ATM usage.

---

## 3. Resolved base case (Year 5 = FY31)

Model: `/tmp/claude-0/s/834364320345/scratchpad/ANGX/judge/model.py`.
- TSM shares at P0: 196.51 basic + 4.00 RSU + 18.04 ITM options - $36.3M of proceeds / $4.63 = **210.7M**; FD market cap **$976M**.
- Option strikes at 9/30/26 are undisclosed, so the 10-K buckets were scaled. This is an estimate, ±1-2M shares.

| Line | FY27 | FY29 (Y3) | **FY31 (Y5)** | Basis |
|---|---|---|---|---|
| Revenue | $682M (+25%) | $886M | **$1,033M** | consensus FY27, then +16/12/9/7% (#4) |
| Operating margin | -3% | 4% | **8%** | #3 (FY27 near the -$0.23 consensus EPS) |
| EBIT | -$20M | $35M | **$83M** | |
| Net income | ≈ -$29M | ≈ $29M | **≈ $80M** | federal NOL $230.2M at 12/31/25 (10-K XBRL OperatingLossCarryforwards) shields most tax; §382 UNVERIFIED |
| FCF | -$17M | $57M | **$106M (10.3%)** | note 1 |
| Diluted shares | 220.2M | 240.5M | **262.6M** | 4.5%/yr (#2) |
| Net cash (+) | ≈ -$42M | ≈ +$31M | **≈ +$220M** | cumulative FCF $245M less $26M starting net debt |
| Exit multiple | | | **14x EV/EBIT = 1.12x EV/S** | #5 |
| EV / equity | | | **$1,157M / $1,377M** | |
| **Price** | | | **$5.24** | |
| **Multiple of P0 ($4.63)** | | | **1.13x** | Y3 is ~0.5-0.8x, depending on whether it is valued on 1.0x EV/S or 14x EBIT |

**Scenario set (Y5 multiples at P0 $4.63):**

| Scenario | P | Y5 multiple | Key inputs |
|---|---|---|---|
| Bear | 0.40 | ~0.29x | Growth stalls to ~$719M (+15/7/4/2/1%); ~2% OPM; 0.6x EV/S (GAIA 0.62x); -$50M net debt; 282M shares (6%/yr) |
| Base | 0.584 | 1.13x | Table above |
| Bull (≥5x at Y5) | 0.016 | ~5-8x | ≥$1.8B revenue (27%+ CAGR), ≥15% OPM, ≥20x EBIT; or $2.6B at 14x |

- Probability-weighted Y5 ≈ 0.40×0.29 + 0.584×1.13 + 0.016×7 = **~0.89x**. That is below the empirical median terminal band of 1.1-1.8x, consistent with the name's financing and structural negatives.
- **Sensitivity:**
  - The bull's revenue, margin and dilution inputs run through my FCF mechanics give **1.96x**. Even the bull's own base case, accepted in full, is <2x.
  - 5x needs ~$5.9B of equity at ~255M shares. Neither the consensus nor any verified trend supports that.

---

## 4. Final probabilities and adjustment chain

**Anchors** (`05_calibration/base_rates.json`, $150M-5B start cap, 7 windows; medians computed in this task):
- touch ≥5x: **5.83%** (range 2.79-7.92%)
- touch ≥10x: **1.03%**
- terminal ≥5x: **2.60%**
- All survivors-only, so biased upward.

| Step | Factor | Evidence (verified here unless noted) | P5_touch | P5_terminal | P10_touch |
|---|---|---|---|---|---|
| Anchor | | file medians | 5.83% | 2.60% | 1.03% |
| Survivor bias + de-SPAC cohort | x0.80 | Anchor file states survivors-only. ANGX is a Southport de-SPAC (10-Q XBRL contexts reference SouthportAcquisitionCorporation). | 4.66% | 2.08% | 0.82% |
| Volatility (touch only) | x1.30 / x1.00 / x1.30 | IBKR 52-week range $2.045-$5.75; 13-week low $3.22 vs P0 $4.63 | 6.06% | 2.08% | 1.07% |
| Verified recurring hypergrowth | x1.30 | TTM revenue +104% (XBRL). Members 1.58M → 2.94M; deferred revenue $98.5M (+94%). Haircut from x1.5: absolute 9M net adds down YoY (939K vs 1,030K), and FY27 consensus +25% is priced in. | 7.88% | 2.70% | 1.39% |
| Insider open-market buying | x1.10 | ~$10.5M of Form-4 buys Aug-Nov 2026 per both sides (not re-pulled here) | 8.67% | 2.97% | 1.53% |
| Dilution / financing | x0.75 | Shares +18.1%/yr; ~$149M ATM unused; $2.10 raise (9M proceeds $34.6M); $78.6M debt at up to 13.5% with amortization from Nov-2027 | 6.50% | 2.23% | 1.15% |
| Structural margin cap / competition | x0.80 | Royalties 24.1% and S&M 54.4% of 9M revenue; S&M intensity rising Q1→Q3-26; churn undisclosed; FY24 revenue -52% | 5.20% | 1.79% | 0.92% |
| Governance | x0.90 | 10-vote Class B. Angel P&A LLC "wholly owned by one or more of the Company's directors, officers, and stockholders" (10-Q). TTS/TCP roll-ups whose "revenue was derived from the Company" (10-Q). Founder control mainly removes the takeover path. | **4.68%** | **1.61%** | **0.83%** |

**Final: P5_touch 4.7%, P5_terminal 1.6%, P10_touch 0.8%.**

**Consistency checks:**
- P5_terminal (1.6%) ≈ P(bull scenario) (1.6%); only the bull scenario reaches ≥5x at Y5.
- P5_touch (4.7%) ≥ P5_terminal (1.6%) ✓.
- P10_touch (0.8%) ≤ P5_touch ✓.
- P10_touch < P(bull), because the bull scenario mostly tops out at 5-8x.

**Against the CIO bar (P5_touch > 50%): fails by ~10x.** No reasonable set of inputs gets there. Even a risk-neutral GBM upper bound at ~70% vol gives ~14% (the bear's calculation; IV not re-fetched here).

---

## 5. Verdict: **KILL** (5-10x mandate)

- **What is real** (verified):
  - Guild growth to 2.94M paying members.
  - Deferred revenue of $98.5M.
  - The YoY collapse in S&M intensity.
  - The cut in the 9M operating loss from -$92.9M to -$31.5M.
- **Why it still dies at 5x:**
  - The resolved base case returns only **~1.1x** in five years: ~$1.0B of revenue, 8% margin, 14x EBIT, 4.5%/yr dilution, ~$220M net cash.
  - The probability-weighted outcome is **~0.9x**.
  - 5x requires ~$5.9B of equity: 27-36% revenue CAGR plus 15%+ margins.
  - The model pays ~24% of revenue in royalties and ~54% in S&M.
  - Its absolute member adds are already shrinking YoY.
- **The bear won the decisive disputes** (net cash, dilution, margin, calibration). It also made one arithmetic error (theatrical double count) and overstated the royalty-minimum exposure. Neither changes the verdict.
- **Revisit trigger** (outside this mandate): two consecutive quarters of positive GAAP operating income, with Guild S&M below 45% of Guild revenue, and no equity issued below $5.

**Graveyard entry:** ANGX's Guild growth is real, but after resolving the disputes (net cash ~$220M not $514M, 4.5%/yr dilution, 8% FY31 margin), the base case is only ~1.1x of $4.63. 5x needs ~$5.9B of equity from a royalty-heavy (24%) and S&M-heavy (54%) niche streamer whose absolute member adds are already declining YoY. P5_touch is ~4.7% after base-rate adjustments, an order of magnitude below the >50% bar.

---

## 6. Sources (all fetched 2026-12-09)

**Market data**
- IBKR `get_price_snapshot` conid 812853295 (SMART, REALTIME): last $4.63, ts 1796849999 = 2026-12-09 20:59:59 UTC; prior close $4.40; volume 4,526,356; misc_statistics (52-week $2.045-$5.75; 13-week low $3.22).
- yfinance (2026-12-09):
  - ANGX `revenue_estimate`: FY26 $545.56M, FY27 $682.53M (+25.1%, range $594.6-764.0M), Q4-26E $159.69M.
  - ANGX `info`: currentPrice $4.64, target mean $8.2 / median $9.0, 5 analysts, 7.28M shares short.
  - ANGX daily closes.
  - Peers: CURI 1.96x, GAIA 0.62x, NFLX 5.10x, ROKU 3.93x EV/S.
  - BTC-USD $50,417.

**SEC EDGAR** (CIK 1865200)
- XBRL companyfacts, https://data.sec.gov/api/xbrl/companyfacts/CIK0001865200.json. Tags used:
  - CommonStockSharesOutstanding
  - NetCashProvidedByUsedInOperatingActivities (incl. the 9M-25 restated -$52.46M vs the originally filed -$58.65M)
  - IncreaseDecreaseInContractWithCustomerLiability
  - PaymentsToAcquireSoftware
  - SellingAndMarketingExpense
  - CashAndCashEquivalentsAtCarryingValue
  - DebtInstrumentCarryingAmount ($78.6M), NotesPayable ($75.5M)
  - ContractWithCustomerLiabilityCurrent, AdvanceRoyaltiesCurrent
  - GuaranteeObligationsMaximumExposure
  - ProceedsFromIssuanceOfCommonStock
  - option count and WAEP, OperatingLossCarryforwards
- 10-Q Q3-26, accn 0001865200-26-000100, https://www.sec.gov/Archives/edgar/data/1865200/000186520026000100/angx-20260930x10q.htm. Sections used:
  - cover share counts
  - balance sheet (accrued licensing royalties $49.82M + $15.29M)
  - cash-flow statement
  - debt table
  - minimum royalty guarantee schedule and "reasonably possible" language
  - EPS anti-dilution table
  - ATM disclosure
  - cost-of-revenue table and MD&A (free-ticket and transaction-fee increments)
  - TTM ARPU $13.73
  - Angel P&A ownership
  - TTS/TCP revenue statement
- 8-K Ex-99.1 Q3-26, accn 0001865200-26-000098, https://www.sec.gov/Archives/edgar/data/1865200/000186520026000098/angx-ex99d1.htm. Used for: Guild table (members 2.94 / 2.61 / 1.58M; net adds ~335 / ~390 / ~269K; 9M ~939K vs ~1,030K; Guild S&M 55.2% / 52.8% / 75.0%, 9M 51.2% vs 79.5%) and the FY26 adjusted EBITDA guide (loss < $25M).
- Stage-1 pack `01_screen/data/shortlist_enriched/ANGX.json`: quarterly and annual XBRL series (revenue, operating income, OCF, SBC, D&A).

**Not re-pulled; taken from bull/bear with their accession numbers, and treated as non-decisive:**
- Form 4 insider purchases.
- S-4/A Homestead / HB LLC terms.
- The 8-K $30M liquidity covenant.
- FY25 10-K option strike buckets.
- Box-office figures.
- IBKR implied vol.

**Calibration**
- `05_calibration/base_rates.json` (start_cap_150M_5B, 7 windows).
