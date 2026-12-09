# KLIC (Kulicke and Soffa Industries, Inc.): Stage-4 Reconciliation (CIO desk)

| Field | Value |
|---|---|
| Ticker | KLIC (Nasdaq), IBKR conid 270963, CIK 56978. The fiscal year ends on the Saturday closest to Sep 30. |
| **P0** | **$60.16**: IBKR `get_price_snapshot` last, SMART, status REALTIME, ts 1796857116 = **2026-12-09 22:58:36 UTC**. This is an after-hours print. Bid/ask was $59.60/$61.48 and the prior close $58.95. IBKR 52-week low/high: $44.48 / $135.80; 52-week open $47.66; 13-week low $52.99. |
| P0 cross-check | yfinance shows a 2026-12-09 regular-session close of **$59.28**, 1.5% below P0. Per protocol I use the IBKR last price. Using $59.28 would raise every multiple of P0 below by 1.5%, which changes no conclusion. |
| 5x / 10x price | **$300.80 / $601.60**. At 54.0M diluted shares that is a **$16.2B / $32.5B** market cap, against $3.27B today (FD 54.37M x P0). 5x is **2.2x the June-2026 mania high** of $135.80. |
| Date | 2026-12-09 |
| Inputs | Bull: `02_dossiers/KLIC_bull.md` (P0 $57.98 @ 18:03 UTC). Bear: `03_redteam/KLIC_bear.md` (P0 $57.87 @ 19:41 UTC). Stage-1 pack: `01_screen/data/shortlist_enriched/KLIC.json`. |
| **Verdict** | **KILL** for the 5-10x mandate. **P5_touch 2.3%, P5_terminal 0.8%, P10_touch 0.3%.** Resolved base-case Y5 = **1.57x P0** (range 1.22-1.81x). Probability-weighted Y5 = **~1.30x**. |

**P0 restatement.** Both sides used intraday prices 3.6-4.0% below my P0, so every multiple of P0 they report is overstated by that much. Restated to $60.16:

| Case | Original multiple | Restated |
|---|---|---|
| Bull base Y5 ($146.55) | 2.53x | 2.44x |
| Bull 10x-case Y5 ($558.24) | 9.63x | 9.28x |
| Bear corrected base ($92.7) | 1.60x | 1.54x |
| Bear corrected bull at 15x ($285.8) | 4.94x | 4.75x |

**Where the two sides already agree (verified, not disputed):**
- KLIC has $0 funded debt, no ATM/S-3, no converts and no warrants.
- Cash plus short-term investments was $517.0M at 2026-10-03 (XBRL: $329.03M + $188.0M).
- FY26 revenue was $1,182.9M (+80.9%), and ball bonding drove $475.0M of the $528.9M increase (10-K FY26 MD&A segment table).
- Both sides say the honest answer to ">50% for 5x" is **no**. The disputes below are about *how far* below the bar it is and what the base case is worth.

---

## 1. Contradictions resolved

**Primary sources re-verified in this task (all fetched 2026-12-09):**
- SEC XBRL companyfacts CIK0000056978, the full annual series FY09-FY26.
- 10-K FY26 full text (accn 0000056978-26-000040).
- Q4 FY26 8-K Ex-99.1 (accn 0000056978-26-000038).
- 10-K FY22 full text (accn 0000056978-22-000136).
- IBKR snapshot.
- yfinance 1.8: daily and monthly KLIC prices, consensus. These are secondary sources.

