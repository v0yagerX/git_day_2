# Discovery lens: Power, grid and nuclear bottlenecks

Run date: 2026-12-09. Lens: US-listed small and mid caps ($150M-$5B) that supply the electricity build-out: grid equipment, gas-turbine and engine parts, nuclear fuel cycle, SMR supply chain, utility-scale storage and power quality.
Every figure below comes from a tool call made in this run: SEC EDGAR (XBRL companyfacts, submissions, 10-K/10-Q/8-K text, full-text search), yfinance 1.8, IBKR snapshots, or web search. The source is given next to each figure. Anything not verified is marked UNVERIFIED and left out of the math.

## Bottom line

**No name in this lens comes close to P5_touch > 50%. Zero names meet the CIO bar.** The best five setups have honest P5_touch estimates of 6-10%. That is roughly 1-1.7x the ~6% generic base rate.

The lens is in a sector-wide bust. The AI-power and nuclear trade sold off hard through 2026; late-November coverage blamed "doubts about AI power demand" on top of a broader AI selloff (TIKR, Yahoo/Webull, 2026-11). One-year moves (yfinance fast_info, 2026-12-09): LEU -71%, SMR -84%, OKLO -81%, NNE -79%, XE -74%, FLNC -78%, EOSE -90%, FRMI -86%, BW -36% (-81% from its 52-week high).

Several names now trade **below net cash**: NuScale at 0.72x, Nano Nuclear at 0.76x, and Lightbridge at 0.54x (Lightbridge is under the $150M floor). Their 5x targets also sit at or below where they traded within the last 12 months. That gives them more upside optionality than a typical small cap. It does **not** give them the contracted-revenue or forced-value evidence that a >50% call needs.

### Why >50% is structurally out of reach here (calibration work done in this run)
1. **Conditional base rate.** I recomputed it from `05_calibration/px_monthly.pkl` (7 start dates, 2011-2021, start cap $150M-$5B). Among survivors whose start price was ≥70% below their trailing-12-month high, P(touch 5x within 60 months) = **31-33%** (n=141). Splitting by trailing volatility instead, the >120% vol bucket gives 17% (n=204). The 31% figure is heavily survivor-biased. The universe contains only stocks that still list today at ≥$150M, so crashed names that never recovered (delisted, or now below $150M) are missing. A haircut of about 55% gives a **realistic anchor of ~12-15% for deeply crashed, ~100%-vol names**.
2. **Cross-check with a driftless GBM.** A fairly priced (martingale) stock touches 5x within 5 years with probability ~12% at 70% vol and ~16% at 100% vol. Current 30-day realised vols (IBKR) are 98-135%, but vol mean-reverts.
3. **Doob bound.** P(touch 5x) ≤ E[S_T]/(5·S_0). Getting P5 > 50% needs an expected 5-year multiple above 2.5x, and that is only an upper bound. None of these names has contracted cash flow or asset value that supports an expected multiple near 2.5x.

## Search funnel

| Source | Query | Result |
|---|---|---|
| yfinance `yf.screen`, region us, exch NMS/NYQ/NGM/NCM/ASE, cap $120M-$6B | 18 industries: Electrical Equipment & Parts, Specialty Industrial Machinery, Uranium, Engineering & Construction, Electronic Components, Metal Fabrication, Oil & Gas Equipment (power pivots), Solar, Conglomerates, Pollution Controls, Industrial Distribution, Building Products, A&D, and others | 358 rows. Separate Utilities-sector screen ($150M-$5B): 34 rows |
| yfinance fast_info / info | ~110 named lens tickers (grid, turbine, nuclear, storage, power quality) | price, cap, 52-week range, margins, cash, debt |
| SEC XBRL companyfacts | ~45 names | quarterly revenue, GP, OI, NI, cash, debt, OCF; 3-yr share CAGR from dei cover shares |
| SEC filings text | FLNC 10-K FY26 and Q4 release; BW 10-Q Q3-26 and Q3 release; LEU 10-Q Q3-26, 8-Ks Oct-Dec 2026, 2024 convert 8-K; SMR 10-Q Q3-26; NNE 10-K FY26; LTBR 10-Q and Form 4s; ACCV 10-Q; PSIX 10-Q and 8-Ks | used for the figures below |
| Web search | sector selloff; LEU, BW, PSIX, FLNC drawdown causes; Wolfpack/BW; ACCV IPO; Hallador | causes of the drawdowns |
| IBKR snapshots | FLNC, NNE, BW, SMR, LEU, PSIX, AMSC, LTBR | live price, 52-week stats, 30-day realised vol |

