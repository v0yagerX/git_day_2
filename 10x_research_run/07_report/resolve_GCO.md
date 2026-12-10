# GCO (Genesco Inc.): Stage-4 Reconciliation (CIO desk)

| Field | Value |
|---|---|
| Ticker / company | GCO / Genesco Inc. (NYSE; CIK 18498; IBKR conid 7490). Fiscal year ends on the Saturday nearest Jan-31. Year 5 = FY32 (ends ~2032-01-31; nearest year-end to 2031-12-09). |
| **P0** | **$27.25**: IBKR `get_price_snapshot` conid 7490 (SMART), `last` 27.25, ts 1796849990 = **2026-12-09 20:59:50 UTC**, status REALTIME. Prior close $26.91. Bid/ask $26.61/$32.00 (wide, taken at the close). yfinance cross-check: 2026-12-09 daily close $27.16 (-0.3%). |
| 5x / 10x price | **$136.25 / $272.50**. On ≈10.78M shares that is a **$1.47B / $2.94B** market cap. All-time monthly high is $89.58 (Aug-2014, yfinance), so 5x is 1.52x the ATH. 52-week range is $21.94-$43.53 (IBKR misc_statistics). |
| Date | 2026-12-09 |
| Inputs read | `02_dossiers/GCO_bull.md` (P5_touch 3.5%, base Y5 2.05x, "honest answer NO"); `03_redteam/GCO_bear.md` (P5_touch 2.3%, base Y5 1.63x, KILL); Stage-1 pack `01_screen/data/shortlist_enriched/GCO.json` |
| **Verdict** | **KILL** (for the 5-10x mandate). Final **P5_touch 2.5%, P5_terminal 1.0%, P10_touch 0.25%**. Resolved base Y5 = **1.72x P0** (sensitivity range 1.5-2.15x). |

The two sides agree on the conclusion: neither sees a credible 5x. They disagree on whether the base case is a ~2x or a ~1.6x, and on how bad the earnings quality and share-count trends are. Below I settle those points from primary sources.

---

## 1. Contradictions resolved

"Verified" means I re-pulled the fact myself today from a primary source: SEC XBRL companyfacts (CIK0000018498), the Q3 FY27 8-K Ex-99.1, the Q2 FY27 10-Q text, the Dick's Sporting Goods Q3 8-K Ex-99.1, IBKR, or yfinance price history. Working files are in `/tmp/claude-0/s/834364320345/scratchpad/GCO/judge/`.

