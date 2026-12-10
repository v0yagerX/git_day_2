# CAL (Caleres, Inc.): Stage-4 Reconciliation (CIO desk)

| Field | Value |
|---|---|
| Ticker / company | CAL / Caleres, Inc. (NYSE; CIK 14707). The fiscal year ends on the Saturday nearest Jan-31. FY26 = year ending ~2027-01-30; Q3 FY26 = quarter ended 2026-10-31. |
| **P0** | **$8.90**: IBKR `get_price_snapshot` conid 194318432 (SMART), `last` 8.90, ts 1796849998 = **2026-12-09 20:59:58 UTC**, status REALTIME. Bid/ask 8.71/8.98 (wide, at the close); prior close $8.74; 52-week range $8.61-$15.01; dividend yield 3.2%. Fetched after the 2026-12-09 close. |
| 5x / 10x price | **$44.50 / $89.00**. The yfinance split-adjusted history since 1980 shows an all-time intraday high of **$44.51** and an all-time closing high of **$43.97**, both on 2024-08-23 (fetched 2026-12-09). **5x P0 is the all-time high to the cent; 10x is 2.0x it.** |
| Date | 2026-12-09 |
| Inputs read | `02_dossiers/CAL_bull.md` (P5_touch 4%; base Y5 2.36x; "NO on 5-10x"); `03_redteam/CAL_bear.md` (P5_touch 2.5%; base Y5 1.48x; KILL); Stage-1 pack `01_screen/data/shortlist_enriched/CAL.json` |
| **Verdict** | **KILL** (for the 5-10x mandate). Final **P5_touch 3.0%, P5_terminal 1.2%, P10_touch 0.1%**. Resolved base Y5 = **1.87x P0** (~2.0x with dividends). |

The two sides agree on the answer: neither comes close to the >50% bar. They disagree on how far short it falls, and on the evidence that sets the base case. Re-verified files are in `/tmp/claude-0/s/834364320345/scratchpad/CAL/judge_*`. I made my own SEC pulls today: companyfacts, the Q3 FY26 8-K Ex-99.1 and the Q3 FY26 10-Q.

---

## 1. Contradictions resolved

"Verified = yes" means I re-pulled the fact myself today from a primary source: SEC XBRL companyfacts, 10-Q or 8-K text, IBKR, the USTR release, or the project calibration files.