Names checked quantitatively: ~60. Deep dives: FLNC, NNE, BW, SMR, LEU, PSIX, ACCV, LTBR, AMSC, MTRX.

---

## Candidate 1: Fluence Energy (NASDAQ: FLNC), broken storage integrator with a record backlog

| Item | Value | Source / date |
|---|---|---|
| Price | $5.33 (bid 5.32 / ask 5.33). 52-week range $3.41 to $33.51; open 52 weeks ago $22.61; 30-day realised vol 134.5% | IBKR conid 523222620, 2026-12-09 18:32:55 UTC |
| Shares | 143,295,698 Class A + 41,432,781 Class B-1 = 184.73M | 10-K cover, as of 2026-11-20 |
| Market cap (all classes) | **$985M** | computed |
| Revenue FY26 (Sep) | $2,334.1M, **+3.1%** vs $2,262.8M (FY24 $2,698.6M) | Q4 FY26 release (8-K 0001868941-26-000056) |
| Gross margin | **2.8%** FY26; **-5.0%** Q4 (FY25 13.1%, FY24 12.6%), caused by liquidated damages from contract-manufacturer ramp delays and Smartstack cost overruns | same |
| Operating margin | **-12.5%** (GP $65.5M less opex $358.4M) | computed from release income statement |
| Adj. EBITDA | -$202.8M FY26; -$112.0M Q4 | release |
| Backlog / orders | **$8.9B backlog** (vs $5.3B a year ago); FY26 orders $6.2B, of which $3.5B in Q4 | release |
| Cash / debt | Cash $352.8M + restricted $25.7M. $400M 2.25% converts due 2030 (conversion price $21.35, capped call to $28.74). $188.2M LCs; no revolver draw. Liquidity covenant ≥$150M through 2026-12-31, then ≥$100M plus leverage ≤3.5x. Inventory $969M | 10-K FY26 (0001868941-26-000057) |
| 3-yr share CAGR | **+1.3%** (177.89M at 2023-11-20 to 184.73M) | 10-K covers FY23/FY26 |
| Holders | Siemens group 41.4M Class A; AES 41.4M Class B-1 (22.4% economic) | 10-K |

**Catalysts.** FY27 guidance, which management withheld until the February 2027 call. Appointment of a permanent CEO/CFO: Axel Meier is interim CEO (10-K signature, 2026-11-23). Smartstack production normalisation and backlog conversion over FY27-28.

**5x math.** Target $26.65. Fully diluted ~190M shares gives ~$5.06B of equity; the converts convert and the capped call offsets them up to $28.74. Two routes get there:
- (a) Revenue ~$5.5B by FY29-30 (≈24% CAGR, supported by the $8.9B backlog) at a restored ~12.6% GM gives ~$690M GP less ~$360M opex, so ~$330-350M EBITDA. At 14-15x that is about $5B EV. Each input is plausible alone; together they make the bull case.
- (b) A renewed storage mania: at the Jan-2026 peak the market paid ~2.6x sales. 1x sales on $5B revenue is enough.

Caution: even in FY24, with a 12.6% GM on $2.7B revenue, operating income was only ~$27M. Scale is required, not just a margin fix.

**P5_touch_quick adjustment chain**
1. Generic base: ~6%. Crashed, high-vol anchor (see calibration): **13%**.
2. Record $8.9B backlog (9x market cap, ~9x EV) and strategic founders: ×1.15, giving 15%.
3. Execution collapse (negative Q4 GM, interim management, guidance withheld, cash halved, inventory doubled) means dilution risk: ×0.75, giving 11%.
4. 5x needs both scale and a margin recovery, since FY24-level margins barely broke even: ×0.9, giving **~10%**.
Doob check: my expected 5-year multiple is ~1.3-1.6x, so the bound is ~26-32%.
**P5_touch_quick = 0.10.**

**Red flags.** Negative gross margin. LD exposure on further delays. Interim CEO and CFO. Cash burn ~$370M OCF in FY26. Liquidity covenants. Chinese-cell and tariff exposure. Competition from Tesla and Chinese integrators. Related-party revenue (AES/Siemens) of $435M.