| # | Issue | Bull | Bear | My evidence | Winner | Verified |
|---|---|---|---|---|---|---|
| 1 | **Share count today and its 5-year path** | 10.82M is an "upper bound", with a true count of "likely 10.47-10.82M". Base -3%/yr, bull -6%/yr. | ≈10.78M. Net count "roughly flat" since FY25 (diluted WASO 10.836M to 10.808M). The buyback engine has "stalled". Endogenous -1.9%/yr. | **XBRL/10-Q:** common issued was 11,606K at 2026-08-01 (10-Q equity statement; $1 par). Treasury is 488,464, so outstanding was 11,117.5K. The cover count was 10,820,152 at 2026-08-28, so ≈297K of the 351,583 Q3 repurchased shares (8-K) were already netted out. **The true count at 10-31 is ≈10.77-10.78M; the bull's 10.47M floor double-counts.**<br>**But the bear's "flat" is an artifact.** FY25 was a loss year (NI -$18.9M, XBRL), so FY25 diluted WASO = basic = 10.836M. Q3 FY27 diluted (10.808M) includes ≈0.5M of common stock equivalents (basic 10.311M). Basic WASO fell 10.836M (FY25) to 10.366M (FY26) to 10.311M (Q3 FY27), **-4.8%**. Issued shares went 11,961K (FY24) to 11,773K, 11,277K, then ≈11,255K (Oct-26 est.), **≈-2.2%/yr**.<br>Buybacks (XBRL `PaymentsForRepurchaseOfCommonStock`): FY24 $32.0M, FY25 $9.8M, FY26 $12.6M, 9M FY27 $12.2M. Q1 FY27 gross RSA issuance was 410K (10-Q), vs 141K in Q1 FY26. | **split.** The bear is right on today's count and that -3%/yr exceeds the run-rate. The bull is right that the count is shrinking; the bear's "flat" claim is a numeric error. **Resolved: 10.8M to 9.76M at -2%/yr.** | yes |
| 2 | **Normalized free cash flow** | FY26 FCF $83.7M. TTM to Q2 FY27 $73.8M, ≈$39M ex one-offs. | FY26 included a $58.7M income-tax refund, so FY26 ex-refund is $25.0M. Normalized $25-47M. | **XBRL:** `ProceedsFromIncomeTaxRefunds` FY26 = $58.7M; `IncomeTaxesPaidNet` FY26 = -$58.722M, of which -$56.162M had already arrived by 2025-08-02 (H1 FY26). So **FY26 FCF ex-refund ≈ $25.0M** (bear correct). The refund falls **outside** the bull's TTM window (Q3 FY26-Q2 FY27), so the bull's TTM ex one-offs of ≈$38-39M stands. FY24 $34.5M and FY25 $46.8M (Stage-1 XBRL OCF less capex). | **bear** on the FY26 citation; the bull's TTM figure survives. **Resolved normalized FCF ≈ $25-47M (≈1-2% of sales). Y5 base FCF ≈ $34M.** | yes |
| 3 | **Year-5 adjusted operating margin** | 3.0% by FY32. About half of the $40-50M cost program is retained. | 2.25% by FY32 (path 1.8% → 2.25%), plus $8M a year of recurring "one-time" charges. | **XBRL GAAP op. margin:** FY17 5.3%, FY18 3.5%, FY19 3.7%, FY20 3.8%, FY21 -6.0%, FY22 6.4%, FY23 3.9%, FY24 -0.6%, FY25 0.6%, FY26 0.7%.<br>**Q3 FY27 8-K:** FY27 adj. op. income guided to the midpoint of $34-40M (≈1.6% of ≈$2,362M), vs $26.6M (1.1%) adjusted in FY26 (Q4 FY26 Sched. B, per both dossiers). Q3 adj. op. margin was 2.7% vs 2.1%, and S&A was down $6.9M. **So the cost program is visibly working.**<br>But the FY27 guide table excludes a further **$13.8-14.2M after tax of "asset impairments and other matters"** (8-K Sched. B). "One-time" charges recur every year. FY28 consensus EPS $2.64 (yfinance, range $2.50-2.76) implies ≈1.8% EBIT. | **split, leaning bear.** Pre-COVID 3.5-3.8% shows 3% is not absurd. But every year since FY23 is below it, and the bull nets inflation against only half the program. **Resolved: 2.5% adjusted by FY32, less $5M/yr of recurring excluded charges** before tax. | yes (inputs) |
| 4 | **Q3 FY27 earnings quality** | Q3 is evidence of an inflection: adj. EPS $1.31 vs $0.79 | ≈60% of the YoY EPS gain is tax (6.5% vs 28.9% rate). Journeys Q3 op. income fell. | **8-K Ex-99.1:** adjusted tax rate 6.5% vs 28.9%, attributed to "the valuation allowance … combined with … OBBBA". Journeys Q3 op. income was **$19.753M vs $20.566M**. Adj. op. income was $16.0M vs $12.9M, with most of the gain in Corporate (-$6.3M vs -$8.3M adjusted).<br>**Context the bear omits:** the FY27 guide uses a ≈30% full-year rate. "The fourth quarter will be a true up" (Sched. B fn 1), so the **$2.20 FY27 midpoint is not tax-inflated**. Both models use 27-28% tax at Y5, so this does not move the valuation. | **bear** on Q3 quality (verified). Neutral for the Y5 math. | yes |
| 5 | **Competitive read-through from Foot Locker** | Journeys is "winning share" (company claim). Dick's ownership is a risk. | Foot Locker U.S. banner comps ">+4%" vs Journeys +1%. Dick's is funding a -$40.9M quarterly loss. | **DKS 8-K Ex-99.1 (2026-11-24):** "The US Foot Locker banner was a particular bright spot, with comps up over 4%". But the Foot Locker Business pro-forma comp was **+0.5%** (prior year -4.7%), and North America was **+1.3%** (prior year -2.6%). Segment profit was -$40.909M, and FL inventory is +16% YoY.<br>**GCO 8-K:** Journeys comp +1% on a **+6%** prior-year Q3. On a two-year stack, Journeys (+7%) is ahead of FL North America (-1.3%). | **split.** The bear's figure is accurate but uses the best banner against Journeys' whole group. The real risk is a deep-pocketed rival willing to fund losses and buy allocation. That is a risk, not evidence of share loss yet. | yes |
| 6 | **Net cash convention at Y5** | Adds FY-end (seasonal peak) net cash of $60M | Timing mismatch worth "~$100M / 0.35x". Use average-year net cash, accumulating to $65M by Y5. | **XBRL/8-K quarter-end net cash:** Q4 FY26 +$102.0M; Q1 FY27 -$18.2M; Q2 +$41.3M (includes tariff and interchange cash); Q3 -$46.0M ($31.665M cash less $77.643M debt). Four-quarter average **≈ +$20M**. | **bear** on method, but **immaterial**: the bear's own Y5 figure ($65M) is *above* the bull's ($60M). **Resolved: $60M average-year net cash at Y5** (≈$15M today plus about $45-50M of retained FCF after buybacks). | yes |
| 7 | **Revenue trajectory FY27E to FY32** | +1.0%/yr (FY32 $2,482M) | -0.5%/yr (FY32 $2,304M) | **XBRL revenue:** FY20 $2,197M; FY22 $2,422M; FY23 $2,385M; FY24 $2,325M; FY25 $2,325M; FY26 $2,436M. FY27 guide is "down approximately 3%" (8-K), consensus $2,361.7M, and FY28 consensus $2,409.6M (+2.0%) (yfinance). FY22-FY27E CAGR is -0.5% (from a stimulus peak); FY20-FY27E is +1.0%. Store count is -5% YoY (8-K). | **split.** **Resolved +0.25%/yr (FY32 ≈ $2,392M).** Low sensitivity: ±0.75pt a year moves the Y5 multiple by only about ±0.03x. | yes |
| 8 | **Scenario weights** | Bear 0.35 / Base 0.58 / Bull 0.07 | Bear 0.38 / Base 0.58 / Bull 0.04 | Judgment, informed by issues 1-7. The bull scenario needs a 7% margin (above the FY22 stimulus record of 6.4%), 5x EV/EBITDA (GCO's fiscal-year-end range was 2.9-3.9x per the bull's own table) and ≈-6%/yr shares. That last one is plausible *only* if margins recover: FY22-FY23 buybacks were $155.6M (XBRL). | **split.** **Bear 0.35 / Base 0.60 / Bull 0.05.** | no |

