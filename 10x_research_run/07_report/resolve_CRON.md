# CRON (Cronos Group Inc.): Stage-4 Reconciliation (CIO desk)

| Field | Value |
|---|---|
| Ticker | CRON (Nasdaq + TSX), IBKR conid 308077703, CIK 1656472. US domestic filer; FY = calendar year. |
| **P0** | **$3.11**: IBKR `get_price_snapshot` last, SMART, status REALTIME, ts 1796849997 = **2026-12-09 20:59:57 UTC** (last trade before the close). Bid/ask $3.08/$3.13; IBKR prior close $3.12; 13-week range $3.02-$3.91; 52-week range $2.38-$3.91. |
| P0 cross-check | yfinance shows a 2026-12-09 daily close of $3.12. Bull used $3.08 (19:02 UTC) and bear used $3.06 (19:29 UTC). Both are 1.0-1.6% below my P0, so all their multiples of P0 are slightly overstated. |
| 5x / 10x price | **$15.55 / $31.10**. At 371.56M FD shares (TSM, verified below) that is a **$5.78B / $11.56B** equity value, against **$1,155.5M** today. 5x needs EV to rise **12.1x**, from ~$416M to ~$5.04B. |
| Date | 2026-12-09 |
| Inputs | Bull: `02_dossiers/CRON_bull.md`. Bear: `03_redteam/CRON_bear.md`. Stage-1 pack: `01_screen/data/shortlist_enriched/CRON.json` (fetched 2026-12-09T17:04Z). |
| **Verdict** | **KILL** for the 5-10x mandate (not a short; the cash floor is real). **P5_touch 2.0%, P5_terminal 0.8%, P10_touch 0.3%.** Resolved base-case Y5 = **1.20x P0** (7x-9x range: 1.13-1.27x). Probability-weighted Y5 = **~1.09x**. |

**Restated to P0 = $3.11:**

| Case | Original | Restated |
|---|---|---|
| Bull base Y5 ($4.29) | 1.39x | 1.38x |
| Bull bull-case Y5 ($14.59) | 4.74x | 4.69x |
| Bear corrected base ($3.26) | 1.07x | 1.05x |

**Agreed and verified by me (not disputed):**
- No financial debt, converts, warrants, ATM or shelf.
- Basic shares 366,471,299 (10-Q cover, 2026-11-02). RSUs 5,085,838. Options 588,317 at C$5.68 are out of the money at P0 = C$4.44 (USDCAD 1.42888, yfinance 2026-12-09). DSUs 905,079 are cash-settled ($2.987M liability). All from 10-Q Note 8, accn 0001656472-26-000075. **FD = 371.56M.**
- Cash at 9/30/26 was $840.6M: cash plus restricted $415.0M (XBRL), STI $330.0M (XBRL), non-current GICs ~$95.6M (10-Q cash-flow statement: $95.7M purchased). Less the CanAdelaar closing payment of €42.5M (10-Q Note 15) gives **~$793M pro forma**.
- Both sides answer "no" to >50% for 5x. The disputes are about how far below the bar CRON sits and what the base case is worth.

---

## 1. Contradictions resolved

**Primary sources I re-fetched in this task (2026-12-09):**
- SEC XBRL companyfacts CIK0001656472.
- 10-Q Q3-26 full text (accn 0001656472-26-000075).
- Q3-26 Ex-99.1 (accn 0001656472-26-000074).
- CanAdelaar closing Ex-99.1 (accn 0001656472-26-000061).
- FY25 10-K text (accn 0001656472-26-000016), "Approval Rights" section.
- Israel Trade Levies Commissioner preliminary decision PDF, downloaded and text-extracted with pdftotext.
- IBKR snapshot.
- yfinance 1.8 (secondary): consensus, peer multiples, price history, FX.