| # | Issue | Bull | Bear | Ruling | Resolved input |
|---|---|---|---|---|---|
| 1 | **Cycle position and FY31 revenue** (largest value driver) | FY27-31: $1.70 / 1.50 / 1.65 / 1.90 / **2.10B**. Only a -12% dip, then new highs; 12.2% CAGR. | $1.69 / 1.30 / 1.25 / 1.50 / **1.75B** | **Bear** (note 1) | $1.69 / 1.35 / 1.25 / 1.50 / **$1.75B** |
| 2 | **FY31 GAAP operating margin** | 25% | 22% | **Bear**: margin follows the revenue ruling (note 2) | **22%** (EBIT $385M) |
| 3 | **Exit multiple** | 12x EV/EBIT | 10x (7-12x) | **Bear** (note 3) | **10x** (7x / 12x sensitivity) |
| 4 | **FY31 net cash; FCF conversion; AR quality** | $1.47B (85% FCF/NI, $60M/yr buybacks) | $1.19B ("net cash went nowhere"; through-cycle FCF $156M/yr) | **Split**: bear's *level* is near right, but its *argument* is wrong (note 4) | **$1.27B** (90% FCF/NI, $30M/yr buybacks) |
| 5 | **Diluted share count, FY31** | 53.0M (-0.5%/yr) | 54.37M flat | **Split** (note 5) | **54.0M** |
| 6 | **Advanced Solutions (TCB) value** | Fills ~$500M capacity at 4-6x EV/S, worth $2-3B, "roughly today's EV" | No sum-of-parts premium: segment is loss-making, mixed with LED, sub-scale | **Bear** on valuation. Bull is right that the AI-related volume is real and growing (note 6). | No SOTP premium; upside captured only in the 2% bull branch |
| 7 | **Calibration and own-history anchor** | 4% / 1.5% / 0.5%; own-history 4.5%; 10x own-history 0% | 2.1% / 0.7% / 0.3%; own-history 5.7%; near-peak 0% | **Bear, mostly.** Bull is right on the 4.5% anchor; bear is right on the 10x figure and on the cycle discount (note 7). | **2.3% / 0.8% / 0.3%** |

**Notes**

**1. Cycle position and revenue (independently verified).**
- **Annual revenue history (XBRL `SalesRevenueNet` / `Revenues`, $M):**

| FY | Revenue | FY | Revenue |
|---|---|---|---|
| FY09 | 225 | FY18 | 889 |
| FY10 | 763 | FY19 | 540 |
| FY11 | 830 | FY20 | 623 |
| FY12 | 791 | FY21 | 1,518 |
| FY13 | 535 | FY22 | 1,504 |
| FY14 | 569 | FY23 | 742 |
| FY15 | 536 | FY24 | 706 |
| FY16 | 627 | FY25 | 654 |
| FY17 | 809 | FY26 | 1,183 |

- **Drawdowns from each peak:** -32% (FY13), -39% (FY19), -51% (FY23).
- **Growth rates:**
  - Trough-to-trough FY15 to FY25 is 2.0%/yr.
  - Peak-to-peak FY11 to the FY27 consensus ($1.69B) is ~4.5%/yr.
  - The bull's FY31 of $2.1B is 24% above the FY27 consensus *peak*. That requires a 12.2% CAGR from an up-cycle base, a rate KLIC has never sustained across a cycle.
- **Backlog precedent** (verified in both 10-Ks):
  - FY21 backlog was **$787.2M** (FY22 10-K: "Backlog $510,145 / $787,241"). FY21 bookings were $2,177.0M.
  - FY22 revenue was flat, and then FY23 fell 51%.
  - FY26 backlog is **$720.3M**, against $245.3M (10-K FY26 Item 1). The 10-K says a majority of orders can be cancelled "with limited or no penalties".
- **Purchase commitments.** Inventory purchase obligations are **$608.65M**, $607.2M of it due within one year (10-K FY26 Item 7). That is about 1.9x the $316.1M at FY22-end (10-K FY22), which preceded the FY23 collapse and the FY24 $57.3M inventory write-down (XBRL `InventoryWriteDown`).
- **China and concentration** (10-K FY26 Note 15/16):
  - China destination sales were $795.4M (67.2%), against $363.6M.
  - Haoseng was 16.1% of revenue and 32.6% of AR; Tianshui Huatian 13.5% and 22.2%.
- **Consensus** (yfinance, 3 analysts): FY27 $1.69B; FY28 $1.565B (range $1.07-1.815B).
- **My path.** I keep the bear's shape but set FY28 at $1.35B, between the bear ($1.30B) and consensus ($1.565B), since the FY21-23 analog had a one-year lag. FY31 = $1.75B already assumes Advanced Solutions growth (+$56.9M AI-related volume in FY26) carries FY31 back to the FY27 peak. That is generous, not conservative.
- **Supporting data:** of the 60 monthly starts in near-peak calendar years (2010, 2011, 2017, 2018, 2021), the median 5-year terminal multiple was 1.83x (yfinance monthly, my calc).