| # | Issue | Bull | Bear | My evidence | Ruling | Verified |
|---|---|---|---|---|---|---|
| 1 | **P0 and the 5x target** | $8.86 (IBKR 18:37 UTC); 5x = $44.30, "equals" the $44.51 ATH | $8.90 (IBKR 20:59:58 UTC); 5x = $44.50 = ATH to the cent | My IBKR snapshot: last $8.90 at ts 1796849998 (20:59:58 UTC). yfinance: intraday high $44.51, closing high $43.97 (2024-08-23). The bull's multiples are overstated by 0.45%. | **bear** | yes |
| 2 | **Base Y5 operating margin** (the largest value driver) | 4.0% on $2,990M (EBIT $119.6M), the "long-run ~4% median" | 3.25% GAAP-equivalent on $2,900M (EBIT $94M): Famous 2.0%, BP 9.0%, corporate -$78M, specials -$6M | **XBRL long history** (OperatingIncomeLoss / SalesRevenueGoodsNet / RevenueFromContract…): GAAP margin by fiscal year FY2009-FY2019 was 1.4, 2.9, 1.25, 3.0, 3.9, 4.9, 5.2, 3.7, 4.6, 0.0, 3.6. **Median 3.55%; FY2009-FY2025 excluding COVID FY2020: 3.8%.** The bull's 4% window (FY2012-25) includes three stimulus-era ~7% years.<br>**8-K Ex-99.1 Sched. 5 (Q3 FY26):** Famous 9M adj. EBIT $14.5M vs $44.5M; Q3 $9.8M vs $20.9M (-53%). BP 9M adj. $117.0M on $1,091.9M (10.7%). Corporate 9M -$57.1M vs -$35.7M.<br>**FY27 consensus** (yfinance, fetched today): EPS $1.99, down from $2.27 ninety days ago; revenue $2,878M. That implies ~$103M **adjusted** EBIT (~3.6%) before ~$6-9M of recurring specials.<br>**But the bear's -$78M corporate run-rate contradicts its own argument.** It says TTM corporate (-$80.4M) is inflated by incentive pay accrued in the refund year. FY25 corporate was -$59.0M (9M FY25 -$35.7M from the 8-K, plus Q4 FY25 -$23.3M implied by the agreed TTM). At -$65M, the bear's own build gives ~$107M (3.7%). | **split** (evidence-derived): **3.5% GAAP on $2,930M = $102.6M.** Revenue is closer to the bear: Famous is shrinking (50 closures), BP +3%. | yes |
| 3 | **Exit multiple, EV(ex-lease)/EBIT** | Base 6.5x; bull 8.0x. Own range 5.4-7.6x (Q3 FY23-Q3 FY26) | Base 6.0x; bull ≤7.5x. "8.0x is above every quarter-end print"; "pre-2022 quarters unusable" | I recomputed quarter-end EV/TTM GAAP EBIT from yfinance closes × XBRL diluted WASO + XBRL debt (LinesOfCreditCurrent, LongTermDebt; ~$200M notes from LongTermDebtFairValue for 2014-18) - cash.<br>**2022-25 matches both sides:** 4.4-7.5x (2024-05: 7.53x; 2024-08: 7.19x; ATH day ≈ 8.9x).<br>**Earlier history neither side used:** 10.4-11.6x at every quarter-end from 2014-02 to 2015-10, at 3.9-5.2% GAAP margins; 7.9-9.1x in 2016; 10.5-11.7x in Feb-Aug 2018; **10.9x at 2020-02-01**, at a 3.6% margin.<br>**The pattern is an inverse margin/multiple relationship.** Peak margins (6.4-7.4%) were paid 4.4-7.5x; mid-cycle margins (3.6-5.2%) were paid 8-12x. | **split.** On the **base, the bull wins**: 6.5x on a 3.5% margin is conservative against the 8-12x history. On the **bull scenario, the bear wins**: 7% margins have never drawn more than 7.5x at a quarter-end. **The bear's "8x above every print" is false** on the longer record, so 5x does not strictly require record EBIT (see §3). | yes |
| 4 | **Share-count path** | "3-yr CAGR -1.0%/yr"; base net ≈0 → 35.25M at Y5 | Cover shares +1.82% YoY; SBC paid in shares at $9 → 36.0M at Y5 | **XBRL dei cover counts:** 33,895,562 (2025-11-28) → 34,512,958 (2026-11-27) = **+1.82%**. The 2024 buyback produced the -1% CAGR: 35,201,446 (2024-08-30) → 33,629,058 (2024-11-29).<br>**Diluted WASO** 32.644M → 32.918M (**+0.84%**).<br>**10-Q Note 13:** net plan issuance **912,946** shares in 9M FY26 vs 569,865; buybacks only **250,000**. SPI 469,045 shares at $19/$22/$25 (verified). | **bear** (direction). Resolved **35.9M** at Y5, with $12M/yr of buybacks offsetting SBC issued at $10-16. | yes |
| 5 | **FCF conversion and Y5 net debt** | FCF $63-73M/yr from Y3; net debt $42M | FCF ramps $35M → $60M (~$249M cumulative); net debt ~$90M | **XBRL annual OCF - capex:** FY22 $70.0M, FY23 $155.6M, FY24 $55.4M, FY25 $39.4M. **FY22-24 FCF / GAAP EBIT = 0.50.**<br>**10-Q:** 9M FY26 OCF includes the **$57.4M** IEEPA refund cash. Of this, $55.6M was a COGS reduction in BP and $1.8M was interest; "received substantially all". Non-recurring (verified). | **split, closer to the bear.** Resolved FCF $43M → $61M (cumulative $272M; 0.50-0.59 of EBIT); **net debt $68M** at Y5. | yes |
| 6 | **Tariff overhang on BP margins** | List of countries UNVERIFIED; "benign or adverse" | Vietnam up to 35% and Cambodia 18% (secondary sources, primary UNVERIFIED); 73% of own sourcing is from those two countries; "≈$33M per +10 pts" | **USTR press release, 2026-11-25 (primary):** "consider applying tariffs of up to 35 percent, **net of existing Section 301 tariffs**, on all goods of Vietnam" (20% under a reciprocal agreement). Cambodia "up to 18 percent, net of existing Section 301 tariffs". Comments due 2027-01-05; hearings from 2027-01-25.<br>**10-Q Known Trends** confirms new Section 301 rates from 2026-07-24 and the 14-country proposal "may become effective in 2027". | **bear** on the facts: Vietnam and Cambodia are on the list. **Caveat:** "net of existing Section 301" means the increment over July-2026 rates is smaller than the headline, and that increment is UNVERIFIED. The bear's $33M per 10 pts is a gross, pre-mitigation ceiling. | yes |
| 7 | **Calibration uplift for the deep drawdown** | ×1.5 for "trough valuation / convexity" (2020 rebound) | Cohort ×2.75, then ×0.30 for business type (0 footwear/apparel hits) | **`cond_obs.pkl` recomputed** (cap $300M-1B, dd36 60-80%, $5-15, vol 27-53%): n=203 (103 tickers); touch5 **20.7%**, touch10 6.4%, term5 8.4%, vs 9.0% / 2.3% / 4.6% for all cap-$300M-1B starts. **None of the 25 hit tickers is a footwear or apparel retailer** (AAOI…VKTX).<br>**New: CAL's own record since 1980** (yfinance monthly, split-adjusted). Of 502 starts, 3.0% touched 5x within 60 months. Of 38 starts in a ≥60% drawdown, 10 hit, **all from market-crash lows** (2008-10 to 2009-09 and 2020-03 to 2020-10). **0 of 18 non-crash deep-drawdown starts hit; the best was 4.75x** (Sep-2011, from a 1.25% FY2011 margin trough). | **bear** (method). The bull's ×1.5 leans on a pandemic V-shape. The 2011 own-precedent (4.75x) is the honest upper reference. | yes |

