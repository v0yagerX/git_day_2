# ERO (Ero Copper Corp.): Stage-4 Reconciliation (CIO desk)

| Field | Value |
|---|---|
| Ticker | ERO (NYSE + TSX). IBKR conid 491932200, CIK 1853860. Foreign private issuer: files 40-F and 6-K, and insiders file no Form 4. |
| **P0** | **$22.41**: IBKR `get_price_snapshot` last, SMART, status REALTIME, ts 1796849993 = **2026-12-09 20:59:53 UTC**. Bid/ask was $21.34/$22.56 (wide, at the close), prior close $22.14. 52-week high/low $40.79 / $20.35; open 52 weeks ago $23.82. 30-day historical vol 76.2%, underlying IV 66.9%. |
| P0 cross-check | yfinance ERO close on 2026-12-09 was **$22.39** (0.1% below P0). |
| 5x / 10x price | **$112.05 / $224.10**. At 109.6M Y5 diluted shares that is **$12.3B / $24.6B** of equity, against a $2.37B FD market cap today (105.82M x P0). The 52-week high ($40.79, at the copper all-time high) is only **1.82x P0**. |
| EV / TTM adj. EBITDA at P0 | **4.19x**. EV $2,752M = FD cap $2,371M + debt $467.5M + leases $20.7M - cash $114.1M + NCI $6.4M (Q3-26 balance sheet), over TTM adj. EBITDA of $656.6M. |
| Date | 2026-12-09 |
| Inputs | Bull: `02_dossiers/ERO_bull.md` (P0 $21.99 at 18:13 UTC). Bear: `03_redteam/ERO_bear.md` (P0 $21.66 at 19:41 UTC). Stage-1: `01_screen/data/shortlist_enriched/ERO.json`. |
| **Verdict** | **KILL** for the 5-10x mandate. **P5_touch 2.3%, P5_terminal 0.6%, P10_touch 0.1%.** Resolved base-case Y5 = **1.10x P0** (sensitivity range 0.96-1.37x). Probability-weighted Y5 ≈ **1.2x**. |

**Restating both sides at P0 = $22.41.** Both sides used earlier intraday prices, so every multiple of P0 they report is overstated by 1.9% (bull) and 3.3% (bear).

| Case | Original multiple | Restated at $22.41 |
|---|---|---|
| Bull base Y5 ($38.22) | 1.74x | **1.71x** |
| Bull bull Y5 ($101.95) | 4.64x | 4.55x |
| Bull probability-weighted Y5 ($35.7) | 1.62x | 1.59x |
| Bear corrected base Y5 ($18.20) | 0.84x | **0.81x** |
| Bear corrected bull Y5 ($83.52) | 3.86x | 3.73x |

**Where the two sides already agree (verified by me; not in dispute):**
- Both say the honest answer to "P5_touch > 50%?" is **no**. Bull says 4%, bear says 2%.
- Net debt was **$353.5M** at 2026-09-30, down from $501.7M at Dec-25. Available liquidity was **$264.1M** ($114.1M cash + $150M undrawn RCF). Source: Q3-26 PR, acc. 0001628280-26-068971.
- Debt carrying value is **$467.5M**: $400M 6.50% notes due 2030-02-15 ($399.3M) and $50M drawn on the RCF (Q3-26 FS note 10).
- 9M-26 adjusted EBITDA was **$469.8M** and revenue **$895.5M** (Q3-26 PR).
- **Tucumã earned 47.1% of 9M-26 operating income** ($162.7M of $345.3M). **Xavantina earned 34.3%** ($118.5M), with a large part from the non-recurring sale of historic gold-concentrate stockpiles (Q3-26 FS note 3).
- There are no warrants, convertibles or preferreds.
- No scenario on either side reaches 5x at Year 5.

---

## 1. Contradictions resolved

**Primary sources I re-verified in this task (all fetched 2026-12-09):**
- IBKR snapshot.
- EDGAR submissions JSON (CIK0001853860).
- 6-K acc. 0001171843-26-007735 (2026-11-27, suspension) and 0001171843-26-007812 (2026-12-01, remediation plan).
- Q3-26 6-K (acc. 0001628280-26-068971): press release and interim FS.
- FY25 40-F AIF (acc. 0001628280-26-022073).
- Furnas PEA 6-K (acc. 0001171843-26-001025).
- FIL 13G/A (acc. 0000318989-26-000206).
- XBRL companyfacts.
- yfinance: HG=F monthly since 2000, HGZ26/HGH27/HGZ27/HGZ28.CMX, GC=F, BRL=X, ERO, ERO.TO.
- `05_calibration/cond_obs.pkl`, which I re-cut for ERO's observable features.
- One web search on Tucumã restart status.

