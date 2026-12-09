# MBUU (Malibu Boats, Inc.): Stage-4 Reconciliation (CIO desk)

| Field | Value |
|---|---|
| Ticker / company | MBUU / Malibu Boats, Inc. (Nasdaq; CIK 1590976; Up-C). The fiscal year-end changed from Jun-30 to Dec-31; Jul-Dec 2026 is a transition period. |
| **P0** | **$20.66**: IBKR `get_price_snapshot` conid 143541502 (SMART), `last` 20.66, ts 1796849991 = **2026-12-09 20:59:51 UTC**, status REALTIME, bid/ask 20.22/22.00 (wide, at the close). yfinance cross-check: Dec-2026 monthly bar close $20.64 (fetched 2026-12-09). |
| 5x / 10x price | **$103.30 / $206.60**. All-time high is $93.00 intraday (Mar-2021, yfinance monthly). **The 5x target is above the ATH.** |
| Date | 2026-12-09 |
| Inputs read | `02_dossiers/MBUU_bull.md` (P5_touch 0.04); `03_redteam/MBUU_bear.md` (P5_touch 0.027, KILL); Stage-1 pack `01_screen/data/shortlist_enriched/MBUU.json` |
| **Verdict** | **KILL** (for the 5-10x mandate). Final P5_touch **0.034**, P5_terminal **0.012**, P10_touch **0.002**. Resolved base Y5 = **2.24x P0** |

---

## 1. Contradictions resolved

"Verified" means I re-pulled the fact myself today (2026-12-09) from a primary source: SEC EDGAR submissions, 10-Q or 8-K text, XBRL companyfacts, the MasterCraft 8-K, IBKR, or the calibration files. Files are in `/tmp/claude-0/s/834364320345/scratchpad/MBUU/`.