| # | Issue | Bull | Bear | Ruling | Resolved input |
|---|---|---|---|---|---|
| 1 | **Earnings run-rate** (what EBITDA the EV is buying) | Q3 x4 + CanAdelaar = **$89.8M**; EV ~4.3x | TTM **$35.7M**; **$57.5M** pro forma; EV ~6.9x | **Bear** (note 1) | Pro-forma TTM adj. EBITDA **$57.6M**; EV/EBITDA ~7.2x at P0 |
| 2 | **NCI share of profits / NCI claim** | NCI at $52.7M book in EV; FY31 deduction $110M | NCI "65% of operating income", "25-40% of EBITDA", but deducts only **$104M** | **Bear on direction; both understate the size** (note 2) | FY31 NCI claim **$135M** |
| 3 | **Israel duty: size and persistence** | Flags it; mitigants are the 2025 veto and re-routing; never quantified | **$14.9-24.2M/yr if absorbed** (42-68% of TTM adj. EBITDA); GrowCo is ~65% of imports | **Bear** on materiality; the final outcome is unresolved (note 3) | Partial hit embedded in base margin; full hit is the bear scenario |
| 4 | **FY31 revenue** (incl. CanAdelaar trajectory) | **$390M** (~10%/yr after FY27; CanAdelaar steady) | **$330M** (FY27 organic only ~+10%; CanAdelaar EBITDA declining) | **Bear** (note 4) | **$340M** (FY27 $265M, then +6.5%/yr) |
| 5 | **FY31 adj. EBITDA margin** | 21% | 18% | **Bull**: the bear's 18% rests on a base-period error (note 5) | **20%** bottom-up = **$68M** |
| 6 | **Exit multiple** | 9x EBITDA | 7x | **Split, on evidence** (note 6) | **8x** (7x / 9x sensitivity) |
| 7 | **Calibration: takeout path, own-history spikes, survivor bias** | 4.5% / 1.5% / 0.8%; no survivor haircut; own spike "3.6x" | 1.9% / 0.8% / 0.3%; Altria cap; own best "3.16x" | **Bear, mostly** (note 7) | **2.0% / 0.8% / 0.3%** |

### Notes

**1. Run-rate (independently verified).**
- Ex-99.1 reconciliation:
  - Q3-26 adj. EBITDA **$17.076M**; 9M-26 **$35.243M**.
  - TTM = 35.243 + FY25 10.110 - 9M-25 9.654 = **$35.7M**, a 17.3% margin on TTM revenue of $206.2M (XBRL).
- CanAdelaar closing Ex-99.1: 1H-26 annualized net revenue **€41.6M** and adj. EBITDA **€20.1M**. At EURUSD 1.0897 (yfinance 2026-12-09) that is $45.3M / $21.9M.
- Pro-forma TTM adj. EBITDA is therefore **$57.6M**, a 22.9% margin.
- The Street does not annualize Q3. yfinance consensus (CAD, 5 analysts):
  - Q4-26 C$94.6M ≈ US$66.2M. That includes ~2.5 months of CanAdelaar (~$9.4M), which implies Q4 organic of **~$57M**, below Q3's $63.5M. This matches the CFO's Q4 seasonality warning that both sides cite.
  - FY27 C$399.0M ≈ US$279M. Less ~$45M of CanAdelaar, that gives organic FY27 growth of only ~+7-10%.
- Annualizing the best quarter (bull: $89.8M) is contradicted by that evidence. The bear is right. On my basis, EV at P0 is FD market cap $1,155.5M - $793M cash + $52.7M NCI book + $1.2M leases = $416M, or **~7.2x pro-forma TTM**. That is an ordinary sector multiple, not a 4x bargain.

**2. NCI (independently verified; both sides wrong on size).**
- XBRL `NetIncomeLossAttributableToNoncontrollingInterest`:
  - Q3-26 **$4.022M**; 9M-26 **$9.559M**.
  - TTM **$10.88M** (9.559 + FY25 6.518 - 9M-25 5.193).
  - It is rising fast: Q4-25 $1.33M, Q1 $1.96M, Q2 $3.58M, Q3 $4.02M.