| # | Issue | Bull | Bear | Ruling | Resolved input |
|---|---|---|---|---|---|
| 1 | **Copper price deck** (largest value driver) | COMEX futures curve x0.95: realized $5.45 (2027), $5.75 (2028), **$5.85** (2029-31) | Flat spot: realized **$5.35** | **Bear** (note 1) | Realized **$5.40 flat** (today's COMEX $5.68 x 0.95) |
| 2 | **Furnas value in the base case** | **$1,799M** in 2031 (0.70x P/NAV on 60% of a $3.2B NPV); construction capex of $150/350/350M in 2029-31; a $300M equity raise | Pre-licence option of about **$450M**; no construction, no raise | **Bear** (note 2) | **$500M** (about 0.28x P/NAV on 60% of $3.2B, less the ≤11% carry) |
| 3 | **Tucumã restart and licence; volumes** | Restart about Q1-27; 72kt consolidated in 2027 and 76kt in 2031 | Restart about Q2-27; 64kt in 2027 and 69kt in 2031; a licence "cliff" on 2027-05-02 | **Unresolved on timing**; bear's licence framing overstated (note 3) | **67 / 80 / 80 / 77 / 72 kt** for 2027-31 (Tucumã 26/35/34/31/27) |
| 4 | **Exit multiple** | 5.5x EV/EBITDA | 5.0x | **Bear** (note 4) | **5.0x** (5.5x as sensitivity) |
| 5 | **Diluted shares at Y5 / funding** | 119.1M (SBC plus $300M raised at $32 in 2030) | 109.6M (SBC only, because Furnas is not built in the base) | **Bear** for the base; dilution moves into the bull branch (note 5) | **109.6M** |
| 6 | **Earnings base: gold stockpile, FX gains, tax** | Agrees gold and FX are one-offs; tax 17% | Tax 20%; stockpile ends mid-2027; mined gold near AISC | **Bear** on tax; **agreed** on the one-offs (note 6) | Tax 20%; stockpile gold 15koz in 2027, then zero; mined 35-45koz/yr |
| 7 | **Calibration** | 4% / 2% / 0.3%, including a x1.1 "depressed entry" factor | 2% / 0.7% / 0.2%, adding x0.8 regulatory and x0.9 dilution factors | **Bear, mostly** (note 7). Re-anchored on a feature-matched cell. | **2.3% / 0.6% / 0.1%** |

### Notes

**1. Copper deck: ruling for the bear (independently verified).**
- **Current prices (yfinance, 2026-12-09):**
  - COMEX front (HG=F) **$5.6825**; HGZ26 $5.6025, HGH27 $5.6825, HGZ27 **$5.935**, HGZ28 **$6.1885**.
  - The curve's contango is 5.9%/yr (Z26 to Z27) and 4.3%/yr (Z27 to Z28). That is in line with financing plus storage carry (the 5-year Treasury was 4.78% on 2026-12-09 per `structural_bounds.json`). It is not evidence of expected appreciation.
- **Where spot sits (my computation, HG=F monthly closes since 2000):**
  - **83rd percentile** of the last 5 years (5-year median $4.32, p90 $6.17).
  - **91st percentile** of the last 10 years (10-year median $3.77).
  - 96th percentile of the last 20 years.
  - The all-time monthly high is $6.59 (Aug-2026).
- **Why the bull's deck is too generous.** Using the futures curve as the base adds about $0.45/lb of realized copper on top of a near-record spot. In my model that adds +0.27x at Y5 (1.37x vs 1.10x).
- **Flat spot is itself not conservative.** Mean reversion from the 83rd-91st percentile would argue for *lower*.
- **Small correction to the bear.** The bear's $5.35 used a slightly stale spot ($5.63). Today's spot gives $5.40.

**2. Furnas: ruling for the bear (independently verified).**
- **What the filings say:**
  - AIF (2026-03-30), Furnas technical-report summary §1.22.1.5: "**The environmental licensing process has not yet commenced**, and delays in obtaining approvals could impact the Project schedule. Formal stakeholder engagement has not yet begun."
  - AIF §1.22.1.4: the "**Class 5** capital cost estimate" has an accuracy range of "-20% to -50% ... +30% to +100%", and "project financing, smelting, and offtake agreements have not yet been established."
  - Q3-26 PR: a Pre-Feasibility Study is "**expected to be published in 2027**."
  - PEA 6-K (2026-02-23): initial capex **$1,280M**; after-tax NPV8 **$2,040M at $4.60 Cu / $3,300 Au** (FX 5.50); "$4.7 billion" at $6.10 / $5,550; a "three-year construction period".
  - On ownership, the PEA 6-K says that only "upon completion of the earn-in requirements and a positive investment decision" does a JV form. VBM then keeps 40% "and will receive a free carry of **up to 11.0%** on future Project construction capital expenditures, **subject to defined thresholds**." **Ero owns 0% today.**
- **Tucumã licensing precedent (AIF).** The preliminary licence was filed on 2012-03-22 and the Installation Licence (LI) was received on **2021-08-30**. That is 9.4 years, though partly under different ownership and pace, so it is an imperfect analogue.
- **Ruling on the bull's base.** It needs an LI by about 2029 to spend $150-350M/yr on construction in 2029-31. With licensing not started as of Mar-2026 and the PFS only in 2027, that is not a base-case assumption. Valuing Furnas at 0.70x P/NAV as a project under construction is therefore unsupported.
- **My value.**
  - My linear interpolation of the two PEA price cases at today's spot ($5.68 Cu, $3,863 Au) gives an NPV of about $3.3B. The bull's $3.2B is therefore reasonable as an NPV.
  - Ero's 60% share less a carry of ≤$141M is about $1.78B.
  - At a pre-licence P/NAV of about 0.28x (judgment; between the bear's 0.25x and the 0.3-0.4x sometimes paid for PFS-stage assets, **UNVERIFIED** generalization) that is **$500M**.
- **Effect.** This single ruling removes about 0.57x from the bull's base, as the bear computed.

**3. Tucumã: timing unresolved; the bear's licence framing is overstated (independently verified).**
- **Suspension facts (6-K 2026-11-27):**
  - "All production activities, including mining and processing ... temporarily suspended."
  - Fines of about **US$2.9M** (BRL 16.8M), plus a disputed municipal fine of US$1.9M.
  - The cause was rainfall of about 275mm in 20 days, "170% above normal seasonal rainfall for the entire month."
- **Plan timing (6-K 2026-12-01).** The company "expects to file the remediation plan ... on or before December 3rd, 2026." It describes restart as following "SEMAS's technical review and approval."
- **No sign of a restart:**
  - **No 6-K after 2026-12-01.** The latest EDGAR filing is the FIL 13G/A on 2026-12-07 (EDGAR submissions, fetched 2026-12-09).
  - My web search (mining-technology, rumbominero, thedeepdive, news.metal.com, clickpetroleoegas) found **no confirmation of plan submission, approval or a restart date** as of 2026-12-09.
- **Licence.** AIF Table 1-11 confirms that **LO 14850/51 ("Mine and Plant operation") runs from May/02/2024 to May/02/2027**. The table note, however, says the permit "**remains valid until such time as renewal application is processed**." The bear's §3.3 framing that SEMAS "will decide the renewal within about 5 months" therefore overstates the cliff. The real risk is conditions attached to the renewal, not a lapse.
- **Contact water.** AIF Table 1-12 confirms wet-season contact water of **227 m³/h at start-up, rising to 834 at Year 5 and 945 at ultimate**. The bear's "3.7x" is correct.
- **Ruling.** Restart timing is genuinely unresolved: there is no evidence for the bull's Q1 or the bear's Q2. I use 26kt from Tucumã in 2027, between the bull's 30kt and the bear's 24kt. For 2030-31 I keep a Tucumã grade decline to 31kt and 27kt. The bear's high-grade depletion figures come from AIF table *images* I could not extract (**UNVERIFIED**), so I do not adopt its 24kt for 2031.

**4. Exit multiple: ruling for the bear (verified for ERO's own multiple).**
- ERO trades at **4.19x** TTM adjusted EBITDA at P0 (SEC balance sheet + IBKR price), on what both sides agree is peak-cycle EBITDA.
- 5.0x on 2031 EBITDA is already a re-rating from today. 5.5x would put a single-country Brazil producer with a short Tucumã high-grade life halfway to Hudbay.
- The peer multiples cited by both sides (HBM 6.5x, CS 8.1x, TECK 4.1x, ATYM 3.7x; yfinance) were **not re-fetched by me**.
- Impact of 5.5x instead of 5.0x: +0.08x (1.18x vs 1.10x).

**5. Share count and funding: ruling for the bear in the base.**
- The bull's 119.1M follows from its own Furnas construction assumption, which I rejected in note 2. With no construction inside the window, no raise is needed: SBC creep of +0.7%/yr takes 105.8M to **109.6M**.
- Dilution does not disappear. It moves into the *success* path, which is exactly where 5x would have to come from.
- **Verified facts behind that dilution risk:**
  - Ero's Furnas share is 60% plus a carry of up to 11 points, so 60-71% of $1.28B, or **$0.77-0.91B**. That is a Class 5 number that could run +30-100%.
  - Liquidity is **$264.1M** (Q3-26 PR).
  - The **Nov-2023 bought deal** issued 9,010,000 shares at US$12.35 ("US$111 million") to build Tucumã (AIF).
  - The $400M notes are due 2030-02-15 (FS note 10).

**6. Earnings base (verified).**
- **Gold stockpile.** Q3-26 PR: gold "recovered from historic concentrate stockpiles increased 47% to a record of **17,414 ounces** at C1 ... $621." Total 2026 Xavantina gold is 75-80koz, "comprising approximately **45,000 ounces** recovered from historic gold concentrate stockpiles."
- **Mined gold:**
  - 2026 guidance was cut to **30,000-35,000 oz**.
  - Mined AISC is **$3,300-3,600/oz** against GC=F at **$3,863** (2026-12-09), so mined gold is near break-even on AISC.
- **FX and tax:**
  - 9M-26 pre-tax income of **$380.8M** includes an FX gain of **$69.6M** (Q3-26 FS income statement).
  - FY25 effective tax rate was **19.35%** ($64.05M / $330.96M; XBRL IncomeTaxExpenseContinuingOperations / ProfitLossBeforeTax).
  - 9M-26's 16.5% ($62.8M / $380.8M) was helped by FX.
  - Ruling: **20%**.

**7. Calibration: mostly bear (independently re-anchored).**
- **Feature-matched anchor.** I re-cut the same survivor-biased panel (`05_calibration/cond_obs.pkl`, 46,187 observations) on ERO's own observable features today:
  - start cap $1-5B (FD cap $2.37B);
  - 30-60% below the 36-month high (22.41 / 40.79 - 1 = -45%);
  - trailing-12-month vol ≥ 55% (ERO 64.6% on monthly log returns; yfinance).
- **Result for that cell:** **P(touch ≥5x) = 9.5%**, P(touch ≥10x) = 1.56%, P(terminal ≥5x) = 2.41%, median terminal multiple 1.04x. n = 1,410 observations, 517 tickers.
- **Comparison cells:**
  - cap $1-5B unconditional: 4.1%;
  - cap $1-5B with vol ≥55%: 9.1%;
  - cap $1-5B with a 30-60% drawdown: 6.1%.
- **The bull's x1.1 "depressed entry" factor is not supported.** Once volatility is controlled for, the drawdown adds almost nothing (9.1% to 9.5%). Using the cell means it is not applied separately.
- **Own-history check (yfinance ERO.TO monthly, Oct-2017 to now).**
  - The best 5-year forward max from any month-end is **5.47x**, from the listing month. The bear's 6.1x uses an intraday low.
  - From the **32 month-ends when copper sat at or above the 80th percentile of its trailing 5 years** (as now, at the 83rd), the best forward max was **3.7x** and the median **2.1x**. That was during a secular copper rally.
  - ERO has **never** touched 5x from a high-copper starting point.

---

## 2. Errors found

1. **Stale P0 on both sides.** Bull $21.99 is -1.9% and bear $21.66 is -3.3% against IBKR $22.41 (20:59:53 UTC). Every multiple of P0 is overstated accordingly (see the restatement table above). Neither is wrong at its own timestamp, but neither is the reference price.
2. **Bear §5.1 row 2 mislabels its baseline.** It says "2031 EBITDA **$392M** becomes $319M, and 2031 net cash **$302M** becomes $47M." Those "from" figures are **not** the bull's published 2031 base, which is adj. EBITDA **$501M** and net cash **+$93M** (bull §5 Y5 table). They appear to be the bear's own model run on the futures deck. The -0.26x attribution is therefore measured against the bear's operating model, not the bull's bridge. This is a sourcing inconsistency and the direction of the conclusion is unchanged.
3. **Stream double count (both sides).**
   - Both haircut forecast gold revenue x0.85 for the Royal Gold stream inside the EBITDA they capitalize, and then *also* deduct the $95.3M deferred-revenue liability from equity.
   - This double counts the same obligation by about $0.87/share (≈0.04x). It is immaterial. I do not deduct it.
4. **Bear Y3 arithmetic.** 2,300 + 250 - 3 - 95 = **2,452**, not 2,454; $22.68, not $22.71. A rounding slip, immaterial.
5. **Bear's licence framing (§3.3).** "SEMAS ... will decide the renewal within about 5 months" ignores the AIF note that the LO "remains valid until such time as renewal application is processed." The bear flags this itself in §9, but its pre-mortem and probability step (x0.8) lean on the cliff framing. I use x0.85.
6. **Bear's "~6.1x" own-history max.** On monthly closes it is 5.47x. This is a basis difference (intraday low vs month-end), not material.
7. **Furnas carry.** The bull's "$200M VBM carry" is UNVERIFIED and labelled as such. The bear's "Ero funds about 71% = $909M" is the *upper bound* of "up to 11.0% ... subject to defined thresholds" (PEA 6-K). Both are assumptions; the range is $0.77-0.91B before any Class 5 overrun.
8. **Stage-1 pack errors:**
   - `debt` = **$55.7M** is the XBRL *current-portion* tag only. Actual carrying debt was $607.1M at Dec-25 and $467.5M at Sep-26 (Q3-26 FS note 10). The Stage-1 *snapshot* EV did use Yahoo's $467.5M correctly.
   - `ebitda_ttm` = $272.1M used the G&A-only D&A tag ($1.5M). Cash-flow D&A was **$115.7M** in FY25 (XBRL AdjustmentsForDepreciationAndAmortisationExpense). The bull caught this.
   - `bull_ceiling_5y` = 11.59x assumed 30% growth and an **18x EV/EBIT** exit, which is not a credible input for a price-taking copper miner.
   - Stage-1 missed the 2026-11-26 Tucumã suspension.
9. **Reverse-solve threshold (model difference, not an error).**
   - Both sides say 5x needs realized copper of about **$8.1-8.15/lb at 7.5x**.
   - My segment-calibrated rebuild, with Furnas built and its ~$0.9B capex included, gets to 5x at about **$7.6/lb at 7.5x** (≈$6.8-7.0 at 10x).
   - That is slightly *more* favourable to the bull, but still about **+41% above today's spot and +21% above the all-time monthly high, sustained from 2027**.

---

## 3. Resolved base case (Year 5 = FY2031)

**Model.** Scratch file `/tmp/claude-0/s/834364320345/scratchpad/ERO/judge/resolved_model2.py`.

**Cost calibration.** Segment costs are calibrated to 9M-26 FS note 3 (verified):
- **Caraíba:** cost of production $187.0M + sales $10.2M. Modelled as 60% fixed.
- **Tucumã:** cost of production $95.0M + sales $25.9M. Modelled as mostly fixed per tonne milled, so unit cost rises as grade falls.
- Copper pounds sold of 116.05M in 9M-26 come from the MD&A as cited by both sides, so this input is not independently re-fetched. The split between mines is derived.

**Other inputs:**
- BRL at 5.68 vs a stronger 2026 average gives a cost factor of x0.93. Cost inflation is 2.5%/yr.
- Gold $3,500 (the agreed input; spot is $3,863), with revenue x0.85 for the stream.
- Capex $290M (2027), $250M (2028), $235M/yr (2029-31). This includes Furnas studies but not construction.
- Start net debt at 2026-12-31 of $320M (Q4 carries the halt).
- Tax 20%; SBC $18M/yr; leases $20M/yr.

| Row | Resolved base (FY2031) | Bull base (for reference) | Bear base (for reference) |
|---|---|---|---|
| Copper (kt) / realized Cu | 72 / $5.40 | 76 / $5.85 | 69 / $5.35 |
| Revenue ($M) | **986** | 1,129 | 919 |
| Adj. EBITDA ($M) / margin | **385 / 39.0%** | 501 / 44% | 319 / 35% |
| Net income ($M) / EPS | **134 / $1.23** | 248 | 84 / $0.77 |
| FCF ($M) / margin (after capex, interest, tax, leases) | **72 / 7.3%** | -142 (after Furnas capex) | -15 |
| Diluted shares (M) | **109.6** | 119.1 | 109.6 |
| Exit multiple (EV/EBITDA) | **5.0x**, so EV $1,924M | 5.5x | 5.0x |
| + Furnas ($M) | **500** | 1,799 | 450 |
| Net cash ($M) | **+277** (cumulative 2027-31 FCF $597M less $320M start net debt) | +93 | +47 |
| - NCI / stream ($M) | -6 / 0 (see error 3) | -95 stream | -95 stream |
| **Equity ($M)** | **2,695** | 4,552 | 1,997 |
| **Price** | **$24.60** | $38.22 | $18.20 |
| **Multiple of P0 ($22.41)** | **1.10x** | 1.71x | 0.81x |

- **Year 3 (FY2029) check:** at 5.0x on EBITDA of $509M, plus net cash $74M and Furnas at about $300M, the price is **$26.96 = 1.20x**.
- **Sensitivities (Y5 multiple of P0):**
  - Futures deck ($5.85 realized): **1.37x**.
  - 5.5x exit: **1.18x**.
  - Bear volumes at $5.35: **0.96x**.
  - Bull volumes, futures deck, 5.5x and Furnas at $1.8B, with no Furnas capex or raise (the bull's upside without its own funding consequences): **2.15x**.
  - Bear copper deck ($4.25-4.50 realized), with Furnas at $100M: **0.25-0.40x**, and net debt back to about $0.33-0.50B.

**Resolved scenario set (Y5):**

| Scenario | Prob. | Key inputs | Y5 x P0 |
|---|---|---|---|
| Bear | 0.34 | Realized $4.25-4.50; Tucumã restart H2-27; Furnas deferred | ~0.3x |
| Base | 0.54 | As above | 1.10x |
| Bull | 0.12 | The bull's bull deck ($6.50, ramping to $7.50); top-of-guidance volumes; Furnas sanctioned and in construction; 7.0-7.5x | ~4.2x (bull 4.55x restated; bear 3.73x restated) |
| **Weighted** | 1.00 | | **≈1.21x** |

**No scenario reaches 5x at Year 5.** P5_terminal is therefore confined to the far right tail of the 12% bull branch.

**What 5x requires (my rebuild).** Realized copper of at least **~$7.6/lb sustained from 2027** (COMEX ≈ $8.0, +41% vs spot, +21% vs the all-time monthly high) at 7.5x, *together with* all of the following:
- top-of-guidance volumes at both mines;
- Furnas licensed, sanctioned and under construction (about $0.9B of capex) without equity;
- no repeat Tucumã stoppage.

**What 10x requires.** About **$13-14/lb at 7.5x**, or **$11-12/lb at 10x**, for $24.6B of equity. There is **no fundamental path to 10x**.

---

## 4. Final probabilities and adjustment chain

**Anchors (`05_calibration/base_rates.json`, start cap $150M-5B, 7 windows):**
- Touch ≥5x: median 5.8% (2.8-7.9%).
- Touch ≥10x: median 1.0% (0.5-2.4%).
- Terminal ≥5x: median 2.6% (0.9-5.9%).

I start instead from the **feature-matched cell** computed in note 7: 9.5% / 1.56% / 2.41%. It is more specific and already contains the volatility and drawdown effects.

**P5_touch**

| Step | Factor | Running | Evidence (verified in this task unless noted) |
|---|---|---|---|
| Anchor: cap $1-5B, 30-60% drawdown, vol ≥55% | | 9.5% | `cond_obs.pkl` re-cut (n=1,410; 517 tickers). ERO: FD cap $2.37B, -45% from the 36-month high, 64.6% 12-month vol. |
| Survivorship | x0.75 | 7.1% | The panel is currently listed names only. The haircut is stricter than the generic x0.8 because high-vol cells carry more selection bias: `survivorship_check.json` null model, selected 30.5% vs unselected 11.1% for the extreme cell. |
| Peak-cycle commodity start | x0.5 | 3.6% | HG=F at the 83rd/91st percentile of its 5/10-year history. 5x needs realized ≥ ~$7.6-8.2 sustained. ERO reached only 1.82x P0 *at* the copper all-time high. From 32 high-copper start months ERO's best 5-year forward max was 3.7x (ERO.TO). |
| No nonlinear volume step inside the window | x0.85 | 3.0% | Furnas licensing "has not yet commenced" (AIF); PFS in 2027 (Q3 PR); 3-year construction (PEA 6-K), so no Furnas tonnes before about 2031+. |
| Live regulatory risk on 47% of operating income | x0.85 | 2.6% | Suspension (6-K 2026-11-27); no plan-approval or restart filing through 2026-12-09 (EDGAR + web); LO renewal due 2027-05-02 but valid while pending (AIF); contact water rising to 834 m³/h (AIF Table 1-12). |
| Success-path dilution | x0.9 | **2.3%** | Furnas share $0.77-0.91B (Class 5) and $400M of 2030 notes against $264.1M of liquidity; 2023 bought-deal precedent (AIF). |
| *(Bull's x1.1 "depressed entry")* | *not applied* | | Already in the anchor. Empirically worth only 9.1% to 9.5% once vol is controlled. |

**Cross-checks on P5_touch:**
- **Fundamental route.** P(COMEX sustained at ≥ ~$8.0-8.6 by about 2030) is about 10-15% (judgment). Multiply by P(Tucumã running, Furnas sanctioned without heavy dilution, multiple ≥7.5x, given copper is there) of about 15-25%. The result is **1.5-3.8%**, centred near 2.5%.
- **Model-free ceiling.** The risk-neutral Doob bound is Q(touch 5x within 5 years) ≤ **25.4%** (`structural_bounds.json`, rf 4.78%). Even the theoretical maximum is half the CIO bar.
- **Final: P5_touch = 0.023.**

**P5_terminal.** 2.41% x 0.75 x 0.5 x 0.85 x 0.85 x 0.9 = **0.59%, so 0.006**.
- Consistency: the resolved bull branch tops out at about 4.2x (range 3.7-4.6x).
- Terminal ≥5x is therefore roughly the top 5% of a 12% branch, about 0.6%.
- P5_terminal ≤ P(bull) = 0.12 and ≤ P5_touch. **Consistent.**

**P10_touch.** 1.56% x 0.75 x 0.5 x 0.85 x 0.85 x 0.9 x **0.3** = **0.11%, so 0.001**.
- The extra x0.3 is there because no fundamental path exists. 10x needs ≥ $11-12/lb copper even at 10x EBITDA, and $24.6B of equity, which would exceed Lundin's and First Quantum's current market caps (as cited by both sides; not re-fetched).
- P10_touch ≤ P5_touch: consistent.
- An acquisition at ≥5x P0 is effectively zero: there is no precedent for a 400% premium on a producing mid-tier miner (**UNVERIFIED** generalization).

**Summary: P5_touch 0.023 | P5_terminal 0.006 | P10_touch 0.001.** The CIO bar (P5_touch > 50%) fails by a factor of about 20.

---

## 5. Verdict: **KILL** (for the 5-10x mandate)

**On the evidence, the bear wins the four disputes that move value:**
- the copper deck;
- Furnas (licensing not started, Class 5 capex, 0% owned today);
- the exit multiple;
- share count consistency.

**The bull's base was built on inputs that do not survive primary-source checking.** Its 1.71x (restated) relied on the contango curve and on Furnas valued as a project under construction by 2029.

**The bear overstated a few things:**
- the May-2027 licence "cliff" (the permit stays valid while renewal is processed);
- a mislabeled baseline in its bridge;
- slightly too much cost inflation.

My segment-calibrated rebuild lands at **1.10x**, above the bear's 0.81x but far below anything relevant to the mandate.

This is **not a short**. At 4.2x EBITDA, with net debt falling fast ($501.7M to $353.5M in 9 months), ERO is a reasonable leveraged copper call. It is not a 5-10x candidate, and it should not stay on the watchlist for this mandate.

**Graveyard entry:** ERO is a 4.2x-EBITDA copper producer bought at a near-record copper price (83rd-91st percentile), so 5x needs realized copper of about $7.6-8.2/lb sustained, Furnas licensed and built without heavy dilution, and a 7.5x multiple, all while the mine that earns 47% of operating income sits under a SEMAS suspension with no restart date. The resolved base case is about 1.1x P0 at Year 5 and P5_touch is about 2.3%, more than 20x below the >50% bar.

---

## 6. Sources

- **IBKR** `get_price_snapshot`, conid 491932200 (SMART): last **$22.41**, ts 1796849993 (2026-12-09 20:59:53 UTC), REALTIME; bid/ask 21.34/22.56; prior close 22.14; misc_statistics (52-week high 40.79, low 20.35, open 23.82); historical vol 0.762; implied_vol_underlying 0.669.
- **SEC EDGAR submissions JSON** CIK0001853860 (fetched 2026-12-09): latest filings are the 13G/A of 2026-12-07 and 6-Ks of 12-01, 11-30 and 11-27. There is no later 6-K.
- **SEC 6-K acc. 0001171843-26-007735** (2026-11-27): [Tucumã suspension, EX-99.1](https://www.sec.gov/Archives/edgar/data/1853860/000117184326007735/exh_991.htm).
- **SEC 6-K acc. 0001171843-26-007812** (2026-12-01): [remediation plan update](https://www.sec.gov/Archives/edgar/data/1853860/000117184326007812/exh_991.htm).
- **SEC 6-K acc. 0001628280-26-068971** (2026-11-02):
  - [Q3-26 PR](https://www.sec.gov/Archives/edgar/data/1853860/000162828026068971/erocopper-pressreleasex202.htm): net debt, liquidity, adjusted EBITDA, guidance, stockpile gold, PFS 2027.
  - [Q3-26 interim FS](https://www.sec.gov/Archives/edgar/data/1853860/000162828026068971/erocopper-fsx2026q3.htm): income statement, cash flow, note 3 segments, note 10 loans.
- **SEC 40-F acc. 0001628280-26-022073** (2026-03-30): [AIF](https://www.sec.gov/Archives/edgar/data/1853860/000162828026022073/a991-2026aif.htm). Covers Furnas §1.18 and §1.22 (Class 5, "licensing process has not yet commenced", up to 11.0% free carry); Tucumã Table 1-11 (LO 14850/51, May/02/2027, "valid until ... renewal processed"); Table 1-12 (contact water); Tucumã licensing history (2012 preliminary licence, LI 2021-08-30); the Nov-2023 bought deal.
- **SEC 6-K acc. 0001171843-26-001025** (2026-02-23): [Furnas PEA](https://www.sec.gov/Archives/edgar/data/1853860/000117184326001025/exh_991.htm). NPV8 $2,040M at $4.60/$3,300; $4.7B at $6.10/$5,550; capex $1,280M; 3-year construction; free carry "subject to defined thresholds".
- **SEC Schedule 13G/A acc. 0000318989-26-000206** (FIL Limited, event 11/30/2026): 2.8% of class.
- **SEC XBRL companyfacts** CIK0001853860: IncomeTaxExpenseContinuingOperations and ProfitLossBeforeTax (FY25: $64.05M / $330.96M); AdjustmentsForDepreciationAndAmortisationExpense (FY25 $115.7M); dei:EntityCommonStockSharesOutstanding (Dec-25 104,192,288); annual revenue and operating income 2020-25.
- **yfinance** (fetched 2026-12-09):
  - Prices: HG=F (monthly since 2000; daily), HGZ26/HGH27/HGZ27/HGZ28.CMX, GC=F ($3,863.1), BRL=X (5.677).
  - ERO daily close $22.39; ERO 12-month vol; ERO.TO monthly since Oct-2017.
- **Web search** (2026-12-09), Tucumã restart status: [mining-technology](https://www.mining-technology.com/news/ero-copper-suspends-mining-processing-tucuma/?.tsrc=rss), [rumbominero](https://www.rumbominero.com/brasil/ero-copper-preve-presentar-el-plan-de-remediacion-para-tucuma/), [thedeepdive](https://thedeepdive.ca/ero-copper-halts-all-production-at-tucuma-after-brazilian-regulator-steps-in/), [news.metal.com](https://news.metal.com/en/newscontent/5YTULNKVKHWQBVLOPND2NXEWJDVXHRRAW2LTYEA-ero-suspends-mining-and-processing-at-tucumã-pending-environmental-approval), [clickpetroleoegas](https://clickpetroleoegas.com.br/agua-acida-escapa-de-mina-de-cobre-e-chega-a-afluente-no-para-apos-multas-de-r-169-milhoes-empresa-prepara-plano-para-tentar-retomar-a-extracao-e-o-beneficiamento-fcmo87/). None confirms plan submission, approval or a restart.
- **Calibration files:** `05_calibration/base_rates.json`, `conditional_rates.json`, `cond_obs.pkl` (re-cut by me), `survivorship_check.json`, `structural_bounds.json`.
- **Stage-1:** `01_screen/data/shortlist_enriched/ERO.json`; `01_screen/shortlist.json` (ERO snapshot EV used Yahoo debt).
- **Scratch:** `/tmp/claude-0/s/834364320345/scratchpad/ERO/judge/resolved_model2.py`, plus the fetched filing text.