| # | Issue | Bull | Bear | My evidence | Winner | Verified |
|---|---|---|---|---|---|---|
| 1 | **P0** | $20.19 (IBKR, 18:56 UTC) | $20.66 (IBKR, 20:59:51 UTC) | My IBKR snapshot gives last $20.66 at ts 1796849991 = 20:59:51 UTC. The bull's multiples are overstated by 2.3%: its Base 2.64x is 2.58x at $20.66. | **bear** | yes |
| 2 | **Share count path and equity-issuance capacity** | Y5 Base 18.31M shares (buybacks = 50% of FCF); "no converts, warrants or equity raises exist or are assumed"; earnout paid in cash at FV | Y5 Base 20.06M (buybacks only offset SBC). Zero Q1T buybacks; $300M shelf with ATM language; earnout can be settled in shares; 2.75x leverage gate on buybacks | **All four bear facts verified.**<br>(a) EDGAR: S-3 filed 2026-08-28, EFFECT 2026-09-08, 424B3 2026-09-10, and no 424B5 through 2026-12-09.<br>(b) 424B3: "up to $300,000,000"; "We may engage in at-the-market offerings … rule 415(a)(4)".<br>(c) 10-Q Part II Item 2: "Total — $ — — $70,000", i.e. zero shares bought in Jul-Sep 2026.<br>(d) 10-Q: earnout payable in cash or shares "at the Company's sole discretion"; first set of conditions met; FV $29.268M after a +$1.248M fair-value change in Q1T.<br>(e) 10-Q Note 11: distributions allowed only if leverage ≤ 2.75x and liquidity ≥ $15.0M.<br>**But the bear's "only offsets SBC" contradicts the verified record.** Diluted WASO (XBRL) fell from 20.684M (Sep-23 qtr) to 19.041M (Mar-26 qtr), -7.9% before the 1.52M Saxdor issuance. The 3-year CAGR is -1.2%/yr even including that issuance. | **split.** The bear wins every fact, and the bull's "no equity raises" omitted a live shelf. The bear's flat count ignores a verified buyback habit. **Resolved Y5: 19.43M** (≈ -1.2%/yr; 35% of post-earnout FCF to buybacks; $35M earnout in cash) | yes |
| 3 | **Near-term margin trajectory** | A trough: TTM adj. EBITDA margin 7.9% vs 20.3-20.5% in FY21-23 implies mean reversion | "Margins are still **falling**": TTM 7.9%, Q1T 5.7%, H2-CY26 guide ~5.7% | Q1T 8-K Ex-99.1 guide: Jul-Dec 2026 sales $489-501M, adj. EBITDA $27.3-29.3M (5.7% at midpoints). Q1T adj. EBITDA was "+21.7% to $14.3M".<br>Like-for-like, the bear's comparison is seasonal. H2-CY25 adj. EBITDA = $11.75M (14.3/1.217) + $8.0M (Q2 FY26, bull-cited) = $19.75M on $383.4M of sales = **5.15%**. The H2-CY26 guide is **5.7%, up ~55bp YoY**.<br>However, the legacy business is still declining: legacy segment adj. EBITDA (ex-Saxdor) was $15.16M vs $16.92M (**-10.4%**) (10-Q Note 18). | **split.** The bear's "still falling" compares Jul-Dec with full-year margins. Consolidated margin is flat-to-up YoY, but only because of Saxdor, while legacy profit is still shrinking. The bull's "trough" is not yet evidenced by any turn in the legacy segments. | yes |
| 4 | **Wake franchise: share gain or share loss** | Accepted management's "Malibu continued to gain share" (no figures given) | Malibu segment sales -9.1% and segment EBITDA -46%, while MasterCraft Performance & Wake sales rose +40.5% | **MBUU 10-Q Note 18:** Malibu segment net sales $71.459M vs $78.647M (**-9.1%**); segment adj. EBITDA $5.831M vs $10.896M (**-46.5%**; margin 8.2% vs 13.9%).<br>**MCFT 8-K Ex-99.1 (2026-11-10):** P&W net sales $81.704M vs $58.145M (**+40.5%**); units 457 vs 377 (+21.2%); $/unit +16.2%.<br>Caveats: these are wholesale, not retail, figures. MCFT's prior-year base was depressed, and its quarter ended Oct-4 (four days later). | **bear.** Both facts are verified. Management's share claim has no figures. The highest-margin franchise is shrinking while its closest peer grows. | yes |
| 5 | **Base Y5 revenue and margin** | $1,240M at 12.5% = $155M | $1,150M at 10.5% = $120.8M | Starting point: CY26E $1,026M (Jan-Sep XBRL $235.7M + $295.5M + $252.9M, plus the $242M Dec-qtr guide midpoint).<br>Revenue: legacy +2%/yr (current net price/unit only ~+1%, so this needs some unit recovery) plus Saxdor +8%/yr gives **$1,200M**.<br>Incremental margin: the verified FY23→FY24 GAAP decremental was ~36% (XBRL op. income + D&A, ex the $100M Batchelder settlement, $88.4M impairment and $8.7M ERP write-off that the dossiers cite). FY26 showed ~0% incrementals on acquired growth. Using ~30-33% on +$174M gives **11.5%**. | **split** (derived, not a midpoint). Revenue is closer to the bull. The bear's legacy +1%/yr is a real decline from a trough. | partly (inputs) |
| 6 | **Exit multiple** | Base 6.5x; "the market pays low multiples at peak margins" (4.0-4.6x in FY22-23) | Base 6.0x; "≥7x has never been paid at peak margins"; the two conditions are "mutually exclusive" | **Re-verified FY21-23 EV/adj. EBITDA:** 8.64x / 4.63x / 3.99x, using yfinance Jun closes $73.33 / $52.71 / $58.66 × XBRL diluted WASO + XBRL debt (Jun-23 debt = $0) - cash.<br>**New evidence:** pre-COVID FY17/18/19 EV/GAAP EBITDA was **10.5x / 10.8x / 7.9x** at **16.4-16.7%** GAAP EBITDA margins (XBRL op. income + D&A; Jun closes $25.87 / $41.94 / $38.85). So high margins and high multiples *did* coincide, during a growth phase and on smaller EBITDA. TTM core EV/adj. EBITDA today is ~7.3x. | **bull** for the base (6.5x on 11.5% margins is conservative against history). Both sides' "mutually exclusive" claim is overstated. The bear's narrower claim is true: ≥7x has never been paid on ≥$250M of EBITDA. | yes |
| 7 | **Calibration uplift and terminal anchor** | x1.6 for the deep trough (BC GFC starts, MBUU 2014-16 windows). P5_terminal anchor "typical ~3.7%" | x1.4 (cell 11.0% vs 6.8%, haircut). Terminal anchor 2.60% (median) | **`cond_obs.pkl`:** the cell cap $300M-1B & dd36 60-80% & price $15-50 has n=209, 81 tickers, touch5 **11.0%**, touch10 2.9%, term5 7.7%, median terminal 1.14x (matches the bear).<br>**New:** within this cell, the **52 starts before 2016-06 had 0% 5x touches and a 0.58x median terminal**. Every hit came from windows spanning the 2020-21 COVID boom (post-2016-06 starts: 14.6%).<br>**`base_rates.json` ($150M-5B):** term5 across the 7 windows is 0.93-5.85%, **median 2.60%, mean 2.86%**. The bull's 3.7% is the 2021-06 window only. | **bear** (I go further, to x1.3) | yes |