**2. Operating margin (independently verified).**
- The FY22 peak GAAP OPM was **31.26%** ($470.07M / $1,503.62M), on opex of **$278.2M** (XBRL `OperatingExpenses`).
- FY26 GAAP opex was **$360.8M**.
- The Q1 FY27 GAAP opex guide is **$98.9M ±2%** (non-GAAP $89.0M), i.e. ~$396M annualized (Ex-99.1 outlook table).
- At $1.75B revenue, a 47-48% GM and ~$445M opex (3%/yr growth from FY27), EBIT is $377-404M, or 21.5-23%. **22% is the right input.**
- The bull's 25% is internally consistent only with its own $2.1B revenue. The margin dispute is therefore derivative of note 1.

**3. Exit multiple (independently verified).**
- **Method:** yfinance closes of $58.67 (2021-10-01) and $38.53 (2022-09-30), times XBRL diluted WASO or shares outstanding, minus XBRL cash plus STI ($739.8M FY21; $775.5M FY22).

| FY-end | EV/EBIT | EV/S | P/E |
|---|---|---|---|
| FY21 | 7.0-7.2x | 1.9-2.0x | 9.9-10.2x |
| FY22 | 3.0-3.4x | 0.95-1.05x | 5.1-5.4x |

  - Both sides' historical figures check out; the small differences come from the share basis.
- **Today:** EV is $2.75B, which is 13.0x TTM EBIT and **15.9x the FY21-26 average EBIT** ($173M).
  - The market already capitalizes *normalized* earnings at a mid-teens multiple.
  - It pays 3-7x for earnings it believes are peak.
- **Implication.** The bull's FY31 sits 24% above the prior peak, so 12x on it double-counts the peak. 10x on an FY31 that is (per note 1) back near peak levels is a fair midpoint.

**4. Net cash, FCF and AR (independently verified; split).**
- **The bear's framing is wrong.**
  - FY21-26 FCF was $933.6M against net income of $971.7M (XBRL OCF less capex): **96% conversion**, and a 14.8% FCF/revenue margin.
  - Cash plus STI stayed near $530M at FY20 and $517M at FY26 because **$619.3M of buybacks** (XBRL `PaymentsForRepurchaseOfCommonStock`, FY21-26) and ~$245M of dividends were returned. Weak cash generation was not the cause.
  - The bull's base FCF margin (16-18%) is only modestly above history. The real gap is revenue (note 1), not conversion.
- **The bear's AR flag is correct and verified.**
  - The allowance for doubtful accounts is **$0** at FY26 (XBRL `AllowanceForDoubtfulAccountsReceivableCurrent`) on $425.2M of AR.
  - Haoseng plus Huatian hold ~$233M (54.8% of AR, 10-K Note 16).
  - Mitigant: in the last down-cycle AR liquidated without an allowance build. This is a tail risk, not a base-case haircut.
- **Resolved FY31 net cash: $1.27B.** Inputs: 90% FCF/NI (below the 96% history, to allow for working-capital and inventory-commitment risk), $0.82/sh dividends, $30M/yr buybacks, and a 3% yield on cash (FY26 interest income was $18.1M, Ex-99.1).

**5. Share count (independently verified; split).**
- Basic shares: 51.92M (2025-10-04), then 52.30M (2026-10-03), then **52.88M** (2026-11-13 cover) (XBRL / dei). FY26 buybacks were only **$10.49M**.
- **Against the bear:**
  - The company's own Q1 FY27 diluted-share basis is **~53.5M** (Ex-99.1). The 54.37M "FD" figure counts every unvested RSU and PSU gross.
  - KLIC bought back $598M in FY22-FY25 when the stock was low, so buybacks tend to restart in down-cycles.
- **Against the bull:** -0.5%/yr needs ~$60M/yr of buybacks, against a FY26 run-rate of $10.5M and new-CEO awards.
- **Resolved: 54.0M.** The price effect is ±1.5%, which is immaterial.

**6. Advanced Solutions (independently verified).**
- **10-K FY26 MD&A:** AS revenue rose $40.0M, made up of:
  - **+$56.9M of general-semiconductor volume** "driven by strong demand related to artificial intelligence adoption, global data center buildouts";
  - partly offset by **-$15.1M of LED**.
  - So AS still mixes TCB with legacy LED, and TCB-only revenue is UNVERIFIED.
- **Segment operating income** (10-K segment table):

| FY | AS operating income | Note |
|---|---|---|
| FY24 | -$155.35M | |
| FY25 | +$49.4M | Includes the **$71.1M Project reimbursement** credit |
| FY26 | **-$38.37M** | |