---

## Candidate 2: Nano Nuclear Energy (NASDAQ: NNE), microreactor developer trading below net cash

| Item | Value | Source / date |
|---|---|---|
| Price | $7.77. 52-week range $7.16 to $39.87; open 52 weeks ago $35.25; 30-day vol 110.9% | IBKR conid 701518202, 2026-12-09 18:32:50 UTC |
| Shares / cap | 53.98M (cover 2026-11-23); 53.71M at 9/30; **cap $419M** | SEC dei; 10-K FY26 (0001493152-26-054644) |
| Revenue | $1.2M FY26 (Sep); pre-commercial. Op loss -$60.7M | XBRL companyfacts |
| Margins | n/m (operating loss ≈ 50x revenue) | XBRL |
| Cash / debt | Cash $406.6M + short-term investments $156.7M = $563.3M. Total liabilities $13.3M; no debt. **Net cash ≈ $550M = $10.19/share vs $7.77 price (0.76x)** | 10-K FY26; XBRL |
| Burn | OCF -$33.1M, capex $11.7M FY26; interest income $20.0M | 10-K / XBRL |
| 3-yr share CAGR | **+30%/yr** (28.6M in Jun-2024 to 54.0M in Nov-2026, 2.4 years) | SEC dei |

**Catalysts.** The NRC is reviewing the KRONOS MMR construction-permit application at UIUC (submitted 2026-04-02, accepted 2026-05-18; decision date UNVERIFIED). Microreactor and fuel-fabrication milestones. Any renewed nuclear or AI-power sentiment cycle.

**5x math.** Target $38.85, which needs ~$2.1B of market cap (higher if NNE sells stock into a rally). There is no revenue path to $2.1B by 2031: the first KRONOS unit would be a research reactor. 5x is purely a sentiment re-rating. The stock traded at $39.87 within the last 52 weeks, and ran ~10x in the 2024-25 nuclear wave.

**P5_touch_quick adjustment chain**
1. Crashed, ~110%-vol anchor: **13%**.
2. Net cash above market cap, with a ~10-year runway at the current burn, means little forced dilution or ruin: ×1.2, giving 15.6%.
3. Pre-revenue; licensing is slow; 5x relies on a new mania (my estimate: ~35% chance of one within 5 years, and ~35-40% conditional chance that NNE reaches 5x): ×0.7, giving 11%.
4. Habitual equity issuance into rallies raises the per-share bar: ×0.9, giving **~10%**.
**P5_touch_quick = 0.10.** Flag: borderline on the "pre-revenue" exclusion. It is not a shell (it has operating assets, an acquired subsidiary and an NRC docket), but there is no product revenue.

**Red flags.** No product revenue before roughly 2030. Promotional history. 30% share CAGR. Dozens of competing microreactor developers. Management could deploy cash into low-return projects.

---

## Candidate 3: Babcock & Wilcox (NYSE: BW), gas-fired data-center power EPC with a disputed mega-contract

| Item | Value | Source / date |
|---|---|---|
| Price | $4.195. 52-week range $3.07 to $22.02; open 52 weeks ago $5.65; 30-day vol 121.8% | IBKR conid 374627687, 2026-12-09 18:32:42 UTC |
| Shares / cap | 145,446,002 (2026-11-03); **cap $610M**. Customer warrants 10.46M at $4.11 (Applied Digital / Base Electron) | 10-Q Q3-26 (0001630805-26-000082) |
| Revenue | TTM **$985.9M** (Q4-25 $161.0M + 9M-26 $824.9M). Q3 $290.8M, **+109% YoY**; 9M +93% | XBRL; Q3 release |
| Margins | 9M-26 gross margin 16.4%; operating margin 2.9% (Q3 4.7%). Adj. EBITDA Q3 $17.7M | XBRL; release |
| Backlog / targets | **Backlog $2.5B** (RPO), of which $2.4B was booked with Base Electron (4×300 MW gas plants for an AI factory, COD target 2030). Pipeline >$16B. FY26 adj. EBITDA target $80-105M; **FY27 target $125-140M** | 10-Q; 8-K release 0001630805-26-000080 (2026-11-09) |
| Cash / debt | Cash $71.2M. 8.75% senior notes due 2030 $146.6M; other borrowings $55.9M. Pension/OPEB liability $153.0M. 6.5% notes redeemed 8/2026; $38M of buybacks in Q3 | 10-Q; release |
| 3-yr share CAGR | **+17.6%** (89.37M to 145.45M) | SEC dei |