**Notes on the rulings**
- **Issue 2.** A shelf is capacity, not intent. It matters most in the bear path; in the bull path the stock would be high and dilution small. I therefore treat it as a modest probability drag (x0.95), not the bear's x0.9. The bull's omission of the shelf was still a material disclosure gap.
- **Issue 3. A new fact both sides missed.** Saxdor's 8.0% segment margin carries **no allocated corporate costs**: 10-Q Note 18 says "the Company has not yet allocated corporate costs to this segment". It is not comparable with the other segments' margins.
- **Issue 3. A second fact both sides missed.** A further **$6.0M** of insurance proceeds remains inside accrued legal fees (10-Q accrued expenses, footnote 1; down from $21.0M at Jun-26). A second Starr-type GAAP credit is possible. It should be excluded from any earnings-quality assessment, as the $15.0M credit was.
- **Agreed, not contested (not re-verified):** top-10 dealers at 62.4% of FY26 sales and OneWater at 22.3%; $351.6M of floor-plan repurchase obligations; TRA of $38.7M. The $15.0M Starr credit itself *was* re-verified (10-Q Note 18, footnote 3).

---

## 2. Errors found

1. **Bull: stale P0.** It used $20.19 (18:56 UTC). The IBKR last at 20:59:51 UTC is $20.66, so every bull multiple is overstated by 2.3%.
2. **Bull: P5_terminal anchor overstated.** The bull called 3.7% "typical". That is the 2021-06 window only; the 7-window median is 2.60% (mean 2.86%) per `base_rates.json`.
3. **Bull: sourcing omission.** It stated "no … equity raises exist or are assumed" while a $300M S-3 with rule 415(a)(4) ATM language was effective (EFFECT 2026-09-08).
4. **Bull: trivial arithmetic.** TTM adj. EBITDA components sum to $76.4M (8.0 + 22.7 + 31.4 + 14.3), not $76.5M. This is rounding and immaterial.
5. **Bear: seasonal mis-comparison.** "Margins are still falling" sets the Jul-Dec guide (5.7%) against TTM and full-year margins (7.9-9.9%). The like-for-like H2-CY25 margin was 5.15%, so the guide is up ~55bp YoY.
6. **Bear: "only offsets SBC" share path.** This contradicts verified XBRL history. Diluted WASO fell -7.9% from Sep-23 to Mar-26, before the Saxdor issuance.
7. **Both: "peak margins get trough multiples" generalization.** It was drawn from FY22-23 only. Pre-COVID FY17-19 traded at 7.9-10.8x GAAP EBITDA on 16.4-16.7% margins (XBRL + yfinance).
8. **Both: Saxdor margin comparability.** Saxdor's 8.0% segment margin was compared with other segments although it carries no corporate allocation (10-Q Note 18, footnote 4).

All other headline arithmetic I spot-checked is correct:
- bear FD market cap $425.4M; ex-credit Q1T pre-tax -$6.7M; gross leverage 2.27x;
- shelf = 70.5% of FD market cap; earnout shares 1.42M / 4.08M;
- chain products 2.70% / 0.92% / 0.18%;
- bull EV $549.1M and its Base equity/price.