**Notes on the rulings**
- **SOTP ("Famous is valued below zero"): split, not independently verified.** In a consistent ex-lease framework the bull's arithmetic holds: segment EBIT is struck after rent, so it pairs with ex-lease EV. On that basis, BP at 8x minus half of corporate exceeds the EV. The bear's "leases make Famous negative" mixes the ex-lease and lease-inclusive frameworks. The bear is still right on the practical point: separating a ~1%-margin chain carries lease-exit and stranded-cost friction. The Famous/BP split of the $625.1M lease liability is undisclosed in what either side read. Both sides agree this is a 1.5-2x floor argument, not a 5x path, so it does not move the probabilities.
- **Issue 2 is not a default midpoint.** 3.5% is (a) the verified FY2009-19 GAAP median (3.55%); (b) FY27 adjusted consensus (3.6%) less recurring specials, held flat to FY31; and (c) the bear's own segment build with its internally inconsistent corporate line corrected (3.7%).
- **Issue 3 changes the shape of the 5x requirement, not its likelihood class.** At the resolved Y5 balance sheet (35.9M shares, $68M net debt), 5x needs EBIT of **$208-222M at 8.0-7.5x**, which is at or above the FY22 record of $214.3M. Alternatively it needs **$151-167M at 11-10x**: FY2015 / FY24-type EBIT ($135-150M) plus some growth, at a multiple last paid in 2014-18 and Feb-2020. Neither is the base case, and both need Famous to recover from ~1% to ≥5%.
- **Agreed and not contested (taken as given, partly re-verified):**
  - The IEEPA refund ($55.6M COGS / $57.4M cash) is non-recurring (10-Q, verified).
  - FY26 adj. EPS guide is $1.40-$1.50, cut from $1.50-$1.65; Q4 adj. EPS -$0.05 to +$0.06 (8-K, verified).
  - No converts, warrants, ATM or shelf.
  - ABL of $266.4M, maturing 2030-06-27, with $329.0M available (XBRL debt verified; maturity and availability not re-read).