**Not in dispute (both sides 3.5x).** The exit multiple of 3.5x EV/EBITDA ex-leases is agreed. I re-derived the P0 multiple: EV = $27.25 × 10.78M + $77.6M - $31.7M = **$339.7M**, or **3.70x** TTM adj. EBITDA of $91.7M (Q4 FY26 + 9M FY27 Sched. B, per both dossiers) and 3.76x FY27E (~$37M adj. EBIT + ~$53M D&A).

**Notes on the rulings**
- **Issue 1 is the bear's most important numeric slip, and it cuts in the bull's favour on narrative only.** The share count *is* shrinking at about 2%/yr. The bear's own -1.9%/yr model is consistent with that and contradicts its own "flat" headline. The bull's -3%/yr would need roughly $20M+ a year of buybacks at $30-40, against a verified $10-13M a year since FY25. The resolved -2%/yr assumes about $17-19M a year, which is fundable from ≈$34M of FCF.
- **Issue 2.** The bear's FY26 point is correct, but it does not damage the bull's base case. That base case never used FY26 FCF: its Y5 FCF was $46.5M, mine is ≈$34M.
- **Issue 4.** The bear's "tax-driven EPS" is a Q3 statement, not a full-year one. It is a quality-of-earnings flag (a U.S. valuation allowance exists), not a valuation input.
- **Issue 5.** I add a fact neither side used. Foot Locker's inventory is **+16% YoY** (DKS 8-K fn 4), against GCO's +6.7%. Both mall sneaker channels are carrying more inventory into a holiday quarter that GCO says "started slowly". That supports the bear's near-term markdown risk, not its share-loss thesis.
- **Agreed and not re-verified by me:**
  - $623.1M of operating lease liabilities. I did see the balance sheet ($106.3M current + $516.8M long-term).
  - No options, warrants or converts.
  - ABL maturity 2031-01-16.
  - The 2026 proxy-contest outcome.
  - S-8 for 1.2M shares (filing presence confirmed in EDGAR submissions, 2026-09-10).
  - The auditor change and CFO turnover.
  - Short interest of 11.5% (yfinance, per the dossiers; not used in my chain).