---

## 3. Resolved base case (Year 5 = FY Dec-2031)

Model: `/tmp/claude-0/s/834364320345/scratchpad/MBUU/model/resolve_model.py`.

**Common starting inputs**
- Opening net debt: $133.4M = face debt $173.75M - cash $40.34M (10-Q / XBRL, 2026-09-30), less a +$15M Dec-2026 quarter seasonal FCF credit.
- D&A: $52M/yr, from the Q1T run-rate (dep. $8.214M + amort. $4.707M per quarter).
- SBC: 0.55% of sales (XBRL TTM).
- Capex: 3.5% of sales (Stage-1 historical average 3.59%).
- ΔNWC: 12% of Δsales.
- Interest 5.5%; tax 25%.
- Recurring "non-recurring" professional fees: $4M/yr, deducted from cash flow.
- TRA payments: $3.3M/yr.
- Buyback price path is solved to a fixed point.

**Scenario-specific inputs**

| Scenario | Revenue path CY27-31 ($M) | Adj. EBITDA margin path | Buybacks (share of post-earnout FCF) | Earnout cash |
|---|---|---|---|---|
| Bear | 960 / 900 / 950 / 990 / 1,020 | 6.5% / 5.5% / 7.0% / 8.0% / 8.5% (2027-28 downturn, then partial recovery) | 0% | $10M |
| Base | 1,045 / 1,090 / 1,135 / 1,170 / 1,200 | 9.0% / 10.0% / 10.8% / 11.2% / 11.5% | 35% | $35M |
| Bull | 1,080 / 1,200 / 1,330 / 1,430 / 1,500 | 10.0% / 12.5% / 15.0% / 16.5% / 17.5% | 50% | $84.2M (maximum) |

| Y5 row | Bear (p=0.38) | **Base (p=0.55)** | Bull (p=0.07) |
|---|---|---|---|
| Revenue | $1,020M | **$1,200M** | $1,500M (8% above the FY23 record of $1,388M) |
| Adj. EBITDA (margin) | $86.7M (8.5%) | **$138.0M (11.5%)** | $262.5M (17.5%, mgmt "mid-cycle baseline"; 92% of the FY23 record of $284M) |
| Net income | $16.6M | **$55.8M** | $148.5M |
| FCF | $31.6M | **$65.5M** | $144.6M |
| Diluted shares | 21.91M (SBC at low prices, no buybacks) | **19.43M** | 18.79M |
| Exit EV/adj. EBITDA | 5.5x | **6.5x** | 7.0x |
| EV | $476.9M | **$897.0M** | $1,837.5M |
| Net cash (+) / net debt (-) | -$21.7M | **+$23.4M** | +$68.2M |
| Remaining TRA | -$22.2M | **-$22.2M** | -$22.2M |
| Equity | $433.0M | **$898.2M** | $1,883.5M |
| **Price** | **$19.76** | **$46.23** | **$100.24** |
| **Multiple of P0 ($20.66)** | **0.96x** | **2.24x** | **4.85x** |

**Base sensitivities** (multiple of P0):

| Exit multiple | 5.0x | 6.0x | 7.0x | 8.0x |
|---|---|---|---|---|
| Base outcome | 1.75x | 2.07x | 2.40x | 2.73x |

| Y5 margin | 9.5% | 10.5% | 12.5% |
|---|---|---|---|
| Base outcome | 1.77x | 2.00x | 2.46x |

**Bull scenario: what 5x needs.** On the bull's net cash and share count, $103.30 requires Y5 adj. EBITDA of:
- **$291M at 6.5x**;
- **$271M at 7.0x**;
- **$237M at 8.0x**;
- $211M at 9.0x.

At 7x the bull lands at **4.85x, just short**. Terminal 5x therefore needs the bull fundamentals **plus** ≥7.3x, or record EBITDA.

**Weighted outcome.** The probability-weighted Y5 multiple is ≈ **1.94x**. This is still above the empirical median terminal of 1.14x for MBUU's exact feature cell (survivor-biased). The scenario set leans optimistic, if anything.

