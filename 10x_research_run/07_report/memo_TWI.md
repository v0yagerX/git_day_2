### 5. TWI - Titan International, Inc. (research memo: Kill, not on the watchlist; does not meet the >50% bar)

**This is a research memo (Kill; not on the watchlist), not a buy recommendation.** The final verdict is **Kill** for the 5-10x mandate. The reconciled P5_touch is **3.1%** against the >50% CIO bar, a miss of ~16x. The reconciled base case is **1.30x P0** at Year 5, with a range of 0.96-1.63x (`07_report/resolve_TWI.md`). The bull (4.0%) and the red-team (2.8%) had already answered "no", and the reconciliation judged that TWI does not merit a watchlist slot under this mandate. It ranks #5 of 12 because the other names are weaker, not because 5x is within reach.

**Reference price and scale.**
- **P0 = $4.54**: IBKR `get_price_snapshot`, conid 13073 (SMART, REALTIME), last-trade ts 1796849996 = 2026-12-09 20:59:56 UTC. I re-queried IBKR for this memo and got the same print and the same wide after-hours quote ($4.09/$4.70) as resolve. Same call, misc_statistics: 13w high $7.92, 52w high $11.68, 52w low $4.10, open 52 weeks ago $8.27. yfinance cross-check $4.55 (resolve).
- **5x = $22.70; 10x = $45.40**, i.e. $1.50B / $3.00B of equity on 65.97M fully diluted shares (TSM: 64,606,569 cover + 1,032,955 RSUs + 332,370 rabbi-trust; no converts, warrants, preferred or ATM). Fully diluted market cap today: $299.5M (resolve).
- **Scale (continuing ops; ITM sale pending):** 9M-26 sales $1,096.6M and adj. EBITDA $63.2M (5.76%), or $54.4M (4.96%) excluding $8.8M of IEEPA tariff refunds booked in COGS. Continuing net debt $393.4M at 2026-09-30; resolved pro-forma net debt at the Jan-2027 ITM close **$185M** (range $175-195M) (resolve rulings 1-2, from the 10-Q Q3-26 and Ex-99.1).

#### Core variant perception

**What the market may be underestimating** (`02_dossiers/TWI_bull.md` s.3, s.7). TWI is a trough-cycle maker of off-highway wheels and tires, priced at ~0.33x pro-forma EV/sales against 0.45-0.63x over 2021-25. Ag sales fell $239.6M from 2023 to 2025 at a ~29% decremental gross margin, so a return to 2023 Ag levels would add ~$80-85M of gross profit and more than double FY26E continuing adj. EBITDA (~$56M); the red-team treats this as an upper bound because 2023 Ag included some ITM. The ITM sale (expected early Jan-2027) cuts net debt by more than half ahead of the 2028 maturity, and Deere guides FY27 US/Canada large ag +5-15% (secondary sources, UNVERIFIED). The reconciliation upheld one bull point (resolve ruling 6): the perimeter TWI keeps did ~$2.0B of revenue in 2023 (10-K FY25 Carlstar pro forma), so the business is not as shrunken as the red-team said.

**Reconciled verdict: the view holds only as a ~1.3x recovery, not a 5x.** The bear won rulings 1, 2, 4 and 5, the bull won 6, and 3 and 7 were split (resolve s.1). Deleveraging is smaller than claimed: the bull double-counted the $11M pre-close ITM dividend and ignored Q4-26 burn, so net debt at close is $185M, not $154M. The run-rate is flattered by one-off refunds: FY26E continuing adj. EBITDA is ~$53-60M (~$44-51M ex-refunds), and the derived Q4-26 continuing guide is -$10M to -$3M. History does not support high margins or strong cash flow: the 2010-25 median consolidated EBITDA margin is 5.66%, above 10% in only 4 of 16 years even with the higher-margin ITM inside, and cumulative FCF was 1.37% of revenue. Nor is it cheap on trough earnings: pro-forma EV of ~$492M is ~8.8x FY26E continuing adj. EBITDA (~10.5x ex-refunds). Revenue capacity exists; the binding constraints are an 11-12% peak margin reached only with ITM inside, and a market that has never paid more than 6.6x on TWI's peak EBITDA. The bull concedes its own ~$8-11 base "is not really a variant view": it sits beside the $9.25 mean sell-side target (yfinance, via the bull dossier).

#### Verified 5x/10x math bridge

**Common inputs** (resolve s.3 and its model, `07_report/models/TWI/model.py`): continuing ops; start 65.97M FD shares and $185M net debt; D&A $54M; net interest ~$26M (2027 refi at ~9%, coupon UNVERIFIED); cash tax $13-15M; capex 2.8% of sales; working capital 12% of incremental sales; ~$5M/yr cash restructuring; Rodaros $15M in FY29; NCI $7.2M; no dividend. Y3 = FY2029, Y5 = FY2031. Weights Bear 0.40 / Base 0.55 / Bull 0.05.