---

## 2. Errors found

**Bull**
1. **Stale P0.** It used $8.86 (18:37 UTC) against an IBKR last of $8.90 (20:59:58 UTC). 5x is $44.50, not $44.30, and every multiple is overstated by 0.45% (base 2.36x → 2.35x).
2. **"Long-run ~4% median" margin.** The FY2012-25 window includes the stimulus-era FY21-23 (7.2-7.4%). The XBRL FY2009-19 GAAP median is 3.55%, and FY2009-25 excluding FY2020 is 3.8%.
3. **Base FCF ramp.** $63-73M/yr from Y3 on ~$110-120M EBIT implies conversion of ~0.6+, against the verified FY22-24 average of 0.50 (XBRL OCF - capex / EBIT). The Y5 net debt of $42M is understated by ~$26M.
4. **Share-count framing.** "-1.0%/yr" is backward-looking: it was produced by the FY24 buyback (cover count 35.20M → 33.63M, Aug-Nov 2024). In the last 12 months, cover shares rose 1.82% and diluted WASO rose 0.84%.

**Bear**
1. **Exit-multiple history window.** "8.0x is above every quarter-end print", "normal median ≈6.0x" and "pre-2022 quarters are unusable" are all wrong.
   - The LongTermDebt tag carries the $198-199M notes for 2018-21, and LongTermDebtFairValue (~$200-210M) covers 2014-18.
   - On that data, EV/EBIT was 10.4-11.6x (2014-15), 10.5-11.7x (2018) and 10.9x (2020-02-01).
   - As a result, "5x needs EBIT above every fiscal year on record" holds only at multiples of 8x or below.
2. **Internally inconsistent corporate cost.** The bear's margin build uses -$78M of corporate cost while arguing that TTM corporate (-$80.4M) is inflated by refund-year incentive accruals. FY25 was -$59.0M. Corrected, its own build gives ~$107M (3.7%), not $94M (3.25%).
3. **Customer allowances, cherry-picked.** "+24% → rising markdown support" ignores the returns reserve in the same 10-Q table, which fell from $25.471M to $20.280M. Allowances plus returns were $42.7M vs $43.5M (-1.8%), and the 10-Q says the changes "generally reflect differences in relative sales volume".
4. **Tariff sensitivity framing.** The pre-mortem treats Vietnam at "20-35%" as incremental. The USTR text says "up to 35 percent, **net of existing Section 301 tariffs**", so the increment is smaller and UNVERIFIED.
5. **Trivial.**
   - The bull-case price is $59.12 in the bear's table; recomputed, it is $59.22 (234.5 × 7.5 − 77) / 28.4.
   - The cohort is stated as n=205 / touch5 21.0%; recomputed, it is n=203 / 20.7%. Both differences are immaterial.

**Spot-checked and correct:**
- Bull: base and bull Y5 prices ($20.87, $59.38); weighted 1.81x; EV/adj. EBIT 8.5x; ATH-day multiple ~8.9x.
- Bear: base $13.21 (1.48x); EBITDAR $303.3M and 2.8x lease-adjusted leverage; 5x EBIT need of $223M at 7.5x; weighted 1.15x.
- Q3 Famous adj. EBIT -53%; cover-share +1.82%.

---

## 3. Resolved base case (Year 5 = FY2031, ending ~Jan-2032, proxy for 2031-12-09)

**Model:** `/tmp/claude-0/s/834364320345/scratchpad/CAL/judge_model.py` (output `judge_model_out.json`).

**Starting point (2026-10-31):**
- Fully diluted shares 35.44M (TSM, agreed by both sides; cover count 34,512,958 verified).
- Net debt $229.7M (XBRL revolver $266.4M - cash $36.7M; a seasonal high comparable with December).

**Operating assumptions:**
- Tax 26% (guide 25-27%, verified).
- Interest 6% on net debt plus $1.5M of fees.
- D&A $55M and capex $52M (FY26 capex guide $52-55M, verified).
- ΔWC -$12M/yr, calibrated to the verified 0.50 FCF/EBIT conversion.
- Dividend $0.28/yr.