- **The bear overstates one point.** It cites the AS gross-margin fall from 58.0% to 44.4% as execution evidence. But the 10-K says FY25 AS "included revenue recognized from delivered products relating to the cancellation of a prior project", which flatters the FY25 base.
- **Net assessment.**
  - The AI-related volume is real, but small (~5% of revenue).
  - The segment is loss-making, and its ~$500M capacity is capacity, not revenue.
  - A $2-3B sum-of-parts value is not supportable on verified data.

**7. Calibration (independently verified).**
- **Method:** yfinance monthly bars, unadjusted for dividends, 264 starts from 2000-01 to 2021-12, measured against the monthly High within 60 months.
- **5x touch: 12 of 264 starts = 4.5%** (11 on closes, 4.2%).
  - This matches the bull and **does not reproduce the bear's 5.7% / 15 starts**.
  - All 12 touches started at troughs: 2002-09; 2008-11 to 2009-03; and 2016-04 and 2016-06 to 2016-10.
  - **Near-peak calendar years** (2010-11, 2017-18, 2021): **0 of 60** starts touched 5x.
- **10x touch: 1 of 264 = 0.4%** (start 2009-02 at $1.35). The bear is right; the bull's "0%" is wrong.
- **Valuation at the trough starts vs today.** The FY16-end EV/S was **0.58x** ($12.93 x 70.42M shares minus $547.9M cash plus STI, on $627.2M revenue). Today it is **2.33x**. The bear's trough contrast is verified.
- **Realized volatility** (yfinance daily log returns, my calc):

| Window | Realized vol |
|---|---|
| 1-year | 64.4% |
| 3-year | 49.9% |
| 10-year | 46.3% |
| 15-year | 42.2% |

  - The bull's extra x1.2 for "high volatility" rests on the boom-bust-inflated 1-year and 30-day figures.
- **The bull's round-up violates the calibration rules.** Its chain ended at 3.7% and was then "rounded up toward the own-history 4.5%".

---

## 2. Errors found

| # | Side | Error | Evidence | Impact |
|---|---|---|---|---|
| 1 | Both | P0s were intraday ($57.98 / $57.87), against an IBKR last of $60.16 at fetch | IBKR snapshot, 22:58:36 UTC | All multiples of P0 overstated by 3.6-4.0% (restated in the header) |
| 2 | Bull | Rounded P5_touch from 3.7% **up** to 4% "toward own-history 4.5%" | Bull §6 | Violates "move only on verified evidence" |
| 3 | Bull | Own-history 10x touch rate stated as "0%" | My recompute: 1/264 = 0.4% (2009-02 start). The bear's 0.4% is correct. | Small |
| 4 | Bull | 12x EV/EBIT applied to FY31 EBIT built on revenue 24% above the FY27E peak, which double-counts the peak | FY21-end 7.0-7.2x and FY22-end 3.0-3.4x (XBRL + yfinance) | Base Y5 overstated: $146.55 vs a resolved $94.7 |
| 5 | Bull | Volatility counted twice: x1.5 (optionality plus valuation slack) and x1.2 (vol), using 64% 1-year / 91% 30-day vol | 10-year realized vol is 46%, 15-year 42% | P5_touch inflated by ~1.2x |
| 6 | Bull | DSO/DIO table says "x 91 days", but the 2025-10-04 row (DSO 101, DIO 163) uses 98 days (14-week Q4 of a 53-week FY25). At 91 days it is 94/151, as the bear shows. | XBRL AR $183.5M, revenue $177.6M, COGS $96.3M | Labeling inconsistency only. 98 days is defensible for a 14-week quarter. |
| 7 | Bull | FY26 buybacks "$10.4M" | XBRL $10.49M | Trivial rounding |
| 8 | Bear | Own-history unconditional 5x touch "5.7% (15 start months; Apr-16 to Dec-16)" | My recompute: 12/264 = 4.5% (highs). 2016 touches were Apr and Jun-Oct only. | Not reproduced. The qualitative "all trough starts" point holds. |
| 9 | Bear | "Every 5-year window since FY10 contains a revenue drop of at least 32%" | False for FY14-FY18: the worst annual change was -5.6% (FY15 $536.5M vs FY14 $568.6M, XBRL) | Overstatement. It holds for windows starting at peaks, which is the relevant case. |
| 10 | Bear | "Net cash went nowhere" / "through-cycle FCF $156M/yr vs bull's ~$290M/yr" used to argue poor cash quality | FCF/NI FY21-26 = 96%, FCF/revenue 14.8%. Cash was flat because $619.3M of buybacks and ~$245M of dividends were paid out. The comparison mixes an average revenue of $1.05B with $1.77B. | Misleading framing, though the bear's resulting net-cash level is near mine |
| 11 | Bear | AS GM decline from 58.0% to 44.4% cited as execution evidence | 10-K: the FY25 AS base included revenue from the cancelled Project | Overstated; I removed the bear's extra x0.9 |