**Catalysts.** Q4-26 results (~2027-03-03 per earnings calendars, UNVERIFIED). Conversion of the 6 GW data-center pipeline into new orders. North Dakota project permitting and milestones. Securities class action (N.D. Ohio) following Wolfpack's 2026-03-12 short report.

**5x math.** Target $20.98 × ~159M diluted shares = $3.33B equity, plus ~$130M net debt and $153M pension, so ~$3.6B EV. That is 26-29x the FY27 EBITDA target, or ~13x a ~$280M EBITDA. Reaching $280M by 2029-30 needs roughly 2-4 more GW of awards at better than cost-plus margins. The stock traded at $18.50 in a May-2026 equity raise and hit $22.02 within the 52-week window, so the market has paid this price before.

**P5_touch_quick adjustment chain**
1. Crashed, ~120%-vol anchor: **13%**.
2. Backlog of 4x market cap, EV/FY27 EBITDA target of only ~6.5x, and buybacks: ×1.1, giving 14%.
3. Most of the backlog sits with one counterparty (Base Electron), which the short report and class actions allege is related to BRC/B. Riley; the project also has financing risk ahead of a 2030 COD: ×0.65, giving 9%.
4. Pension, an 8.75% coupon, a 17.6% share CAGR and past going-concern history: ×0.85, giving **~8%**.
**P5_touch_quick = 0.08.**

**Red flags.** Related-party allegations on the $2.4B contract. Class actions. Warrant liabilities swing GAAP earnings: Q3 net income of $93.9M was mostly non-operating. Thin operating margin. Prior going-concern history.

---

## Candidate 4: NuScale Power (NYSE: SMR), SMR design owner trading below net liquidity

| Item | Value | Source / date |
|---|---|---|
| Price | $3.06. 52-week range $2.97 to $22.285; open 52 weeks ago $20.80; 30-day vol 114.3% | IBKR conid 559289446, 2026-12-09 18:32:35 UTC |
| Shares / cap | 410,541,392 Class A + 19,332,018 Class B = 429.87M; **cap $1,315M** | 10-Q Q3-26 (0001822966-26-000091) |
| Revenue | TTM **$2.7M**; Q3 $0.28M vs $8.24M (**-96.6%**) | XBRL; 10-Q |
| Margins | TTM operating loss **-$259M** | XBRL |
| Cash / debt | Cash $513.4M + short-term investments $420.0M + long-term investments $930.7M = **$1,864M**. Total liabilities $45.6M; no debt. **Net ≈ $1.82B = $4.23/share (0.72x)** | 10-Q |
| Burn | 9M OCF -$401.4M, including a **$259.9M payment to ENTRA1** under the Partnership Milestones Agreement. Raised $984.5M of equity in 9M-26 | 10-Q |
| 3-yr share CAGR | **+23.0%** (230.97M at 2023-09-30 to 429.87M) | 10-Q Q3-23 and Q3-26 |

**Catalysts.** A binding PPA between ENTRA1 and TVA (the 6 GW agreement is non-binding and "contingent on one or more PPAs"); a first firm plant order; NRC and module-manufacturing milestones. No dates are committed.

**5x math.** Target $15.30 × 430M = $6.6B of equity with zero revenue. That needs a firm multi-plant order book (each 6-module plant is roughly a $1B+ equipment opportunity for NuScale, UNVERIFIED) plus a sentiment re-rating. The stock was above that cap within the last 52 weeks ($22.29 on fewer shares).

**P5_touch_quick adjustment chain**
1. Crashed anchor: **13%**.
2. Net liquidity above market cap: ×1.1, giving 14%.
3. The ENTRA1 cash drain and a 23% share CAGR mean liquidity could roughly halve within 2-3 years; revenue is ~0: ×0.6, giving 8.6%.
4. TVA/ENTRA1 is still non-binding: ×0.8, giving **~7%**.
**P5_touch_quick = 0.07.**

**Red flags.** Payments to a third-party developer (ENTRA1) whose economics and obligations are opaque. Serial dilution. Revenue collapse. No firm order since CFPP was cancelled (2023).

---