**Capital allocation:** buybacks of $12M/yr, and SBC of $13.2M/yr (XBRL TTM) issued as shares at $10 → $16.

| Line | Bull dossier Y5 | Bear Y5 | **Resolved Y3 (FY29)** | **Resolved Y5 (FY31)** |
|---|---|---|---|---|
| Revenue ($M) | 2,990 | 2,900 | 2,900 | **2,930** |
| GAAP operating margin | 4.0% | 3.25% | 3.5% | **3.5%** |
| EBIT ($M) | 119.6 | 94 | 101.5 | **102.6** |
| Interest ($M) | 7.9 | n/a | 12.2 | 7.9 |
| Net income ($M) | 82.7 | n/a | 66.0 | **70.0** (EPS $1.95) |
| FCF ($M) | 72.9 | ~60 | 57.0 | **61.0** (5-yr cumulative $272M) |
| Diluted shares (M) | 35.25 | 36.0 | 35.76 | **35.91** |
| Exit EV(ex-lease)/EBIT | 6.5x | 6.0x | 6.5x | **6.5x** |
| EV ($M) | 777 | 566 | 660 | **667** |
| Net debt ($M) | 42 | 90 | 144 | **68** |
| Equity ($M) | 736 | 476 | 516 | **599** |
| **Price** | $20.87 | $13.21 | $14.42 | **$16.68** |
| **Multiple of P0 ($8.90)** | 2.35x | 1.48x | 1.62x | **1.87x** (~2.03x with $1.40 of dividends) |
| Implied P/E | 8.9x | n/a | 7.8x | 8.6x |

**Sensitivities (Y5):**
- 8.0x exit: 2.36x.
- 4.0% margin: 2.29x.
- Bear inputs (3.25%, 6.0x): 1.51x.

**What 5x at Y5 needs** on this balance sheet:
- EBIT of $256M at 6.5x, $222M at 7.5x, $208M at 8.0x, $167M at 10x or $151M at 11x.
- The record fiscal-year EBIT is $214.3M (FY22). TTM adjusted EBIT is $62.8M.

**What 10x needs:** $297-408M of EBIT at 11-8x, a 10-14% margin. The record fiscal-year margin is 7.4%.

**Scenarios (resolved):**

| Scenario | Probability | Assumptions | Y5 multiple of P0 |
|---|---|---|---|
| **Bear** | 0.40 | Margin ~1.5%, revenue $2,650M, 6.5x, net debt ~$175M, ~41M shares | ~0.25x |
| **Base** | 0.56 | As in the table above | 1.87x |
| **Bull** | 0.04 | Bull's operating inputs (revenue $3,350M, 7.0% margin, heavy buybacks) with the multiple capped at 7.5x per Issue 3 | 6.6-7.4x; touches 5x ~FY30 |

The scenario probabilities sum to 1.00. The probability-weighted Y5 multiple is 0.40×0.25 + 0.56×1.87 + 0.04×6.65 ≈ **1.41x**, inside the base-rate median terminal range of 1.1-1.8x.

**Why P(bull) is 4%** (bull 5%, bear 3%):
- **Up from the bear's 3%:** the verified 2014-18 multiple history opens a second 5x route that does not need record EBIT (~5.5% margin at ≥10x; model variant 7.8x).
- **Down from the bull's 5%:** the following are verified and unfavourable:
  - the guide cut;
  - Famous adj. EBIT -53% in Q3;
  - FY27 consensus down 12% in 90 days;
  - Vietnam on the USTR list;
  - the share-count leak.
- **Both routes still need Famous to recover from ~1% to ≥5%.**

---

## 4. Final probabilities and adjustment chain

**Anchors** (`05_calibration/base_rates.json`, $150M-$5B, 7 windows):
- touch5: 2.8-7.9%, median 5.8%, "typical ~6%".
- touch10: median 1.0%.
- terminal5: median 2.6%.

**P5_touch** (≥ $44.50 at any time 2026-12-09 → 2031-12-09, or a deal at ≥ $44.50)