---

## 2. Errors found

1. **Bull: share-count floor double-counts the Q3 buyback.** "10.47M-10.82M" subtracts all 351,583 Q3 shares from a cover count (10,820,152 at 08-28) that already reflected ≈297K of them. Outstanding at 08-01 was 11,606K issued - 488,464 treasury = 11,117.5K, so the true 10-31 count is ≈10.77-10.78M. The effect is small (+0.4% vs the 10.82M actually used).
2. **Bull: FY26 FCF of $83.7M is cited without removing the $58.7M income-tax refund** (XBRL `ProceedsFromIncomeTaxRefunds`). Ex-refund it is $25.0M.
3. **Bull: base-case -3%/yr share shrink is above the verified run-rate.** Buybacks were $9.8M, $12.6M and $12.2M (FY25, FY26, 9M FY27), and the issued-share count moves about -2.2%/yr. On its own this inflates the bull base by ≈0.11x. With all other bull inputs unchanged, 10.82M × 0.98^5 = 9.78M shares gives $513M / 9.78M = $52.45, or 1.94x on its P0, vs 2.05x.
4. **Bull: stale P0.** $26.98 (18:21 UTC) vs the IBKR last of $27.25 (20:59:50 UTC). The bull's multiples are overstated by 1.0%: base 2.05x becomes 2.03x, bull case 6.45x becomes 6.39x.
5. **Bear: "diluted WASO roughly flat FY25 → Q3 FY27 (10.836M → 10.808M)" is apples-to-oranges.** FY25 was a loss year (XBRL NI -$18.9M), so diluted excluded CSEs. Q3 FY27 includes ≈0.5M CSEs (basic 10.311M). On basic WASO the decline is -4.8%. The "buyback engine has stalled / net share count flat" conclusion is wrong.
6. **Bear: "net H1 FY27 issuance ≈ +359K (+3.3%)"** ignores "Other" (forfeitures). The issued count went from 11,277K to 11,606K, which is **+329K (+3.0%)** (10-Q equity statement). This is minor.
7. **Bear: post-Lids peak market cap of $1.11B** multiplies the Nov-2021 high ($73.72, yfinance monthly) by the Aug-2021 cover count (15,109,062). The cover count at 2021-11-26 was 14,607,160, which gives **≈$1.08B**. The 5x market cap is therefore 1.36x that peak, not 1.32x. This slightly strengthens the bear's own point.
8. **Bear: "Q4 FY26 net cash +$102.0M includes the $58.7M tax refund"** is loosely worded. The refund arrived in H1 FY26 (`IncomeTaxesPaidNet` -$56.2M by 2025-08-02) and sits in year-end cash only cumulatively. This is minor.
9. **Bear: the "timing mismatch worth ~$100M / ~0.35x" critique is overstated in effect.** After correcting the method, its own Y5 net cash ($65M) exceeds the bull's ($60M). The net valuation impact of the correction is about zero.
10. **Bear (framing, not arithmetic): Foot Locker comparison.** It contrasts the best banner (U.S. Foot Locker >+4%) with Journeys' whole group. It does disclose FL North America +1.3% in its table, but omits that Journeys faced a +6% compare vs FL NA's -2.6%.

Both sides' other arithmetic checks out on re-computation:
- Bull: TTM revenue $2,414.6M, EV/EBITDA 3.7x, and all scenario rows.
- Bear: $1.47B / $2.94B market caps, Q3 EPS at 28.9% ≈ $1.00, its base table ($44.36 = 1.63x), and its 5x requirements.
- Bear's own-history base rate, which I reproduced: 264 rolling 60-month windows since 2000 give **1.5%** touch ≥5x, **0.76%** terminal ≥5x, and a median terminal multiple of **1.13x** (yfinance monthly, fetched 2026-12-09).

---

## 3. Resolved base case (Year 5 = FY32, ending ~2032-01-31)

Starting point: FY27E revenue $2,362M (8-K guide ≈ -3%; consensus $2,361.7M) and the FY27 diluted share count of 10.8M (8-K Sched. B fn 2). D&A is ≈$54M (FY26 XBRL $53.3M). Exit is EV/EBITDA ex-leases; rent stays in EBITDA. Model: `/tmp/claude-0/s/834364320345/scratchpad/GCO/judge/model.py`.

