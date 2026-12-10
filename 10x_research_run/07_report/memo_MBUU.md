### 3. MBUU - Malibu Boats, Inc. (research memo: Kill, not on the watchlist; does not meet the >50% bar)

**This is a research memo (Kill; not on the watchlist), not a buy recommendation.** The final verdict is **Kill** for the 5-10x mandate: reconciled P5_touch is **3.4%** against the >50% CIO bar (missed by ~15x), and the reconciled base case is **2.24x P0** at Year 5 (`07_report/resolve_MBUU.md`). The reconciliation itself judged a watchlist slot "not warranted". MBUU ranks #3 of 12 because the other names are weaker, not because 5x is within reach.

**Reference price and scale.**
- **P0 = $20.66**: IBKR `get_price_snapshot`, conid 143541502 (SMART, REALTIME), last-trade ts 1796849991 = 2026-12-09 20:59:51 UTC, bid/ask 20.22/22.00 (resolve). I re-queried IBKR for this memo on 2026-12-09 and got the same print and quote.
- **5x = $103.30; 10x = $206.60.** The all-time high is $93.00 intraday (Mar-2021, yfinance via resolve), so **5x is above the ATH**. The 52-week range is $18.41-34.97 (IBKR via resolve).
- **Scale:** FD shares 20.59M, FD market cap $425.4M, core EV $558.8M; face debt $173.75M, cash $40.34M (10-Q, 2026-09-30; `03_redteam/MBUU_bear.md` s.2f).

#### Core variant perception

**What the market may be underestimating** (`02_dossiers/MBUU_bull.md` s.7): the stock is priced on trough earnings. TTM adj. EBITDA is $76.4M (7.9% of $972.8M), against 20.3-20.5% margins in FY21-23 and ~16-17% GAAP EBITDA in FY16-20. Core EV/TTM adj. EBITDA is ~7.3x and P/S is at the 0th percentile of its 5-year range. Saxdor adds a high-ASP growth leg now also built in the US; net leverage is 1.74x and the debt runs to 2031-07-10. The reconciliation upheld three bull points: (1) the exit multiple is not structurally capped at 4-5x, since FY17-19 traded at 7.9-10.8x GAAP EBITDA on 16.4-16.7% margins (XBRL + yfinance); (2) on a seasonal like-for-like basis the H2-CY26 margin guide (5.7%) is ~55bp above H2-CY25 (5.15%), so margins are not "still falling"; (3) buybacks are a verified habit (diluted WASO -7.9% from Sep-23 to Mar-26, before the Saxdor issuance).

**Reconciled verdict: the view holds as a ~2x cyclical recovery, not a 5x.** The bear won rulings 1, 4 and 7, the bull won ruling 6, and rulings 2, 3 and 5 were split (resolve s.1). The core franchise is moving the wrong way: in the Sep-26 quarter, Malibu-segment sales fell -9.1% and segment adj. EBITDA -46.5% (margin 13.9% → 8.2%), while MasterCraft's Performance & Wake sales rose +40.5% (MBUU 10-Q Note 18; MCFT 8-K Ex-99.1, 2026-11-10). Legacy EBITDA ex-Saxdor fell -10.4%; the consolidated margin is up only because of Saxdor, whose 8.0% segment margin carries no corporate allocation. The FY27 guide was superseded, Q1T sales missed the guided range, and Q1T GAAP operating income of $13.15M includes a one-off $15.0M Starr credit (ex-credit Q1T pre-tax: -$6.7M). 5x needs ~$237-271M of EBITDA (near the $284M FY23 record) at 7-8x, and MBUU has never been paid ≥7x on ≥$250M of EBITDA.

#### Verified 5x/10x math bridge

**Common inputs** (resolve s.3, model `resolve_model.py`): P0 $20.66; start FD 20.59M shares; opening net debt $133.4M less a $15M Dec-26 seasonal FCF credit; D&A $52M/yr; SBC 0.55% of sales; capex 3.5%; ΔNWC 12% of Δsales; interest 5.5%; tax 25%; $4M/yr of recurring "non-recurring" fees; TRA $38.7M paid at $3.3M/yr. Year 3 = FY Dec-2029; Year 5 = FY Dec-2031.