| Step | Factor | Running | Evidence (verified today unless noted) |
|---|---|---|---|
| Anchor | — | 6.0% | base_rates.json typical touch5 |
| Deep-drawdown / low-price cohort | ×2.3 | 13.8% | `cond_obs.pkl`: CAL-like cell touch5 20.7% (n=203) vs 9.0% for all cap-$300M-1B starts |
| Business type: no-growth footwear retail/wholesale, idiosyncratic drawdown | ×0.35 | 4.8% | 0 of 25 cell hits are footwear or apparel. CAL's own non-crash deep-drawdown starts: 0/18 reached 5x (best 4.75x). TTM organic growth ≈ +0.2% (both sides; SW-adjusted) |
| Target = all-time high | ×0.60 | 2.9% | $44.50 vs $44.51 ATH. Needs $208-222M EBIT at 7.5-8x (record) or $151-167M at 10-11x (mid-2010s multiple), vs TTM adj. $62.8M |
| Negative momentum and tariff overhang | ×0.85 | 2.4% | FY26 guide cut (8-K 2026-12-03); Q4 adj. EPS -$0.05 to $0.06; Famous Q3 adj. EBIT -53%; FY27 EPS consensus $2.27 → $1.99 in 90 days; USTR Vietnam up to 35% net |
| Name-specific offsets | ×1.25 | **3.0%** | 8-12x multiples at mid-cycle margins (2014-18, 2020-02); own 2011-15 precedent of 4.75x from a 1.25% margin trough; no converts/ATM/shelf; ABL to 2030 |
| **Scenario cross-check** | | | P(bull) 4% × P(touch \| bull) ~70% = 2.8%, plus ~0.2% of tails (a mid-cycle re-rating spike, or a squeeze with 11% SI per yfinance; a takeover at 5x today's price is not credible) ≈ **3.0%** ✓ |

**P5_touch = 3.0%** (bull 4%, bear 2.5%).

**P5_terminal** (price on 2031-12-09 ≥ $44.50, dividends reinvested):
- Chain: 2.6% × 1.8 (cell term5 8.4% vs 4.6%) × 0.35 × 0.60 × 0.85 × 1.25 × 1.15 (3.2% yield reinvested, IBKR) = **1.2%**.
- Cross-check: P(bull) 4% × P(≥5x at Y5 incl. dividends | bull) ~30% = 1.2% ✓.
- **P5_terminal = 1.2%.**

**P10_touch** (≥ $89.00):
- Chain: 1.0% × 2.8 (cell touch10 6.4% vs 2.3%) × 0.35 × 0.10 × 0.85 × 1.25 = **0.10%**.
- The ×0.10 reflects that $89 is 2.0x the ATH and needs $297-408M of EBIT (10-14% margin) against a record of 7.4%; even the bull scenario ends at 6.6-7.4x.
- **P10_touch = 0.1%.**

**Consistency checks:**
- P10_touch 0.1% ≤ P5_touch 3.0% ✓
- P5_touch ≥ P5_terminal 1.2% ✓
- P5_terminal ≤ P(bull) 4% ✓
- Only the bull scenario reaches 5x ✓

---

## 5. Verdict: **KILL**

**P5_touch is 3.0% against a CIO bar of >50%,** a miss of more than an order of magnitude. Both analysts reached the same conclusion; the resolution only moves the number between their estimates.

**Why not Watchlist Only?** That would need a datable trigger that could plausibly lift P5_touch into double digits. None exists:
- The Famous strategic review was not framed as a sale on the call (bull's transcript reading; not re-verified).
- Any separation carries the stores' leases.
- A takeover at ≥$44.50 would be a 5x premium.

**What CAL is:** a deep-value ~1.9-2.0x total-return idea (resolved base), with real downside (bear case ~0.25x, 40%). It belongs to a different mandate.

**Graveyard entry:** CAL dies because 5x P0 ($44.50) is exactly its all-time high, and getting there needs Famous Footwear to recover from a ~1% to a ≥5% margin plus either record EBIT at ~8x or a 2014-18-style 10x+ multiple, while tariffs (Vietnam up to 35% proposed) and share issuance at $9 work against it. The resolved base case is ~1.9x by Dec-2031, and P5_touch is 3%, nowhere near the >50% bar.

---

## 6. Sources (all fetched 2026-12-09 unless noted)

**SEC EDGAR (CIK 0000014707)**
- **XBRL companyfacts** (https://data.sec.gov/api/xbrl/companyfacts/CIK0000014707.json), fetched by me and saved as `judge_cf.json`. Tags:
  - OperatingIncomeLoss, SalesRevenueGoodsNet, RevenueFromContractWithCustomerIncludingAssessedTax (FY2009-FY2025);
  - LinesOfCreditCurrent, LongTermDebt, LongTermDebtFairValue, CashAndCashEquivalentsAtCarryingValue, WeightedAverageNumberOfDilutedSharesOutstanding;
  - dei:EntityCommonStockSharesOutstanding (cover counts 2024-03 to 2026-11-27).
- **8-K Ex-99.1, Q3 FY26**, acc. 0000014707-26-000172 (2026-12-03): https://www.sec.gov/Archives/edgar/data/14707/000001470726000172/cal-ex99d1.htm. Used for the FY26 and Q4 outlook and Schedule 5 segment adjusted operating earnings (Famous, BP, Eliminations; 13 and 39 weeks).
- **10-Q, Q3 FY26**, acc. 0000014707-26-000178 (filed 2026-12-08): https://www.sec.gov/Archives/edgar/data/14707/000001470726000178/cal-20261031x10q.htm. Used for:
  - the segment footnote ($55.6M tariff-refund COGS reduction) and the IEEPA note ($57.4M collected);
  - Known Trends (Section 301 dates);
  - Note 13 (912,946 net shares issued; SPI 469,045);
  - buybacks (250,000 shares);
  - contract balances (customer allowances $22.425M vs $18.023M; returns reserve $20.280M vs $25.471M).
- Stage-1 pack `01_screen/data/shortlist_enriched/CAL.json`: XBRL annual OCF and capex, FY2021-FY2025.

**Market data**
- **IBKR** `get_price_snapshot` conid 194318432: last $8.90 at 2026-12-09 20:59:58 UTC; bid/ask 8.71/8.98; prior close 8.74; 52-week $8.61-$15.01; yield 3.2%.
- **yfinance 1.8:**
  - CAL daily history since 1980-03-17 (split-adjusted closes and highs; ATH $44.51 intraday and $43.97 close on 2024-08-23);
  - quarter-end closes 2014-2026 for EV/EBIT (`judge_evebit.py`, `judge_evebit_out.json`);
  - own 60-month forward-touch history;
  - `earnings_estimate`, `revenue_estimate` and `eps_trend` (FY26 EPS $1.42, FY27 $1.99, down from $2.27 ninety days ago; FY27 revenue $2,877.8M).

**Calibration**
- `05_calibration/base_rates.json` (window medians computed by me).
- `05_calibration/cond_obs.pkl` (CAL-like cell recomputed; hit-ticker list).

**Web (primary)**
- USTR press release, 2026-11-25, "USTR Makes Determinations and Proposes Actions in 14 Section 301 Investigations Relating to Structural Excess Capacity": https://ustr.gov/about/policy-offices/press-office/press-releases/2026/november/ustr-makes-determinations-and-proposes-actions-14-section-301-investigations-relating-structural
- Secondary, for context only: https://www.internationaltradeinsights.com/2026/11/ustr-announces-proposed-section-301-excess-capacity-tariffs-on-fourteen-economies/ and https://www.bdo.com/insights/tax/ustr-proposes-new-section-301-tariffs-on-imports-from-14-economies

**Not re-verified by me (taken from the dossiers, flagged where used)**
- Q3 call transcript content (strategic-review framing; "about half" of BP's GM gain from tariffs).
- DEF 14A plan reserve.
- Lease split by segment.
- Q4 FY25 segment detail beyond what the agreed TTM figures imply.
- Short interest of 11.1% (yfinance).

**Scratch files:** `/tmp/claude-0/s/834364320345/scratchpad/CAL/judge_x.py`, `judge_evebit.py`, `judge_model.py`, `judge_scen.py` and their `*_out.json` files.