---

## 4. Final probabilities and adjustment chain

### P5_touch

| Step | Factor | Running | Evidence |
|---|---|---|---|
| Outside view | | **5.83%** | `base_rates.json`, $150M-5B, median of 7 windows (range 2.79-7.92%) |
| MBUU feature cell (cap $300M-1B, dd36 -62%, price $15-50) | **x1.3** | 7.58% | The cell is 11.0% vs 6.76% unconditional (1.63x raw). Haircut because the 52 pre-2016-06 starts had **0** hits; every hit relied on the 2020-21 COVID window; and survivorship bias concentrates in drawdown cells (`cond_obs.pkl`, my query). |
| Target above ATH; needs ~record EBITDA | **x0.6** | 4.55% | $103.30 > $93.00 ATH. Needs ~$237-271M of EBITDA (2.9-3.3x CY26E of $82.5M) at 7-8x. Not x0.5, because FY17-19 shows MBUU *has* traded at 7.9-10.8x on mid-teens margins (verified). |
| Near-term fundamentals | **x0.75** | 3.41% | Malibu segment EBITDA -46.5% vs MCFT P&W sales +40.5% (both verified). Legacy segment EBITDA -10.4% (verified). FY27 outlook superseded and Q1T sales below the guided range (Ex-99.1, verified). Partial offset: H2 adj. EBITDA margin up ~55bp YoY, Saxdor-driven. |
| Dilution / capital structure | **x0.95** | 3.24% | $300M ATM-capable shelf, share-settleable earnout, zero Q1T buybacks, 2.75x gate (all verified). Mostly a bear-path effect. |
| Takeout optionality | **x1.05** | **3.40%** | Sector consolidation (MCFT/Marine Products, per both dossiers). The TRA accelerates on change of control. A ≥$2.0B bid is implausible. |

**Scenario cross-check.** P(Bull) 0.07 × P(touch | Bull) ~0.45 gives 3.2%. The market can discount 2030-31 EBITDA of ~$236-262M at 7-8x during 2030. Adding a ~0.3% tail (demand shock or bid) gives **~3.4%**. Consistent.

**P5_touch = 0.034.**

### P5_terminal

2.60% (median) x1.3 x0.6 x0.75 x0.95 **x0.8** = **1.16%**. The extra x0.8 is terminal-specific: one fixed date in 2031, the debt maturity (2031-07-10) in-window, and peak-cycle multiple compression.

Cross-check: P(Bull) 0.07 × P(exit ≥7.3x | Bull) ~0.2 = 1.4%. **P5_terminal = 0.012**, which is ≤ P(Bull) = 0.07, as required because only the Bull can reach 5x at Y5.

### P10_touch

1.03% (median) x1.3 **x0.2** x0.75 x0.95 = **0.19%**.
- $206.60 implies ~$3.9B of equity, about 2x the COVID-peak market cap.
- That needs ~$390-430M of EBITDA at 9-10x, 37-51% above the $284M record.

**P10_touch = 0.002.**

**Ordering checks:** P10_touch 0.002 ≤ P5_touch 0.034; P5_terminal 0.012 ≤ P5_touch 0.034. The CIO bar (P5_touch > 50%) is missed by about **15x**.

---

## 5. Verdict: **KILL** (for the 5-10x mandate)

- **Both analysts already answer "no".** The disagreement is only about how far short MBUU falls.
- **The resolved inputs keep it far short:**
  - 5x is above the all-time high.
  - Even a bull scenario with near-record EBITDA lands at 4.85x at 7x.
  - Each verified near-term datapoint argues against an early turn: shrinking wake profit while MasterCraft grows; legacy EBITDA down 10%; zero buybacks; an effective ATM-capable shelf.
- **Where the bull is right:**
  - The exit multiple is not structurally capped at 4-5x; FY17-19 traded at 7.9-10.8x.
  - Consolidated margins are not "still falling" on a seasonal like-for-like basis.
  - Buybacks are a verified habit.