| Row ($M except per share) | Bear Y3 | Bear Y5 | Base Y3 | **Base Y5** | Bull Y3 | Bull Y5 | Source |
|---|---|---|---|---|---|---|---|
| Revenue | 1,450 | 1,460 | 1,580 | **1,650** | 1,950 | 2,000 (FY30 peak 2,050) | resolve s.3 paths |
| Adj. EBITDA margin / EBITDA | 5.0% / 72.5 | 5.0% / 73.0 | 6.0% / 94.8 | **6.5% / 107.2** | 10.5% / 204.8 | 10.5% / 210.0 (FY30 11.5% / 235.8) | resolve s.3, note 2 |
| Net income pre one-offs / FCF | -23.5 / -33.7 | -23.0 / -14.9 | 0.8 / -16.6 | **12.2 / 11.4** | 98.8 / 54.2 | 99.0 / 98.0 | resolve s.3 table + model |
| Diluted shares (dilution) | 70.01M (2.0%/yr) | 72.84M (2.0%/yr) | 68.98M (1.5%/yr) | **71.07M (1.5%/yr)** | 66.96M (0.5%/yr) | 67.64M (0.5%/yr) | resolve note 4 + model |
| Exit EV/EBITDA → EV | 6.0x → 435 | 6.0x → 438 | 6.0x → 569 | **6.0x → 644** | 6.0x → 1,229 | 6.0x → 1,260 | resolve note 5 |
| Net debt (net cash negative) | 274 | 305 | 238 | **218** | 109 | -91 | resolve s.3 + model |
| Implied price / **multiple of P0** | $2.19 / **0.48x** | $1.73 / **0.38x** | $4.69 / **1.03x** | **$5.89 / 1.30x** | $16.62 / **3.66x** | $19.87 / **4.38x** | resolve s.3 + model |