- Consolidated 9M-26 operating income is $14.597M (XBRL), so the bear's "65%" ratio is arithmetically right. But it divides NCI's *after-tax net income* by *consolidated operating income*, which carries all corporate overhead. That is not a like-for-like share.
- A better gauge is to gross Q3 NCI income up for tax (~26.5%), NCI's half of GrowCo's intercompany interest (C$1.8M/qtr) and D&A. That gives roughly 29-33% of pro-forma consolidated EBITDA.
- Valuing NCI at ~10x its earnings, the average of the TTM ($10.9M) and Q3-annualized ($16.1M) figures, gives **~$135M**. That is above both the bull's $110M and the bear's own $104M.
- The bear is right that NCI is "bigger than it looks", but its bridge under-deducts it.

**3. Israel duty (independently verified in the primary document).**

From the Commissioner's preliminary decision PDF (my pdftotext extraction):
- **Investigation period:** dumping period July 2025-June 2026; injury period July 2023-June 2026.
- **GrowCo's volume:** GrowCo exported "[more than 19,000] kg" to Israel, **~65% of all subject imports** in the investigation period.
- **Pricing:** GrowCo's export price was CAD [800-1,300]/kg, against a constructed normal value of CAD [2,100-2,600]/kg.
- **Intercompany tie:** GrowCo must sell 70% of its output to sister companies.
- **Market:** total imports were 16,133 kg in 2023 and 32,853 kg in 2025.
- **Section 6 terms:**
  - The provisional security runs for **six months** at **GROWCO 140.30%**. Other rates: Cielo 10.90%, Koots 19.50%, Alberta 51.40%, 13 named exporters 30.60%, all others 246.30%.
  - The Commissioner instructs the Tax Authority to collect the security.
  - A petition can be filed within 15 days.
  - Final findings go to the advisory committee and then to the **Minister of Economy**.

The 10-Q (Note 10) confirms the 2024-25 precedent: the **Minister of Finance's** memorandum of 2025-04-10 acted as a veto, and the Ministry of Justice sustained it on 2025-04-29.

The bear's cost arithmetic is correct (19,000 kg x C$800-1,300 x 140.3% / 1.4342 = US$14.9-24.2M a year), but it is a worst case:
- It assumes the duty becomes final and is absorbed in full on 12 months of volume.
- A security is not yet a final duty.
- Re-sourcing to rivals at 10.9-30.6% is the likelier response. That costs GrowCo its main outlet, and the NCI absorbs half of GrowCo's lost profit.

On materiality the **bear wins**. The bull never quantified the hit, and Israel was **$15.088M (24%) of Q3-26 revenue** with +33% reported growth but only **+19% in constant currency** (10-Q geographic table; Ex-99.1). Whether the duty becomes final is **unresolved**. I embed a partial hit in the base case: the organic margin is held at TTM rather than rising to the Q3 level. The full hit is the bear scenario.

**4. FY31 revenue (independently verified inputs).**
- **CanAdelaar is not a grower** (8-K Ex-99.1):
  - Adj. EBITDA fell from **€24.2M (TTM Sep-25) to €20.1M annualized (1H-26), -17%**, "primarily reflects increased competition now that the Wietexperiment is fully operational".
  - Revenue was flat: €40.6M (TTM Sep-25) to €41.6M.
  - The program prohibits imports and exports, so the market is closed.
- **Consensus organic FY27 is ~+7-10%** (note 1).
- **Resolved path:**
  - FY27 $265M: the bull's own number, already below the US$279M consensus, which mostly predates the 2026-12-02 duty.
  - Then +6.5%/yr to **~$340M**. The drivers: Canada's market is +1% (Ex-99.1, Hifyre) and Spinach is gaining share; Germany is growing at falling prices; Israel is at risk.
- The bull's $390M needs ~10%/yr organic on top of a full Israel franchise. The bear's $330M is within 3% of my figure, so this is a **bear** ruling.