| Line | Resolved base (FY32) | Basis |
|---|---|---|
| Revenue | **$2,392M** (+0.25%/yr) | Issue 7 |
| Adj. operating margin / EBIT | **2.5% / $59.8M** | Issue 3 |
| EBITDA (EBIT + $54M D&A) | **$113.8M** | XBRL D&A run-rate |
| Recurring "one-time" charges / interest | -$5M / -$3M | Issue 3; seasonal revolver |
| Net income (27% tax) | **$37.8M** | |
| FCF (NI + D&A - $58M capex) | **$33.8M (1.4% of sales)** | Issue 2; FY27 capex guide $65-70M (10-Q), FY24-FY26 average $54M (XBRL) |
| Diluted shares | **9.76M** (10.8M at -2%/yr; ≈$17-19M/yr of buybacks) | Issue 1 |
| EPS / implied P/E | $3.87 / 12.1x (10.5x ex-cash) | |
| Exit multiple | **3.5x EV/EBITDA (ex-leases)** | Agreed; GCO's own range 2.9-3.9x |
| EV | $398M | |
| + Net cash (average-year) | **+$60M** | Issue 6 |
| Equity value | $458M | |
| **Price (Dec-2031)** | **$46.94** | |
| **Multiple of P0 ($27.25)** | **1.72x** (≈11.5% a year) | |

**Sensitivities (Y5 multiple of P0):**

| Change | Y5 multiple |
|---|---|
| Margin 2.0% | 1.57x |
| Margin 2.25% (bear) | 1.64x |
| Margin 3.0% (bull) | 1.88x |
| Exit 3.0x | 1.51x |
| Exit 4.5x | 2.15x |
| Shares -1%/yr | 1.64x |
| Shares -3%/yr | 1.81x |
| Margin 3.0% + 4.0x + -3%/yr + 1% growth (all favourable) | 2.27x |

**Scenarios (P0 = $27.25):**

| Scenario | Prob. | Y5 multiple | Assumptions |
|---|---|---|---|
| Bear | 0.35 | ~0.55x ($15) | -2%/yr revenue, 0% margin, 3.0x, no buybacks, no net cash |
| Base | 0.60 | **1.72x ($47)** | as above |
| Bull (records everywhere) | 0.05 | 4.4-6.3x | 5.5% margin / 4.5x / -5%/yr shares gives 4.41x; 7.0% / 5.0x / -6%/yr / +3.5% growth gives 6.26x |
| **Probability-weighted** | | **≈1.5x** | inside the outside-view median band of 1.1-1.8x |

**What 5x ($136.25) requires at Y5.**

| Share count | Equity value | Needed EBITDA | Needed EBIT margin |
|---|---|---|---|
| 9.76M | $1.33B | $363M at 3.5x | 12.9% on $2.39B |
| 9.76M | $1.33B | $254M at 5.0x | 8.4% |
| 8.5M | $1.16B | $220M at 5.0x | 6.9% on $2.39B, or 5.9% on $2.8B |

The cheapest path therefore needs three records at once:
- a margin at or above the FY22 stimulus record of 6.4%;
- a multiple never paid at fiscal year-end since at least FY20 (≥5x vs 2.9-3.9x);
- a ≈21% share-count cut.

No verified evidence points to any of the three.

---

## 4. Final probabilities and adjustment chain

**Outside-view anchor:** `05_calibration/base_rates.json`, $150M-$5B start caps. It is survivor-biased **upward**.

| Measure | Anchor range | Typical |
|---|---|---|
| Touch ≥5x | 2.8-7.9% | ~6% |
| Touch ≥10x | 0.5-2.4% | ~1.5% |
| Terminal ≥5x | 0.9-5.9% | ~2.5% |

**P5_touch: 6.0% → 2.5%**

1. **Start at 6.0%.**
2. **× 0.40 (structural ceiling) = 2.4%.**
   - 5x needs a $1.47B market cap. That is 1.36x the Nov-2021 post-Lids peak of ≈$1.08B ($73.72 yfinance × 14.61M XBRL cover count), which was reached at a 6.4% stimulus-year margin.
   - GCO's own 60-month windows since 2000: 1.5% touched 5x, all from systemic-crash entries; the median terminal is 1.13x (verified, yfinance).
   - Revenue is ex-growth: $2,422M (FY22) to ≈$2,362M (FY27E) (XBRL + 8-K).