No arithmetic errors were found in the core bridges of either side. I re-derived:
- the bull's Y5 cases: $146.55, $61.54 and $558.24;
- the bear's corrected cases: $92.7, $71.4/$106.8, and $395.1;
- the 5x EBIT hurdles: bull $931M at 15x, bear $962M at 15x.

---

## 3. Resolved base case (Year 5 = FY31, ending ~2031-09-27)

**Assumptions** (scratchpad `rebuild.py` / `scen.py`, computed 2026-12-09):
- Start: net cash $517.0M; tax 21%; 3% yield on net cash; dividends $0.82/sh.
- Buybacks $30M/yr, so diluted shares stay flat at 54.0M.
- FCF = 90% of net income.

| FY | Revenue $M | GAAP OPM | EBIT $M | Net income $M | FCF $M | Net cash (year-end) $M |
|---|---|---|---|---|---|---|
| FY27 | 1,690 | 24% | 406 | 333 | 299 | 742 |
| FY28 | 1,350 | 16% | 216 | 188 | 169 | 837 |
| FY29 (Y3) | 1,250 | 13% | 162 | 148 | 133 | 896 |
| FY30 | 1,500 | 19% | 285 | 246 | 222 | 1,044 |
| **FY31 (Y5)** | **1,750** | **22%** | **385** | **329** | **296** | **1,266** |

| Y5 valuation | 7x EV/EBIT | **10x EV/EBIT (base)** | 12x EV/EBIT |
|---|---|---|---|
| EV $M | 2,695 | **3,850** | 4,620 |
| Equity (EV + net cash) $M | 3,961 | **5,116** | 5,886 |
| Diluted shares | 54.0M | **54.0M** | 54.0M |
| Price | $73.34 | **$94.73** | $108.99 |
| **Multiple of P0 ($60.16)** | 1.22x | **1.57x** | 1.81x |
| Implied P/E on FY31 NI | 12.0x | 15.6x | 17.9x |

- Cumulative dividends add ~$4.10/share, about 1.64x on a total-return basis.
- **The base case sits inside the outside-view median terminal range of 1.1-1.8x.**

**Scenario set** (same engine):

| Scenario | Weight | FY31 revenue / OPM | Exit | Y5 price | x P0 |
|---|---|---|---|---|---|
| Bear: FY28-29 trough like FY23, China localization | 0.40 | $1.20B / 14% (path 1.65 / 0.95 / 0.90 / 1.05 / 1.20) | 10x | $44.3 | 0.74x |
| Base | 0.58 | $1.75B / 22% | 10x | $94.7 | 1.57x |
| Bull: AS scales to ~$1B, core holds, OPM at the all-time peak | 0.02 | $3.0B / 30% (path 1.80 / 1.70 / 2.10 / 2.50 / 3.00) | 15x (18x) | $295.3 ($345.3) | 4.91x (5.74x) |

- **Probability-weighted Y5: ~1.30x.**
- Only the bull branch at an exit of ≥~15.3x EV/EBIT reaches 5x at Y5.
- **What 5x requires** at Y5 (net cash ~$1.27B, 54.0M shares): EBIT of $999M at 15x, which is **~$3.3B revenue at a 30% OPM**; or $749M at 20x, which is ~$2.5B at 30%.
- Either way, revenue must be at least 2.1x the all-time peak, margins at or near the 31.3% record, *and* the multiple must be one KLIC has never held on real earnings.

---

## 4. Final probabilities and adjustment chain

**Anchor.** From 05_calibration/base_rates.json, $150M-$5B start caps, P(touch ≥5x in 60 months) across the 7 windows is 5.19, 2.79, 7.92, 6.79, 7.54, 5.83 and 5.58%. **The median is 5.8%.**