| Row | Bear Y3 | Bear Y5 (p=0.38) | Base Y3 | **Base Y5 (p=0.55)** | Bull Y3 | Bull Y5 (p=0.07) |
|---|---|---|---|---|---|---|
| Revenue | $950M | $1,020M | $1,135M | **$1,200M** | $1,330M | $1,500M |
| Adj. EBITDA (margin) | $66.5M (7.0%) | $86.7M (8.5%) | $122.6M (10.8%) | **$138.0M (11.5%)** | $199.5M (15.0%) | $262.5M (17.5%) |
| Net income / FCF | $0.3M / $14.9M | $16.6M / $31.6M | $41.8M / $51.6M | **$55.8M / $65.5M** | $98.2M / $92.0M | $148.5M / $144.6M |
| Diluted shares (dilution assumption) | 21.35M | 21.91M (+1.25%/yr: SBC issued at low prices, no buybacks, $10M earnout in cash) | 20.13M | **19.43M (-1.15%/yr: 35% of post-earnout FCF to buybacks, $35M earnout in cash)** | 20.05M | 18.79M (-1.8%/yr: 50% to buybacks, $84.2M maximum earnout in cash) |
| Exit EV/adj. EBITDA → EV | 5.5x → $366M | 5.5x → $477M | 6.5x → $797M | **6.5x → $897M** | 7.0x → $1,397M | 7.0x → $1,838M |
| Net cash (+) / debt (-); remaining TRA | -$78.1M; -$28.8M | -$21.7M; -$22.2M | -$57.5M; -$28.8M | **+$23.4M; -$22.2M** | -$64.6M; -$28.8M | +$68.2M; -$22.2M |
| Implied price / **multiple of P0** | $12.12 / **0.59x** | $19.76 / **0.96x** | $35.29 / **1.71x** | **$46.23 / 2.24x** | $64.99 / **3.15x** | $100.24 / **4.85x** |

**Where each column comes from.**
- **Y5 columns:** every row is from the resolve s.3 Y5 table.
- **Y3 columns:** my derivation, not in the source files. I re-ran the unchanged `resolve_model.py` on 2026-12-09 (it reproduces every Y5 cell) and valued CY2029 at the same scenario exit multiple, net of the TRA balance after three payments.
- **Weighting and earlier stages:** the probability-weighted Y5 is ~1.94x (resolve), about 14%/yr. The bull dossier's Base was 2.64x at its stale P0 (2.58x at $20.66); the red-team's Base was 1.70x, weighted 1.59x (`MBUU_bear.md` s.5).
- **Not modeled in any column:** a share-settled earnout (up to 4.08M shares, +19.8% at P0) or an ATM draw on the $300M shelf (~14.5M shares of capacity at P0). Both are handled as a x0.95 probability drag and as kill criterion K3 (resolve ruling 2).

**What must be true for 5x ($103.30; ~$1.94B equity on 18.79M shares).** *Terminal:* on the bull's net cash and share count, Y5 adj. EBITDA of $271M at 7.0x or $237M at 8.0x (resolve s.3). That is ~$1.5B of revenue (above the FY23 record of $1,388M) at a ≥17.5-18% margin, plus an exit of ≥7.3x; the reconciled bull reaches only 4.85x. *Touch:* the market must value the bull's CY2030 EBITDA of $236M at ≥8.6x during 2030; on CY2029 EBITDA it would need 10.9x (my run of the resolve model). MBUU last traded at such multiples in FY17-19 on far smaller EBITDA, and at 8.64x in Jun-2021.

**What must be true for 10x ($206.60; ~$3.9B equity).** ~$390-430M of adj. EBITDA at 9-10x, which is 37-51% above the $284M record, and an equity value about 2x the COVID-peak market cap (resolve s.4). No reconciled scenario comes close.

#### Key bear counterarguments