3. **× 0.90 (verified name-specific facts, net slightly negative) = 2.16%.**
   - Negatives:
     - Q3 adj. EPS was driven by a 6.5% tax rate.
     - Journeys Q3 op. income was down ($19.75M vs $20.57M).
     - Inventory is +6.7% against sales -3%, and "October slowed meaningfully" (8-K).
     - "One-time" charges recur ($13.8-14.2M after tax in the FY27 guide).
     - Share shrink is about 2%/yr, not 3-6%.
     - FY26 FCF ex-refund was $25M (XBRL).
   - Positives:
     - The cost program is real: FY27 adj. op. income guide is $34-40M vs $26.6M, and Q3 adj. margin was +60bp with S&A -$6.9M.
     - There is no term debt.
     - Journeys' two-year comp stack is ahead of Foot Locker North America (DKS 8-K).
4. **× 1.15 (touch optionality) = 2.48%.**
   - The 52-week range of $21.94-$43.53 (IBKR) is ≈2x, so high volatility raises the odds of a *touch* relative to a terminal outcome.
5. **M&A: +0.**
   - A 5x takeout means ≈$1.51B of EV (equity plus Q3 net debt), or ≈16x TTM adj. EBITDA.
   - For comparison, Dick's paid total consideration of $2.5B for the much larger Foot Locker (DKS 8-K). The bull's 6.1x deal multiple was not re-verified by me.
   - The activist was defeated in 2026.
6. **Scenario cross-check:** P(bull) 0.05 × P(touch 5x | bull) ≈0.45 = 2.25%, plus ≈0.2% from spike paths in the base regime = **≈2.45%. Consistent.**
7. **P5_touch = 2.5%.**

**P5_terminal: 2.5% → 1.0%**

1. **Start at 2.5%.**
2. **× 0.40 × 0.90 = 0.90%.** No volatility uplift applies to a terminal outcome.
3. GCO's own terminal ≥5x frequency since 2000 is 0.76%.
4. Scenario cross-check: P(bull) 0.05 × P(≥5x on 2031-12-09 | bull) ≈0.25 = 1.25%. The bull range is 4.4-6.3x; only its upper half clears 5x.
5. **P5_terminal = 1.0%.** This satisfies P5_terminal ≤ P(bull) = 5% and ≤ P5_touch.

**P10_touch: 1.5% → 0.25%**

1. **Start at 1.5%.**
2. **× 0.40 × 0.90 × 1.15 = 0.62%.**
3. **× 0.40 = 0.25%.**
   - 10x needs a $2.94B market cap, ≈2.7x the 2021 peak.
   - It requires either a ≈12-13% EBIT margin at 3.5x, or ≈8x EBITDA on record margins.
   - Even the bull's own record case tops out at 6.3-6.4x.
4. **P10_touch = 0.25%.** This satisfies P10_touch ≤ P5_touch.

| Measure | Bull | Bear | **Final** |
|---|---|---|---|
| P5_touch | 3.5% | 2.3% | **2.5%** |
| P5_terminal | 2.0% | 0.9% | **1.0%** |
| P10_touch | 0.4% | 0.2% | **0.25%** |
| Base Y5 multiple of P0 | 2.05x (2.03x at $27.25) | 1.63x | **1.72x** |
| P(bull scenario) | 0.07 | 0.04 | **0.05** |

---

## 5. Verdict: **KILL** (for the 5-10x mandate)

- **P5_touch is 2.5%, against a CIO bar of >50%**: a 20x shortfall. Both independent analysts reached "no", and nothing I verified moves the answer.
- **The resolved base case is a ~1.7x (≈11-12% a year) value outcome.** It comes from a cost program that is demonstrably working, on a 3.7x-EBITDA stock. It is not a 5-10x setup.
- **5x needs record margins, a record multiple and a ~21% smaller share count, all at once.**
  - The verified trends point the other way: a 1.6% adjusted margin, ≈2%/yr net share shrink, recurring "one-time" charges, and inventory running ahead of sales into a guided-down holiday quarter.