**P5_touch chain:**
1. **5.8%**: base-rate median.
2. **x0.75 = 4.35%**: survivorship haircut. The anchor is survivors-only and flagged as biased upward.
3. **x1.4 = 6.1%**: verified name-specific upside.
   - Realized vol is 46-64% (10-year to 1-year).
   - IBKR shows a 2.85x move inside 2026 ($47.66 52-week open to the $135.80 high).
   - AI-related AS volume grew +$56.9M (10-K MD&A); panel/TCB optionality.
   - Zero funded debt; net cash is 16% of FD market cap.
   - I reject the bull's separate x1.2 vol factor: long-run vol of 42-50% is ordinary for this cohort.
4. **x0.45 = 2.74%**: cycle-peak start.
   - FY27 consensus of $1.69B exceeds every prior peak (FY21 $1.518B, XBRL).
   - The $720.3M backlog is close to FY21's $787.2M, which preceded a -51% year.
   - Purchase obligations of $608.65M are ~1.9x FY22-end.
   - In KLIC's own history, 0 of 60 near-peak starts touched 5x, and all 12 touches came from trough starts at ~0.6x EV/S, against 2.33x now.
   - 5x = 2.2x the 52-week high.
5. **x0.85 = 2.33%**: concentration and geopolitics.
   - China is 67.2% of revenue and 81.6% of FY26 growth.
   - Two Chinese customers are 29.6% of revenue and 54.8% of AR, with a $0 allowance.
   - Advanced-packaging products are subject to EAR/BIS controls (10-K).
6. **x1.0**: Advanced Solutions execution. I drop the bear's extra x0.9, because step 3 is already net of AS losses and the bear's GM argument is partly a Project artifact (note 6).
7. **x1.0**: an acquisition at ≥5x ($16.2B for a cyclical wire-bonder) adds nothing material.

**P5_touch = 2.3%.**
- Cross-checks:
  - A zero-drift GBM at σ = 45% gives 4.5%, and at σ = 50% gives 6.1% (my calc). These are upper bounds that ignore mean reversion from peak earnings.
  - KLIC's unconditional own-history rate is 4.5%, and its near-peak rate is 0/60.
- 2.3% is about half the unconditional figures, which is consistent with a peak-cycle start.

**P5_terminal = 0.8%.**
- Touch x ~0.35. Base-rate terminal/touch ratios run 0.33-0.74 by window, and KLIC's own trough-start ratio is 7/12. A peak-start cyclical belongs at the low end.
- Consistency: ≤ P(bull) = 2%, and only part of the bull branch (exit ≥15.3x) clears 5x at Y5 ✓.

**P10_touch = 0.3%.**
- 2.3% x ~0.15 (base-rate 10x/5x touch ratio of 0.09-0.30).
- KLIC's own 10x rate is 0.4%, from a single 2009 trough start at $1.35.
- $601.60 is a $32.5B market cap, 4.4x the mania high. Even the bull branch at 18x stops at 5.7x.

**Ordering:** P10_touch 0.3% ≤ P5_terminal 0.8% ≤ P5_touch 2.3% ✓.

**CIO bar (P5_touch > 50%): FAILS by ~22x.**

---

## 5. Verdict: **KILL** (5-10x mandate)

- **The resolved disputes all go one way.** The four inputs that move value (revenue level, margin, exit multiple and calibration) resolve to the bear on the evidence. The two splits (net cash and shares) move value by less than ±5%.
- **What the bull gets right:**
  - a verified 4.5% own-history anchor;
  - real AI-related AS growth;
  - a clean, debt-free balance sheet with 96% through-cycle FCF conversion.

  None of these changes the arithmetic. The resolved base case is **1.57x in 5 years**, and 5x needs ~$3.3B of revenue at a record margin and a ≥15x multiple from a business whose revenue has fallen ≥32% after every prior peak.
- **Not a fraud or balance-sheet short.** This is a peak-cycle, China-concentrated cyclical whose AI-packaging re-rating already happened once in 2026 and fully unwound (-57% from $135.80).
- **Re-open trigger (different mandate).** Look again only at a trough-type setup: EV/S ≤ ~1x, or revenue back near ~$700M with backlog rebuilding. Every one of KLIC's historical 5x episodes started from that kind of setup. Separately, if FY27 Advanced Solutions revenue exceeds $250M with a segment profit, that would raise the bull branch weight.