1. **The highest-margin franchise is losing to its closest peer.** Malibu-segment units were 505 vs 538 and net price per unit -3.2% (`MBUU_bear.md`); segment EBITDA was -46.5%, while MCFT P&W units rose +21.2% with $/unit +16.2% (resolve ruling 4, verified). Management's "gain share" claim comes with no figures. Wake-boat lake restrictions are spreading: Vermont is down to 18 lakes, with bills pending in WI, CT and NC (`MBUU_bear.md` s.3a).
2. **Earnings quality is poor, and the peak was a pull-forward.** Adj. EBITDA runs 48-56% above GAAP EBITDA, with "professional fees" added back every year ($3.1M / $5.0M / $4.0M). Revenue fell -40% from FY23 to FY24, and adj. margins since have been 9.9% / 9.3% / 8.1% (`MBUU_bear.md` s.1b, s.3d).
3. **Dilution capacity is already in place.** A $300M S-3 with rule 415(a)(4) ATM language went effective 2026-09-08. The earnout can be settled in shares "at the Company's sole discretion", and its first conditions are met. Zero shares were bought back in Q1T against a $70M authorization, and buybacks stop above 2.75x leverage (2.27x gross today). All verified (resolve ruling 2).
4. **Dealer concentration can turn a downturn into a balance-sheet event.** The top-10 dealers were 62.4% of FY26 sales (up from 42.8%); OneWater is 22.3% of sales and 3.8x levered; $351.6M of floor-plan repurchase obligations carry no reserve; MarineMax agreed (2026-08-10) to be taken private by Blackstone-backed Safe Harbor Marinas; the closing is reported by secondary sources only (UNVERIFIED; bear only, `MBUU_bear.md` s.1f, s.3c).
5. **Credibility.** An SEC settlement in principle ($300K penalty plus cease-and-desist) over negligent channel-inventory MD&A (8-K 2026-11-27), the exact variable the recovery thesis relies on. Saxdor was excluded from FY26 ICFR, and the previous acquisition took an $88.4M impairment (FY24).

**Does the upside justify the risk?**
- **At the CIO bar, no.** P5_touch is 3.4% against >50%. The only route to 5x is the 7% bull scenario, plus an exit of ≥7.3x or ≥8.6x on 2030 EBITDA.
- **At a 2x bar ($41.32), it is marginal and still not clearly above 50%.** $41.32 is above the 52-week high of $34.97 (1.69x). The base clears 2x by 12% at Y5 ($46.23) but not at Y3 (1.71x). On the base's net cash and share count, 2x at Y5 needs ~$123M of adj. EBITDA at 6.5x (10.3% margin) or ~$134M at 6.0x, against $82.5M for CY26E; resolve sensitivities give exactly 2.00x at a 10.5% margin and 1.75x at a 5.0x exit.
- **The rough odds of 2x are below 50%.** My uncalibrated estimate is P(terminal ≥2x) ≈ 0.07 + 0.55 x ~0.5-0.6 ≈ 35-40%. MBUU's empirical cell (n=209) agrees: 52.6% touched ≥2x and 32.5% ended ≥2x within 5 years, but the 52 starts before 2016-06, most of whose windows ended before or early in the COVID boom, managed only 25.0% / 15.4%, and all are survivor-biased upward (`05_calibration/cond_obs.pkl`, my query, 2026-12-09). A 2x touch is a coin flip at best. The ~1.94x weighted outcome is a value case outside this mandate, and the red-team found no informational edge for it.

#### Three falsifiable kill criteria

These are the red-team's K1-K3 (`MBUU_bear.md` s.7), made checkable from filings; any trip confirms the Kill. They test the bull path, the only route to 5x, which needs CY2027 revenue of $1,080M at a 10.0% margin ($108M). The reconciled base for CY2027 ($1,045M / $94M) would already trip K1.

| # | KPI (filing) | Kill threshold | Window |
|---|---|---|---|
| K1 | Initial CY2027 outlook (8-K Ex-99.1 issued with the transition-period results) | Adj. EBITDA guide midpoint **< $100M** (below the superseded FY27 low end of $101M), **or** net sales guide midpoint **< $1.08B** | March 2027 (timing stated by the company in the 2026-11-05 Ex-99.1) |
| K2 | Malibu segment (segment note) vs MCFT Performance & Wake (MCFT 8-K Ex-99.1). Oct-Dec 2026 = 10-KT six-month segment figures less the Q1T 10-Q Note 18 figures | Malibu net sales **down YoY** *and* segment adj. EBITDA margin **< 12.0%** in **both** the Dec-26 and Mar-27 quarters, while MCFT P&W net sales are up YoY in its comparable quarters | Dec-26 and Mar-27 quarters (reported by ~May 2027) |
| K3 | Leverage and dilution (debt note + adj. EBITDA reconciliation; EDGAR filing index; earnout note) | Any one of: face debt / TTM adj. EBITDA **> 2.5x** at a quarter-end (2.27x at Sep-26); **any 424B5 or ATM sales agreement** under Reg. No. 333-298613; **≥ 1.0M Class A shares** issued for the Saxdor earnout | Through the Sep-2027 quarter (reported ~Nov 2027) |