- **These lift the base case to ~2.2x, not to 5x.**
- **Watchlist is not warranted.** No near-term catalyst (CY27 guide in March 2027; Chubb recovery worth ≤ ~$3.8/share) can move P5_touch materially.

**Graveyard entry.** MBUU's 5x target ($103.30) sits above its $93 all-time high and needs ~$237-271M of EBITDA (near the FY23 record) capitalized at 7-8x, while the verified evidence shows the opposite direction: wake-segment EBITDA -46% as MasterCraft's wake sales rose 40.5%, the guide superseded, zero buybacks, and a $300M ATM-capable shelf. The resolved base case is an ordinary ~2.2x cyclical recovery, and P5_touch ≈ 3.4% falls about 15x short of the >50% bar.

---

## 6. Sources (all fetched 2026-12-09)

**IBKR**
- `get_price_snapshot` conid 143541502 (SMART): last $20.66, ts 1796849991 = 2026-12-09 20:59:51 UTC, bid/ask 20.22/22.00, 52-week $18.41-34.97, REALTIME.

**SEC EDGAR**
- Submissions JSON https://data.sec.gov/submissions/CIK0001590976.json: S-3 2026-08-28 (0001193125-26-372426); EFFECT 2026-09-08; 424B3 2026-09-10 (0001193125-26-386803); no 424B5; 8-K 2026-11-27 (0001590976-26-000081).
- 424B3 https://www.sec.gov/Archives/edgar/data/1590976/000119312526386803/d143643d424b3.htm: $300,000,000; ATM / rule 415(a)(4) language.
- 10-Q (2026-09-30), acc. 0001590976-26-000078, https://www.sec.gov/Archives/edgar/data/1590976/000159097626000078/mbuu-20260930.htm:
  - Part II Item 2 (zero repurchases);
  - Note 11 (2.75x / $15M distribution test);
  - Note 18 segment table and footnotes 3-4 (Starr $15.0M credit; Saxdor carries no corporate allocation);
  - earnout "sole discretion" and FV roll-forward $28,180K → $29,268K;
  - accrued expenses ($6.0M remaining insurance proceeds).
- 8-K Ex-99.1 Q1T, acc. 0001590976-26-000075, https://www.sec.gov/Archives/edgar/data/1590976/000159097626000075/exhibit991-q12027earningre.htm: guidance; FY27 outlook "superseded"; adj. EBITDA +21.7% to $14.3M; "Malibu continued to gain share".
- XBRL companyfacts https://data.sec.gov/api/xbrl/companyfacts/CIK0001590976.json: cash, LongTermDebt (Jun-21 $143.3M; Jun-22 $119.6M; Jun-23 $0), equity incl. NCI $535.8M, FY17-19 revenue / op. income / D&A / diluted WASO / debt / cash, contingent-consideration tags.
- MasterCraft 8-K Ex-99.1 (2026-11-10), https://www.sec.gov/Archives/edgar/data/1638290/000119312526454450/mcft-ex99_1.htm: P&W $81,704K vs $58,145K (+40.5%); units 457 vs 377.

**Market data**
- yfinance 1.8: MBUU monthly closes Jun-17 $25.87, Jun-18 $41.94, Jun-19 $38.85, Jun-21 $73.33, Jun-22 $52.71, Jun-23 $58.66; ATH $93.00 (Mar-2021); Dec-2026 $20.64.

**Calibration**
- `05_calibration/base_rates.json`
- `05_calibration/cond_obs.pkl` (my cell query and pre/post-2016-06 split)
- `05_calibration/survivorship_check.json`

**Stage-1 / 2 / 3 files**
- `01_screen/data/shortlist_enriched/MBUU.json`
- `02_dossiers/MBUU_bull.md`
- `03_redteam/MBUU_bear.md`

**Cited from the dossiers, not re-verified by me:** FY21-23 adj. EBITDA ($190.1M / $246.5M / $284.0M); Q2 FY26 adj. EBITDA $8.0M; the $100M Batchelder settlement; dealer concentration; TRA $38.7M; floor-plan obligations; OneWater / MarineMax facts; consensus figures.

**Model:** `/tmp/claude-0/s/834364320345/scratchpad/MBUU/model/resolve_model.py`