- **Why not "Watchlist Only".** No single trackable KPI could lift P5_touch anywhere near the bar. Even full bull execution (7% margin) lands at ≈6x only if the market also pays a multiple it has never paid GCO.
- **Off-mandate note.** GCO may be a reasonable 1.5-2x value or trading idea if the Q4 FY27 print (≈Mar-2027) and FY28 guidance hold. That belongs on another desk.

**Graveyard entry.** GCO dies because 5x ($136.25) needs a $1.47B market cap, 1.36x its stimulus-era post-Lids peak, which requires record ≥7% margins, a never-paid ≥5x EV/EBITDA and a ~21% smaller share count simultaneously, while the verified run-rate is a 1.6% adjusted margin, 3.7x EBITDA and ~2%/yr share shrink. The resolved base case is ~1.7x P0 by Dec-2031 and P5_touch is ~2.5%, twenty times below the 50% bar.

---

## 6. Sources (all fetched 2026-12-09)

**IBKR**
- `get_price_snapshot` conid 7490 (SMART): last $27.25, ts 1796849990 = 2026-12-09 20:59:50 UTC, REALTIME; prior close $26.91; bid/ask $26.61/$32.00; misc_statistics 52w $21.94-$43.53, 13w $25.71-$39.91.

**SEC EDGAR, Genesco (CIK 18498)**
- XBRL companyfacts: https://data.sec.gov/api/xbrl/companyfacts/CIK0000018498.json. Tags used:
  - `ProceedsFromIncomeTaxRefunds` and `IncomeTaxesPaidNet`
  - `PaymentsForRepurchaseOfCommonStock` and `ShareBasedCompensation`
  - `CommonStockValue` / `CommonStockSharesIssued`, `TreasuryStockShares`, `dei:EntityCommonStockSharesOutstanding`
  - `WeightedAverageNumberOfSharesOutstandingBasic` / `...Diluted`
  - `OperatingIncomeLoss`, `Revenues` / `RevenueFromContractWithCustomerExcludingAssessedTax`, `NetIncomeLoss`
  - `CashAndCashEquivalentsAtCarryingValue`, `LongTermDebt`
- Submissions: https://data.sec.gov/submissions/CIK0000018498.json. The latest filing is the 8-K of 2026-12-03; **the Q3 FY27 10-Q is not yet filed**, so Q3 cash flow and the 10-31 share count remain derived.
- 8-K Q3 FY27, Ex-99.1 (acc. 0001193125-26-485933, 2026-12-03): https://www.sec.gov/Archives/edgar/data/18498/000119312526485933/gco-ex99_1.htm. Used for:
  - the tax rates and segment table;
  - the comps table;
  - the balance sheet;
  - the buyback disclosure;
  - FY27 guidance and the Sched. B forecast reconciliation.
- 10-Q Q2 FY27 (acc. 0001193125-26-387556): https://www.sec.gov/Archives/edgar/data/18498/000119312526387556/gco-20260801.htm. Used for:
  - the equity statement (restricted stock issuance 410K/35K, withheld 73K/13K, issued 11,606K at 08-01);
  - Note 6 (317,503 shares repurchased through 2026-09-09);
  - the FY27 capex guide of $65-70M.

**SEC EDGAR, Dick's Sporting Goods**
- 8-K Ex-99.1 Q3 2026 (acc. 0001089063-26-000039): https://www.sec.gov/Archives/edgar/data/1089063/000108906326000039/dks-20261031xex991earnings.htm. Used for:
  - U.S. FL banner ">4%"; FL Business +0.5%; FL North America +1.3%;
  - FL segment profit -$40.9M;
  - FL inventory +16%;
  - total consideration $2.5B.

**yfinance (2026-12-09)**
- GCO monthly history since 1985: ATH high $89.58 (Aug-2014); 2021 high $73.72 (Nov-2021); own 60-month base rates since 2000.
- Daily close $27.16.
- `earnings_estimate` (FY27 $2.20, FY28 $2.64) and `revenue_estimate` (FY27 $2,361.7M, FY28 $2,409.6M).

**Workspace**
- `02_dossiers/GCO_bull.md`
- `03_redteam/GCO_bear.md`
- `01_screen/data/shortlist_enriched/GCO.json`
- `05_calibration/base_rates.json`

**Scratch**
- `/tmp/claude-0/s/834364320345/scratchpad/GCO/judge/`: `cf.json`, `ex991.txt`, `q2_10q.txt`, `dks.txt`, `model.py`