#### Catalyst calendar

| Date | Event | KPI to watch |
|---|---|---|
| 2026-12-31 | Transition period (Jul-Dec 2026) ends | Dec-quarter guide: sales $236-248M, adj. EBITDA $13-15M. Six-month guide: $489-501M / $27.3-29.3M (Ex-99.1 2026-11-05, via bull) |
| ~Feb 2027 (UNVERIFIED) | MCFT Dec-quarter results | P&W net sales and units YoY (K2 comparator) |
| March 2027 (company-stated; day UNVERIFIED) | Transition-period results (10-KT) plus the initial CY2027 outlook | K1; Oct-Dec Malibu segment (first K2 leg); Oct-Dec buybacks; any release of the $6.0M of remaining insurance proceeds as a one-off credit |
| ~May 2027 (UNVERIFIED) | Q1 CY2027 10-Q | Second K2 leg; leverage (K3); Saxdor customer deposits ($40.8M at Sep-26, -17% QoQ) |
| CY2027 (payment date UNVERIFIED) | First Saxdor earnout payment (first conditions met; up to $84.2M in total across 2027-29, per the 10-Q) | Settlement in cash vs shares (K3: ≥1.0M shares) |
| 2027-06-30 | The $70M 2027 Repurchase Program expires (10-Q) | Shares actually repurchased; renewal size |
| ~Aug and ~Nov 2027 (UNVERIFIED) | Q2 and Q3 CY2027 10-Qs | K3 window closes with the Sep-27 quarter; Malibu margin vs 12%; 2027 retail season (SSI) |
| UNVERIFIED | SEC settlement finalized (8-K 2026-11-27); Chubb bad-faith suit (GA Supreme Court denied cert 2026-09-06) | A Chubb recovery is worth ≤ ~$3.8/FD share (~0.19x P0), so it is irrelevant to 5x |
| UNVERIFIED (2027 sessions) | Wake-boat bills: WI SB 1024/1025, CT SB 313, NC SB 587 | Spread of Vermont-style lake restrictions |
| ~Mar 2028 (UNVERIFIED) | CY2027 results and CY2028 outlook | CY27 actuals vs the bull path ($1,080M / $108M); second earnout tranche |

Beyond 24 months: the Term Loan A and revolver both mature on **2031-07-10**, inside the 5-year window (10-Q Note 11).

#### Probability

**P5_touch / P5_terminal / P10_touch:** Bull (`02_dossiers/MBUU_bull.md` s.6, at its stale P0 of $20.19) 4.0% / 3.0% / 0.5%; Red-team (`03_redteam/MBUU_bear.md` s.8) 2.7% / 0.9% / 0.2%; **Reconciled (`07_report/resolve_MBUU.md` s.4) 3.4% / 1.2% / 0.2%**.

**Reconciled adjustment chain:** 5.83% anchor (`base_rates.json`, median of 7 windows for $150M-$5B starts, survivor-biased upward) → x1.3 for the feature cell (11.0% vs 6.76%, haircut because the pre-2016-06 starts had 0 hits) = 7.58% → x0.6 because 5x is above the $93 ATH and needs ~record EBITDA = 4.55% → x0.75 for near-term fundamentals (Malibu -46.5% vs MCFT +40.5%; legacy EBITDA -10.4%; guide superseded) = 3.41% → x0.95 for the shelf, share-settleable earnout and zero buybacks = 3.24% → x1.05 for takeout optionality (limited by TRA acceleration on change of control) = **3.4%**. With the same factors, P5_terminal = 2.60% x1.3 x0.6 x0.75 x0.95, then x0.8 because it is terminal-specific = **1.2%**; P10_touch = 1.03% x1.3 x0.2 x0.75 x0.95 = **0.2%**.

**Consistency checks:** P(Bull) 0.07 x P(touch | Bull) ~0.45, plus a ~0.3% tail, ≈ 3.4%. P5_terminal 1.2% ≤ P(Bull) 7%. P10_touch 0.2% ≤ P5_touch 3.4%, and P5_terminal ≤ P5_touch.