- **Where the cells come from.** Every Y5 cell is from resolve s.3 (base table and Bear/Bull scenario rows), and the resolve model reproduces each (1.30x, 0.38x, 4.38x). Y3 cells are my re-run of the unchanged model on 2026-12-09, at the same scenario multiple; they are not in the source files. Equity = EV - net debt - $7.2M NCI.
- **Weighting and earlier stages.** Probability-weighted Y5 is **~1.09x** (resolve), just below the outside-view median terminal multiple of ~1.1-1.8x. The bull's Base Y5 was 2.35x at its $4.525 P0, on an 8.0% margin and $71M net debt (`TWI_bull.md` s.5); the red-team's corrected Base was 1.21x (`TWI_bear.md` s.5).
- **Resolved-base sensitivities** (resolve s.3): 7.0x exit 1.63x; 5.0x exit (TWI's peak-year multiple) 0.96x; 7.0% margin 1.50x; the bull's full operating inputs with resolved net debt and dilution 2.13x.

**What must be true for 5x ($22.70; ~$1.50B equity, 13% above the $1.32B all-time-peak cap of May-2011):** ~$217-269M of continuing EBITDA at 6.2-7.0x with $0-150M net debt (resolve note 5). That is the 2022 all-in record of $248.5M, which included ITM, earned without ITM on ~$2.0-2.1B of revenue at an 11-12% margin continuing ops have never shown. Even the resolved bull's FY30 peak ($235.8M EBITDA, ~$7M net debt) needs **≥6.54x** to touch $22.70 (my model run; 4.74x at 6.2x, 5.35x at 7.0x), versus the 6.2x TWI was paid at its 2022 high and 5.0x at that year-end.

**What must be true for 10x ($45.40; ~$3.0B equity, 2.3x the all-time-peak cap):** ~$440-495M of continuing EBITDA at 7.0-6.2x (about 1.8-2.0x the all-in record), or 13.0x on the bull's FY30 peak (my model run). No reconciled scenario comes near it, and both analysts call it not credible.

#### Key bear counterarguments

1. **5x needs a market cap TWI has never had, after selling its best unit.** $1.50B is above the $1.32B (2011) and $1.24B (2022) peaks, both earned with a larger portfolio. ITM earned 8.8% adj. EBITDA margin in 9M-26 against 5.8% for what Titan keeps, and is being sold at ~5.2-5.8x EBITDA, at a $38.5M loss, to a buyer linked to director Richard Cashin via One Equity Partners (10-Q Note 2; `TWI_bear.md` s.1g).
2. **Earnings are thin and partly one-off, and TWI is the high-cost producer.** 9M-26 continuing adj. EBITDA ex-refunds is 4.96%; Q3-26 Ag gross margin fell to 7.6% from 13.2%; "one-off" charges recur every down-cycle (~$8M/yr averaged over 2012-26). TWI's 12.7% gross margin is below the 13.3-16.9% *operating* margins of BKT, Yokohama and Bridgestone (`TWI_bear.md` s.1a-b, s.3; yfinance).
3. **Cash does not convert, and leverage is rising organically.** Continuing net debt rose $29.8M YoY to $393.4M; FY25 FCF was -$24.6M on $87.9M of EBITDA; cash taxes ran ~$20M/yr in loss years; $155.3M of the $172.8M cash is held abroad. The resolved model has cumulative FY27-31 FCF of **-$33M** and FY31 net debt still at $218M (resolve note 4).
4. **Refinancing and dilution.** The $400M 7.00% notes mature 2028-04-30 and the revolver springs ~91 days earlier. Gross leverage is ~5.9x FY26E continuing EBITDA even after the ITM close (`TWI_bull.md`; the bear puts it at 5.5-8.5x at the trough, `TWI_bear.md` s.2), so the 2027 refi likely costs more (coupon UNVERIFIED). Stock comp of ~$5.75M/yr is ~1.9-2.0%/yr of shares at P0; Carlstar was paid with $168.7M of stock; AIP holds 8.88M registered shares (~13.75%) after selling 3.04M at $8.95 in Mar-2026 (`TWI_bear.md` s.2). The steelman I accept: the notes were at 99.8% of par at 2026-09-30, so default is a tail, not the base case.
5. **Capital allocation and governance.** In 2024 TWI bought 8.005M shares at $7.20 ($57.6M) from director Mark Rachesky's MHR Funds, $45M of it on the revolver. The CEO got a $2.3M deferred-comp rabbi trust after the Oct-2026 guidance cut. No insider has bought in the open market since Aug-2025 (`TWI_bear.md` s.1g, s.2b).

**Does the upside justify the risk?**
- **At the CIO bar, no.** P5_touch is 3.1% against >50%, and even the risk-neutral Doob ceiling for any stock (25.4%) is half the bar. The only route is the 5% bull scenario, paid ≥6.5x at its peak.
- **At a 2x bar ($9.08), still only ~1-in-3.** A touch is plausible: $9.08 is below the 52-week high of $11.68 (2.57x) and near the $9.25 consensus target, and TWI was paid 12.4-14.3x EV/EBITDA at the 2024-25 year highs on trough EBITDA (resolve note 5). But the fundamentals don't get there. The resolved base reaches only 1.30x by Y5; 2x at Y5 needs a FY31 margin of ~8.1-8.5% on $1.65B (~$134-140M EBITDA) at 6.0x, roughly the bull base (8.0% on $1.70B gives 2.13x in the resolve sensitivity table) that the reconciliation rejected, or ~8.1x on the base's $107M.
- **The empirical 2x cell is survivor-biased.** $150M-$1B starts in a 60-80% drawdown touched 2x within 60 months 70.2% of the time (n=1,862). But the 221 starts up to 2015-06, whose windows ended before the 2020-21 stimulus rally, managed only **38.0% touch / 19.0% terminal** (`05_calibration/cond_obs.pkl`, my query). My uncalibrated scenario estimates: P(touch 2x) ≈ 0.05 x ~1.0 + 0.55 x ~0.45 + 0.40 x ~0.10 ≈ **34%**; P(terminal ≥2x) ≈ 0.05 + 0.55 x ~0.2 + 0.40 x ~0.02 ≈ **17%**. With a ~1.09x probability-weighted Y5, this is at most a trading idea, not an asymmetric holding.

#### Three falsifiable kill criteria

These are the red-team's three criteria, endorsed in resolve s.5, with one timing fix. The red-team tested net debt at 2027-03-31, which would likely trip on Q1 seasonality alone (continuing Q1 OCF was -$32.5M in Q1-25 and -$40.5M in Q1-26; `TWI_bull.md` s.2), so I moved it to the Sep-27 quarter. Any one trip removes TWI from the watchlist. The resolved base would itself likely trip K2 (FY27 EBITDA $65.2M) and K1 (FY27-end net debt $210M, my model run): only the bull path survives.

| # | KPI (filing) | Kill threshold | Window |
|---|---|---|---|
| K1 Deleveraging | ITM closing 8-K; Q1-27 10-Q cash-flow statement; Ex-99.1 net debt table | ITM sale not closed by 2027-03-31, **or** cash received at close < $200M (resolve expects ≤$234M), **or** company-defined continuing net debt > $200M at 2027-09-30 | Through Q3-27 results (~late Oct 2027, UNVERIFIED) |
| K2 Earnings recovery | Ex-99.1 adj. EBITDA reconciliation less 10-Q Note 1 tariff refunds; FY27 outlook; segment note | H1-27 continuing adj. EBITDA ex-refunds < $42M (H1-26 comparable $41.5M), **or** a FY27 continuing adj. EBITDA guide midpoint < $75M (if issued), **or** Ag gross margin < 10% in both Q1-27 and Q2-27 (9M-26 10.3%; Q3-26 7.6%) | FY27 outlook (~late Feb 2027) to the Q2-27 10-Q (~early Aug 2027) |
| K3 Refinancing | 8-K; 10-Q debt note; going-concern disclosures | By the Q2-27 10-Q, any one of: the $400M 7.00% notes due 2028-04-30 are not refinanced or extended; they are refinanced at a cash coupon ≥ 9.5%; the deal includes any equity-linked component (convertible, warrants, or an equity raise > 5% of shares); substantial-doubt or going-concern language appears | By ~Aug 2027 |

#### Catalyst calendar

| Date | Event | KPI to watch |
|---|---|---|
| Early Jan 2027 (company target, subject to regulatory approvals; day UNVERIFIED) | ITM sale closes (8-K) | Cash received vs ≤$234M; pro-forma net debt vs the resolved $185M (K1) |
| ~Late Feb 2027 (UNVERIFIED; the FY25 10-K was filed 2026-02-26) | Q4-26 results and 10-K; first continuing FY27 outlook; updated mid-cycle EBITDA framework (the old $250M included ITM) | Q4-26 continuing adj. EBITDA vs the derived -$10M to -$3M; FY27 guide vs $75M (K2); new mid-cycle target vs the $217-269M that 5x needs |
| ~Late Apr 2027 (UNVERIFIED) | Q1-27 10-Q | First post-close balance sheet and ITM proceeds (K1); Ag gross margin (K2) |
| During 2027, before ~2028-01-30 (date UNVERIFIED) | Refinancing of the $400M 7.00% 2028 notes | Coupon vs 9.5%; any equity component (K3) |
| ~Early Aug 2027 (UNVERIFIED) | Q2-27 10-Q | H1-27 ex-refund adj. EBITDA vs $42M; Ag gross margin (K2); K3 deadline |
| ~Late Oct 2027 (UNVERIFIED) | Q3-27 10-Q | Continuing net debt vs $200M (K1) |
| Quarterly (dates UNVERIFIED) | Deere, CNH and AGCO results | NA large-ag builds vs Deere's FY27 +5-15% (secondary, UNVERIFIED); Brazil and Europe |
| ~2028-01-30 / 2028-04-30 | Revolver springing maturity / notes maturity (10-Q Note 9) | Matters only if K3 is unresolved |
| 2028-11-16 | USW contract at the Bryan, Freeport and Des Moines plants expires (10-K, via the bull dossier) | Labour cost and strike risk |

Beyond 24 months (10-K FY25): the Goodyear farm/ATV licence expires at the end of 2029 with annual renewal options, and the Rodaros 80% buy-in ($10-20M) falls due in 2029.

#### Probability

**P5_touch / P5_terminal / P10_touch:** Bull (`02_dossiers/TWI_bull.md` s.6, at its P0 of $4.525) 4.0% / 2.0% / 0.4%; Red-team (`03_redteam/TWI_bear.md` s.8) 2.8% / 0.9% / 0.2%; **Reconciled (`07_report/resolve_TWI.md` s.4) 3.1% / 0.9% / 0.2%**.

**Reconciled adjustment chain** (resolve s.4; anchors from `05_calibration/base_rates.json`, survivor-biased upward). The task's typical anchor is ~6% for $150M-$5B starts (range 2.8-7.9%); resolve uses TWI's narrower $150M-$1B sub-bucket mean of 8.4%. **P5_touch:** 8.4% → x0.70 survivorship = 5.9% → x1.4 verified cyclical trough (-68% vs the 36-month high; own-history touch 17.9% in that drawdown bucket, from 3 episodes) = 8.2% → x0.45 structural ceiling (5x is above every prior market-cap peak and needs $217-269M of peak EBITDA at 6.2-7.0x) = 3.7% → x0.85 near-term negatives (negative Q4 guide; net debt +$29.8M YoY; one-off refunds; FY27 consensus EPS cut to -$0.135 from +$0.29 in 30 days) = **3.1%**. **P5_terminal:** 4.5% x0.70 x1.1 x0.45 x0.85, then x0.7 for the fixed date because TWI peaks mean-revert (-66% from the 2022 high to the 2024 close) = **0.9%**. **P10_touch:** 2.0% x0.70 x1.4 x0.1 x0.85 = **0.2%**.

**Consistency checks:** P(Bull) 0.05 x P(touch | Bull) ~0.50 = 2.5%, plus ~0.6% for paths outside the modelled bull, ≈ 3.1%. P5_terminal 0.9% ≤ P(Bull) 5% (~18% of bull paths, since the resolved bull ends FY31 at 4.38x). P10_touch ≤ P5_touch and P5_terminal ≤ P5_touch. Takeover at ≥5x is ~0: there is no bid, and trough take-outs carry 30-60% premia.