## Candidate 5: Centrus Energy (NYSE: LEU), the only US-owned enricher, at a small EV but with a far 5x bar

| Item | Value | Source / date |
|---|---|---|
| Price | $77.51. 52-week range $71.39 to $345.30; open 52 weeks ago $264.00; 30-day vol 101.1% | IBKR conid 168391375, 2026-12-09 18:31:13 UTC |
| Shares / cap | 19,899,250 Class A + 719,200 Class B (2026-11-01) + 2,005,513 pre-funded warrants = 22.62M; **cap $1.60B (ex pre-funded) / $1.75B (incl.)** | 10-Q Q3-26 (0001628280-26-070557) |
| Revenue | TTM **$454.5M**; 9M-26 +1.9%; **Q3 $55.5M, -25.9% YoY** | XBRL |
| Margins | TTM gross margin 23.3%; TTM operating margin **-1.3%** (Q3 operating loss -$29.7M) | XBRL |
| Cash / debt | Cash **$2,236.1M**. Converts: $402.5M 2.25% due 2030 (conversion $97.50), $805M 0% due 2032 (conversion $229.62). Net cash ≈ **$1.03B** before ~$95M cash for Westerman (closed 2026-10-16). Common warrants 6.99M at ≥$226.86 (Sep-2026 $500M raise) | 10-Q; 8-K 2024-11-05; 8-K 2025 pricing release |
| Backlog | $6.2B of LEU and HALEU sales ("partially contingent"). $900M DOE HALEU task order (2026-01-05); not selected for LEU task order | 10-Q |
| 3-yr share CAGR | **+9.9%** outstanding; +13.4% including pre-funded warrants (15.53M in Nov-2023 to 20.62M / 22.62M) | 10-Q covers |

**Catalysts.** DOE extension of the Piketon lease, targeted "before December 31, 2026" (the lease expires 2027-10-01). Investor Day on 2026-12-07: FY26 revenue guidance raised 10% and a target of 96 cascades by 2033. Oklo HALEU purchase contracts with prepayments, deliveries from 2029 (8-K 2026-11-12). First centrifuge milestone (8-K 2026-10-29). TENEX export licence runs through 2027-12-31.

**5x math.** Target $387.55. At that price both converts and the warrants are in the money: ~22.62M + 7.63M (converts) + 6.99M (warrants) + ~0.7M (Westerman/SARs, UNVERIFIED) ≈ 38M shares, so ~$14.7B of equity and ~$12-13B EV after warrant cash. That needs ~$600M+ of EBITDA by 2030-31 at 20x, or a mania multiple. The target is 12% above the stock's all-time 52-week high, which it set on fewer shares. The current EV of ~$0.7B looks cheap, but a 5x requires a far larger business than exists today.

**P5_touch_quick adjustment chain**
1. Crashed anchor: **13%**.
2. Strategic monopoly position, $6.2B backlog, HALEU award and $1B net cash: ×1.2, giving 15.6%.
3. The 5x target needs ~2x the peak market cap, with ~15M shares of embedded dilution: ×0.4, giving 6.2%.
4. Capex execution on a multi-billion buildout, lease-extension risk, falling Q3 revenue: ×0.9, giving **~6%**.
**P5_touch_quick = 0.06.**

**Red flags.** Q3 gross loss. Capex step-up (9M capex $226M). Contingent backlog. DOE dependence. Converts and warrants cap the upside per share.

---

## Rejected or not returned (one line each)