**Graveyard entry:** KLIC dies on cycle arithmetic, not fraud: FY26's +81% was a China ball-bonder capacity build (82% of growth, 67% of revenue), FY27 consensus already exceeds every prior peak, and every prior peak was followed by a 32-51% revenue drop, so the resolved Year-5 value is ~1.6x P0. Reaching 5x ($300.80, 2.2x the 2026 mania high) would need ~$3.3B revenue at a record 30% margin and a ≥15x EBIT multiple KLIC has never held. That puts P5_touch near 2%, far below the >50% bar.

---

## 6. Sources (all fetched 2026-12-09)

**Market data**
- IBKR `get_price_snapshot` conid 270963: last $60.16, ts 1796857116 (2026-12-09 22:58:36 UTC), bid/ask $59.60/$61.48, prior close $58.95, status REALTIME, misc statistics (52-week high $135.80, low $44.48, open $47.66; 13-week low $52.99).
- yfinance 1.8 (KLIC):
  - daily history: 2026-12-09 close $59.28; FY-end closes $58.67 (2021-10-01) and $38.53 (2022-09-30); realized vol;
  - monthly history 1999-12 to 2026-12: own-history touch rates;
  - `revenue_estimate` / `earnings_estimate`: FY27 $1.6908B / $7.11; FY28 $1.5649B (range $1.07-1.815B) / $7.65;
  - `info`: target mean $77, 3 analysts.

**SEC XBRL companyfacts CIK0000056978**
- Revenues / SalesRevenueNet FY09-FY26.
- OperatingIncomeLoss, NetIncomeLoss, OperatingExpenses.
- CashAndCashEquivalentsAtCarryingValue, ShortTermInvestments.
- PaymentsForRepurchaseOfCommonStock, PaymentsOfDividendsCommonStock.
- AllowanceForDoubtfulAccountsReceivableCurrent, InventoryValuationReserves, InventoryGross, InventoryWriteDown.
- AssetImpairmentCharges, GoodwillImpairmentLoss.
- CommonStockSharesOutstanding, WeightedAverageNumberOfDilutedSharesOutstanding, dei:EntityCommonStockSharesOutstanding.

**SEC filings**
- 10-K FY26, accn 0000056978-26-000040: https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm
  - backlog $720,306K vs $245,280K; cancellation language;
  - inventory purchase obligations $608,650K;
  - segment table and MD&A (AS +$56.9M AI / -$15.1M LED; AS operating income FY24 -$155.35M, FY26 -$38.37M; $71.1M Project reimbursement);
  - customer concentration (Haoseng 16.1% revenue / 32.6% AR; Huatian 13.5% / 22.2%);
  - China destination $795,397K; 56.3% to China-headquartered customers; buyback program through 2029-12-02.
- 8-K Ex-99.1 Q4 FY26, accn 0000056978-26-000038: https://www.sec.gov/Archives/edgar/data/56978/000005697826000038/ex991liveq42026.htm
  - Q1 FY27 outlook: revenue $410M ±$20M; GAAP opex $98.9M; non-GAAP opex $89.0M; GAAP EPS $1.48; ~53.5M diluted shares;
  - FY26 interest income $18.1M; Q4 buyback 35.0K shares for $3.1M.
- 10-K FY22, accn 0000056978-22-000136 (klic-20221001.htm): backlog $787,241K (FY21) and $510,145K (FY22); FY21 bookings $2,176,981K; inventory purchase obligations $316,123K.

**Workspace**
- 02_dossiers/KLIC_bull.md; 03_redteam/KLIC_bear.md; 01_screen/data/shortlist_enriched/KLIC.json; 05_calibration/base_rates.json.

**Scratch models**
- /tmp/claude-0/s/834364320345/scratchpad/KLIC/yf_check.py, rebuild.py, scen.py, own_hist.csv

**Not independently re-verified by me**
These are cited from the bull/bear files and **not used in my math**:
- peer multiples (BESI, Hanmi, ASMPT, Han's Laser);
- the Q4 call transcript quotes;
- the CEO award terms (8-K 2026-08-17);
- the Form 144 count;
- the 2018 NT 10-Q, the 2023 10-K/A material weakness, and the 2026 CORRESP;
- the FY25 purchase obligations of $177.3M.