**5. FY31 margin (bear's argument contains an error).**
- The bear justifies 18% as "above the 17.3% TTM". But 17.3% is the **ex-CanAdelaar** TTM, while the bear's own audit (row 2) states a pro-forma TTM margin of **22.9%**.
- CanAdelaar runs at ~48% EBITDA margin (€20.1M / €41.6M). So 18% on $330M implies the organic business falls to ~15%, *below* today's TTM. That contradicts Q2-Q3 GAAP operating profits of $7.4M and $9.0M (XBRL).
- **Bottom-up resolved figure:**
  - Organic FY31 revenue $298M x 17.3%, the TTM margin with no Q3 uplift as an Israel/Germany haircut, = $51.6M.
  - Add CanAdelaar declining to ~$17M (the bear's own path).
  - Total **$68M = 20%**. That is closer to the bull's 21%, so on this issue the **bull** wins.

**6. Exit multiple (peer data re-pulled).**
- yfinance `enterpriseToEbitda` (2026-12-09) for the five profitable peers both sides cite: VFF 5.05x, GTBIF 6.04x, HITI 8.39x, OGI 10.78x, CURLF 13.86x. **The median is 8.4x.** TLRY (33.2x on depressed EBITDA) is excluded.
- The market today pays ~7.2x pro-forma TTM for CRON's operations (note 1).
- 8x is the evidence-based point between these two anchors: the bull's 9x sits above the peer median, and the bear's 7x sits at today's depressed level. Sensitivity is ±0.07x of P0 per turn.
- The bull's **20-22x bull-case multiple is above every current peer.** At the highest peer (13.9x), the bull's own bull case is worth **$10.54 = 3.39x P0**, not 4.69x.

**7. Calibration (verified where possible).**
- **Altria (independently verified).** FY25 10-K "Approval Rights": until Altria owns <10%, Cronos may not merge, acquire assets >C$100M or dispose of >C$60M without Altria's prior written consent. Altria held 156,573,537 shares (41.6%; DEF 14A, per both sides; 42.7% of today's basic count). The "acquired at ≥5x" path therefore runs only through Altria. Paying $15.55 for the other ~215M FD shares (~58%) would cost ~$3.3B for an operating business earning ~$58M of pro-forma EBITDA, of which ~30% belongs to NCI. **Bear.**
- **Own-history spikes (yfinance monthly).**
  - The bear's "best 60-month touch since 2019 = 3.16x" ($5.01 Sep-2020 close to $15.83 Feb-2021 high) is correct for that window.
  - The full history is larger. From the Jul-2018 close of $6.05 to the Feb-2019 high of $25.10 is a **4.15x touch in 7 months**. The bull's "3.6x" used closes.
  - That spike came *before* the March-2019 Altria cash infusion, when there was no cash ballast. Since then the best touch is 3.16x. Neither episode reached 5x.
- **Survivor bias.** The base-rate file is survivors-only, so the bear's x0.85 haircut is legitimate. The bull omitted it.
- **Mania optionality.** The bull's x1.3 overstates it. The 2026 Schedule III rule (both sides cite FR 2026-08176) produced no sustained rally: the 52-week high is only $3.91.

---

## 2. Errors found

| # | Side | Error | Effect |
|---|---|---|---|
| 1 | Bull | CanAdelaar revenue €41.1M and adj. EBITDA €19.8M are back-solved from the rounded "1.4x / 2.9x" multiples. The 8-K Ex-99.1 discloses **€41.6M / €20.1M**. | ~1.5% understatement; immaterial |
| 2 | Bull | "Reported-basis EV $342.0M" uses the basic market cap ($1,128.7M), although the header uses FD ($1,144.4M). FD-consistent EV is $357.7M reported / $405.3M pro forma. | EV understated ~$16M |
| 3 | Bull | Headline "EV ~4.3x run-rate EBITDA" annualizes the single best quarter. Consensus implies Q4-26 organic revenue (~$57M) below Q3 ($63.5M). | Overstates cheapness: ~7x TTM pro forma, not 4.3x |
| 4 | Bull | The P10_touch chain multiplies out to 0.87%, which is reported as "0.8%". The base rate is cited as "~1.2%" vs the file median of 1.03%. | Minor |
| 5 | Bull | Own-history mania move stated as 3.6x (monthly closes). On the touch definition it was **4.15x** (Feb-2019 high $25.10). | Understates own-history touch (pre-cash era) |
| 6 | Bear | FY31 18% margin is benchmarked to the ex-CanAdelaar TTM of 17.3%. Its own pro-forma TTM is 22.9%, so 18% implies an organic margin of ~15%. | EBITDA understated ~$7-9M; ~0.06x of P0 |
| 7 | Bear | The base bridge subtracts NCI dividends ($4M/yr) from an "attributable FCF" that Section 1c already defined *net* of NCI dividends. | ~$20M double count, ~0.02x |
| 8 | Bear | "NCI took 65% of operating income" divides NCI net income by consolidated operating income, which is not like-for-like. Its own NCI deduction ($104M) is then *below* the bull's ($110M) and below a valuation on verified NCI earnings (~$135M). | Internally inconsistent; the size cuts against the bear's own bridge |
| 9 | Bear | "Best 60-month touch since 2019 = 3.16x" silently drops the 2018-19 window (4.15x). It is defensible only because that window predates the Altria cash. | Selective window; no change to conclusion |
| 10 | Both | Pro-forma cash of $793M deducts only the €42.5M closing payment. The 10-Q says the €57.5M base price is "of which approximately €42.5 million was paid at closing", so ~€15M (~$16M, including the €12.5M DCMR withholding) remains an obligation or assumed liability, on top of the earnout. Neither bridge deducts it. | ~$16M, ~0.014x |

Checked and found correct:
- The bear's duty arithmetic.
- FD share count 371.56M (both sides).
- The bear's 1y realized vol of 40.1% (my recompute; 3y 44.5%).
- The bull's 38.4% incremental operating margin.
- TTM interest income of $36.5M (XBRL: 26.910 + 39.963 - 30.404). Interest income is falling: Q3-26 $9.241M vs Q3-25 $11.742M.
- 9M-26 FX gain of $33.688M against an OCI translation loss of -$43.636M (XBRL).

---

## 3. Resolved base case (FY2031, Year 5)

| Line | Bull base | Bear base | **Resolved** | Basis |
|---|---|---|---|---|
| Revenue | $390M | $330M | **$340M** | Note 4 |
| Adj. EBITDA margin | 21% | 18% | **20%** | Note 5: organic $298M x 17.3% + CanAdelaar $17M |
| Adj. EBITDA (100% consolidated) | $82M | $59M | **$68M** | |
| Exit multiple | 9x | 7x | **8x** | Note 6 |
| EV | $737M | $416M | **$544M** | |
| Net cash at FY31 | $705M (after $100M M&A) | $711M | **$762M** | Start $793M, less ~$16M base-price balance (error 10), less ~$22M earnout, plus 5 x (attributable op. FCF ~$30M + after-tax interest ~$16.5M - buybacks $45M). M&A treated as value-neutral. |
| + non-op loans/investments | +23 | +23 | **+$23M** | High Tide loan and warrant etc. (bull, 10-Q) |
| - NCI claim | -110 | -104 | **-$135M** | Note 2 |
| - leases | -1 | -1 | **-$1M** | |
| **Equity value** | $1,354M | $1,045M | **$1,193M** | |
| Diluted shares | 316M | 320M | **320M** | $45M/yr buybacks at ~$3.1-3.5 retire ~68M; +0.8%/yr SBC; within the 18.7M/yr cap (10-Q) |
| **Price** | $4.29 | $3.26 | **$3.73** | |
| **Multiple of P0 ($3.11)** | 1.38x | 1.05x | **1.20x** (7x: 1.13x; 9x: 1.27x) | |

**Scenarios:**

| Scenario | Weight | Y5 multiple | Notes |
|---|---|---|---|
| Bear | 0.40 | ~0.65x | Israel duty final; Germany glut; CanAdelaar decline; repeat of PharmaCann-style M&A. The weight reflects the verified 140.3% rate and the -$801.5M cumulative 2020-25 operating losses (Stage-1 XBRL). |
| Base | 0.55 | 1.20x | |
| Bull | 0.05 | ~3.4x at 13.9x | Bull's own FY31 bull case ($243M EBITDA). Reaching 5x needs ≥20x, above every peer. |

Probability-weighted Y5 ≈ **1.09x**.

**What 5x needs:**
- Equity of $5.78B, i.e. EV of ~$5.04B (**12.1x** today's ~$416M).
- At 20x that is ~$250M of EBITDA, ~4.4x pro-forma TTM. At 10x it is ~$500M, ~9x pro-forma TTM.
- No verified catalyst on the calendar delivers either.

---

## 4. Final probabilities and adjustment chain

Base rates come from `05_calibration/base_rates.json`, $150M-$5B starts, medians of seven 60-month windows (2011-2021), survivors only: touch ≥5x **5.83%**, touch ≥10x **1.03%**, terminal ≥5x **2.60%**.

| Step | Factor | P5_touch | P5_terminal | P10_touch | Evidence (verified in this task unless noted) |
|---|---|---|---|---|---|
| Base rate | – | 5.83% | 2.60% | 1.03% | base_rates.json medians |
| Survivor bias | x0.85 | 4.96% | 2.21% | 0.88% | The file states it uses survivors only |
| Cash ballast / low vol | x0.45 | 2.23% | 0.99% | 0.39% | 5x equity needs a 12.1x EV increase ($416M → $5.04B), because ~$793M pro-forma cash is ~69% of FD market cap. Realized vol is 40.1% (1y). |
| Verified inflection | x1.3 | 2.90% | 1.29% | 0.51% | TTM revenue +55.8%; Q2/Q3-26 GAAP operating income $7.4M / $9.0M (XBRL); adj. EBITDA Q3 $17.1M (Ex-99.1). Capped at x1.3, not x1.6: the run-rate is not annualizable (note 1) and ~30% of EBITDA belongs to NCI (note 2). |
| Israel duty on the profit engine | x0.7 | 2.03% | 0.90% | 0.36% | 140.3% provisional security on GrowCo, ~65% of subject imports (Israeli decision §6); Israel is 24% of Q3 revenue (10-Q) |
| Altria control / no third-party takeout | x0.85 | 1.72% | 0.77% | 0.30% | 10-K approval rights over mergers and >C$100M acquisitions; ~42% holder |
| Cannabis-mania optionality (touch only) | x1.15 | **1.98%** | n/a | **0.35%** | CRON touched 4.15x in 7 months in 2018-19 (pre-cash); peers spiked in 2021. Partly offset: 2026 Schedule III produced no sustained rally (52-week high $3.91). |

**GBM cross-check** (martingale drift, T = 5 years; my computation):

| Measure | σ = 40.1% (1y) | σ = 44.5% (3y) |
|---|---|---|
| P5_touch | 3.0% | 4.4% |
| P5_terminal | 1.2% | 1.7% |
| P10_touch | 0.30% | 0.59% |

The fundamental chain sits below the pure-volatility model because GBM gives no weight to the Altria takeout cap, the Israel duty or the NCI leakage.

**Final:**
- **P5_touch = 2.0%**
- **P5_terminal = 0.8%**
- **P10_touch = 0.3%**

**Consistency:**
- P10_touch (0.3%) ≤ P5_touch (2.0%).
- P5_terminal (0.8%) ≤ P5_touch.
- P5_terminal (0.8%) ≤ P(bull) (5%). At the max peer multiple the bull case is ~3.4x, so only its ≥20x-multiple tail (~15% of the scenario) reaches 5x: 5% x ~15% ≈ 0.8%.

**Against the CIO bar (P5_touch > 50%):** CRON reaches ~1/25th of it.

---

## 5. Verdict: **KILL** (for the 5-10x mandate)

- **The bear wins the decision-relevant disputes:**
  - the run-rate (TTM, not the best quarter annualized);
  - the Israel duty's materiality (verified 140.3% on the ~65%-of-imports exporter);
  - FY31 revenue;
  - the takeout path (verified Altria veto rights).
- **The bull wins on margin**, where the bear mis-benchmarked against the ex-CanAdelaar TTM.
- **Both sides understate the NCI claim** and omit the ~€15M unpaid CanAdelaar balance.
- **Resolved base case: 1.20x P0 in five years.** This is a cash-backed, modestly cheap, improving business, not a multi-bagger.
- **Not a short.** About $793M of pro-forma cash (~69% of market cap), no debt and positive operating profit form a floor. The stock traded below cash in 2023 rather than going to zero.

**Watch items that would change nothing about the 5x verdict but would move the 1.2x base:**
- the final Israeli determination (~mid-2027) and any Finance Ministry veto;
- the Q4-26 10-K "Israel" and "Other countries" lines;
- CanAdelaar's Bibob outcome;
- the size and multiple of the next acquisition (Altria consent needed above C$100M).

**Graveyard entry:** CRON is a $1.16B cash box (~$793M pro-forma cash) attached to a genuinely improving cannabis business, ~30% of whose profits belong to minority partners; a 5x needs EV to rise ~12x to ~$5B, which requires ~$250M+ of EBITDA at a multiple above every current peer. With a fresh 140.3% Israeli duty on its main export supplier and Altria holding merger and large-acquisition vetoes, the resolved P5_touch is ~2%, about 1/25th of the >50% bar.

---

## 6. Sources (all fetched or derived 2026-12-09)

**Market data (IBKR):**
- IBKR `get_price_snapshot`, conid 308077703: last $3.11 at ts 1796849997 (20:59:57 UTC), bid/ask $3.08/$3.13, prior close $3.12, misc_statistics, REALTIME.

**SEC EDGAR:**
- XBRL companyfacts CIK0001656472:
  - NetIncomeLossAttributableToNoncontrollingInterest;
  - InterestIncomeExpenseNonoperatingNet;
  - ForeignCurrencyTransactionGainLossUnrealized;
  - OtherComprehensiveIncomeLossForeignCurrency...;
  - ComprehensiveIncomeNetOfTax;
  - OperatingIncomeLoss;
  - ProfitLoss / NetIncomeLoss;
  - CashCashEquivalentsRestricted...;
  - MinorityInterest;
  - PaymentsForRepurchaseOfCommonStock;
  - PaymentsOfDividendsMinorityInterest.
- 10-Q Q3-26, accn 0001656472-26-000075: income statement, geographic table, Notes 8, 9 (18,712,918-share cap), 10 (anti-dumping history and veto), 15 (CanAdelaar, €42.5M of €57.5M paid at closing), cash-flow statement.
- 8-K Ex-99.1 Q3-26, accn 0001656472-26-000074: adj. EBITDA reconciliation ($17,076K Q3; $35,243K 9M); Israel +33% / +19% constant currency.
- 8-K Ex-99.1 CanAdelaar closing, accn 0001656472-26-000061: €57.5M base; 0.5x Normalized EBITDA earnout for 2026 and 2027; EBITDA €24.2M → €20.1M "increased competition"; revenue €41.6M annualized; import/export prohibition.
- 10-K FY25, accn 0001656472-26-000016: Investor Rights Agreement "Approval Rights".

**Israel Trade Levies Commissioner:**
- Preliminary decision, medical-cannabis inflorescences from Canada: https://www.gov.il/BlobFolder/reports/dumping-inquiry-cannabis-26-2/he/dumping_cannabis2026-2_Preliminary-Decision-Cannabis-2026.pdf. Downloaded and pdftotext-extracted; used the investigation periods, the GrowCo >19,000 kg / ~65% share, the price ranges, the 70% sister-company rule and the §6 security table and procedure.

**yfinance 1.8 (secondary):**
- CRON revenue_estimate in CAD (Q4-26 C$94.6M; FY26 C$318.3M; FY27 C$399.0M; 5 analysts).
- CRON monthly and daily prices: Jul-2018 close $6.05; Feb-2019 high $25.10; Sep-2020 close $5.01; Feb-2021 high $15.83; 2021-12-09 close $4.49.
- Realized vol: 1y 40.1%, 3y 44.5%.
- Peer enterpriseToEbitda: VFF, GTBIF, HITI, OGI, CURLF, TLRY.
- FX: USDCAD 1.42888; EURUSD 1.08968.

**Internal inputs:**
- Base rates: `05_calibration/base_rates.json` (medians recomputed).
- Stage-1 pack: `01_screen/data/shortlist_enriched/CRON.json`.
- Bull dossier: `02_dossiers/CRON_bull.md`.
- Bear red-team: `03_redteam/CRON_bear.md`. DEF 14A (Altria 156,573,537 shares) is cited via both and was not re-fetched.
- Scratch model: `/tmp/claude-0/s/834364320345/scratchpad/CRON/resolve_model.py`.