| Ticker | Reason |
|---|---|
| PSIX | Cap $832M (23.07M sh × $36.07 IBKR). TTM revenue $674M, Q3 flat YoY; TTM operating income $100M; ~7x Q3-annualised NI. But 5x ($180) is 1.7x the 52-week high ($106.50). Weichai-controlled; CFO resigned Nov-2026 and two Weichai directors are leaving; class action. P5 ≈ 5% (base rate) |
| AMSC | Cap $1.21B; TTM revenue $349M (Q3 +43% YoY); TTM operating income $18M (5%). 5x = $125 vs 52-week high $60.18; needs ~3x revenue at 15% OM. P5 ~4% |
| ACCV | Accelevation: IPO 2026-10-01 at $18, now $11.10. 225.0M shares (A+B) gives $2.50B; term debt $665M; backlog $1.68B; Q3 revenue +65.9%, adj. EBITDA margin 18.7%. 5x needs $12.5B. P5 ~4% |
| LTBR | **Below the $150M floor** (cap $125.6M). Notable: trades at **0.54x net cash** ($6.01/sh vs $3.24; burn ~$18M/yr; liabilities $3.8M). 5x ($16.20) is below the 52-week high ($18.91). No forcing event, no insider buying (only tax-withholding Form 4s). Would rank near the top on P5 (~9%) if size were waived |
| OKLO | Cap $3.83B, pre-revenue; 5x needs ~$19B. P5 ~5% |
| XE (X-Energy) | Cap $3.10B; 9M revenue $164M, operating loss -$280M; 5x needs $15.5B. P5 ~4% |
| EOSE | Cap $542M; debt $687M vs cash $271M; GM -72%; FCF -$371M; share CAGR 32%. Survival risk dominates |
| FRMI (Fermi) | Pre-revenue power campus; debt $1.02B (yfinance); 5x ≈ $7B. P5 below base |
| IMSR | Cap $288M ≈ cash + STI $276M; pre-revenue; burn rising. P5 ~6% |
| FCEL | Cap $712M vs cash $658M; revenue -29%, GM -32%; repeated reverse-split history. P5 ~4% |
| MTRX | Cap $223M, EV ~$40M (cash $182M, no debt); TTM revenue $881M but first positive operating quarter only in Q3 ($4.5M). 5x ($39.65) is above its 2014 peak. P5 ~4% |
| HNRG | Coal-plant owner (Merom); debt rose from $43M to $526M (9/26); operating losses in 2026; 225 MW capacity deal pending IURC. P5 ~4% |
| ASPI | Cap $442M; share CAGR 46.8%; OM -351%. P5 ~5% |
| UUUU / UEC / DNN | Miners (upstream of the lens), $1.5-3.0B; 5x needs $7.5-15B. P5 ~4% |
| NWCL / FISN / GFUZ / NKLR | Pre-revenue reactor or fusion developers ($126-713M; NKLR below floor). P5 ≤ base |
| AGX, MYRG, CECO, AZZ, ENS, MIR | $3.2-4.9B quality compounders; 5x needs $16-24B. P5 ≤ 3% |
| GHM, PLPC, WLDN, LMB, ESOA, ULBI, KE | Profitable, low-teens to mid-20s growth, moderate vol. P5 ≤ 3-4% |
| POWL ($6.03B), VICR ($6.19B), IESC ($7.35B), SEI (~$6.7B), BE ($57B) | Above the $5B lens cap |
| ATKR / THR | ATKR's last trade was 2026-10-16 ($94.96, yfinance history), so apparently delisted after acquisition; THR returns no price data |
| HMDPF (Hammond Power) | OTC Pink, so excluded |
| FOIL | China-domiciled, so excluded |
| FRVO (Fervo) | $3.7B pre-revenue geothermal; 5x needs $18.5B |

## Sources
- SEC EDGAR: FLNC 10-K 0001868941-26-000057 and 8-K 0001868941-26-000056; BW 10-Q 0001630805-26-000082 and 8-K 0001630805-26-000080; LEU 10-Q 0001628280-26-070557, 8-K 0001628280-26-077542 (Investor Day), 8-K 0001628280-26-073175 (Oklo HALEU), 8-K 0001065059-24-000096 (2030 converts); SMR 10-Q 0001822966-26-000091 and 0001822966-23-000260; NNE 10-K 0001493152-26-054644; LTBR 10-Q 0001477932-26-006666; ACCV 10-Q 0001628280-26-073820; PSIX 10-Q 0001628280-26-071065 and 8-Ks Nov-Dec 2026; XBRL companyfacts for all deep-dive names.
- IBKR snapshots, 2026-12-09 18:18-18:33 UTC.
- yfinance 1.8 screens, fast_info, info and monthly history, 2026-12-09.
- Web: tikr.com (Oklo/NuScale AI selloff, 2026-11); 247wallst/earningswhispers (Fluence Q4 FY26); fool.com/nasdaq (LEU and PSIX drawdowns); investmentnews.com, newsquawk, hudson-labs (Wolfpack vs BW); renaissancecapital.com (ACCV IPO); insideindianabusiness / stocktwits (Hallador); sec.gov 2025 LEU convert pricing release (2032 conversion $229.62).
