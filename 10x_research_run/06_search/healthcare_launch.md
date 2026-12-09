# Discovery lens: Healthcare commercial launches ($150M-$5B, approved product in launch years 1-3, or medtech reimbursement inflection)

Run date: 2026-12-09. Lens: healthcare_launch. Universe: NYSE / Nasdaq / NYSE American healthcare names, market cap $150M-$5B.
Every figure below comes from a tool call made in this run: SEC EDGAR (XBRL companyfacts, submissions, 8-K Ex-99.1 releases, 10-K/10-Q text), yfinance 1.8, the IBKR snapshot, or web search. The source sits next to each figure. Anything not verified is marked UNVERIFIED and left out of the math.
Excluded by instruction and not re-examined: PHAT, LEGN, CRMD, BCRX, STAA and the rest of the "already examined" list.

## Bottom line

**No healthcare launch name gets anywhere near P5_touch > 50%. The best honest estimate in this lens is about 12% (URGN).** Five names clear the lens filters and come out at or slightly above the healthcare base rate. None comes close to the CIO's bar.

| Rank | Ticker | Price (IBKR, 2026-12-09 ~18:56 UTC) | Mkt cap | P5_touch (honest) | One-line thesis |
|---|---|---|---|---|---|
| 1 | **URGN** (UroGen Pharma) | $28.78 | $1.41B | **~12%** | ZUSDURI (recurrent LG-IR-NMIBC) at $68.0M in Q3-26, +35% QoQ, against a company-claimed TAM above $5B. Company op income turned positive in Q3. UGN-103 PDUFA 2027-06-14. The stock is 43% below its 52-week high. |
| 2 | **PGEN** (Precigen) | $4.69 | $1.68B (basic) / ~$1.98B (diluted) | **~9%** | PAPZIMEOS (adult RRP) at $72.9M in Q3-26, +37% QoQ, with a 52% Q3 operating margin. A rival (INOVIO's VOCERYQ) won accelerated approval on 2026-10-30 and the stock fell 26%. |
| 3 | **SNDX** (Syndax) | $9.44 | $0.85B | **~8%** | Two launched drugs at a $333M annualised Q3 revenue run-rate, EV/S about 2.7x. The upside depends on frontline AML Phase 3 wins, with readout dates not disclosed. Still losing about $42M a quarter at the operating line. |
| 4 | **ABEO** (Abeona) | $2.52 | ~$0.18B (pro forma) | **~7%** | EV about $22M against $13.5M quarterly ZEVASKYN revenue. A deep-value option on a slow gene-therapy launch plus a newly acquired EoE Phase 3 asset. |
| 5 | **DCTH** (Delcath) | $20.27 | $0.71B | **~6%** | HEPZATO at a $140M Q3 run-rate, 89% GM, profitable, $104M cash and no debt. But a 5x needs an EV of about $4B, versus the company's own mUM TAM of about $600M a year. |

Why >50% is structurally out of reach in this lens:
1. **Price process.** If a stock is fairly priced (a martingale), the chance it ever touches 5x is at most 20% (Doob's maximal inequality). Getting above 50% needs a mispricing so large that the expected 5-year multiple is above 2.5x. Every launch name here trades on visible, sell-side-covered quarterly scripts. A launch that is clearly working is priced (ETON +282% and RCEL +430% off their 52-week lows; XERS, AXGN and LQDA near highs). A cheap launch is cheap for a visible reason: a competitor approval (PGEN), a failed expansion trial (GERN, and SNDX with axatilimab in IPF), a guidance cut (ARDX), slow uptake (ABEO, ZVRA, SPRY), or burn (SENS, VERA, AUTL).
2. **The required end-states are large.** Even the cheapest well-run launch (PGEN at about 11x annualised Q3 EBIT) needs $1.2B+ of revenue from a rare disease to reach a 5x. Single-product rare and orphan launches rarely get there inside 5 years.

## Outside-view calibration added in this run (healthcare-specific)

From `05_calibration/px_monthly.pkl` plus sectors from `01_screen/data/universe_raw.csv`. Pooled over 7 start dates (2011-12 to 2021-06). Start cap $150M-$5B. Survivors only, so biased upward.

| Subset | n | touch >= 5x within 60m | touch >= 10x |
|---|---|---|---|
| all sectors | 9,898 | 5.9% | 1.3% |
| Healthcare | 1,012 | 12.9% | 3.8% |
| Healthcare, trailing monthly vol 60-120% | 362 | 16.9% | 5.2% |
| Healthcare, vol >= 60% AND price <= 60% of 12-month high | 158 | 22.2% | 9.5% |
| Healthcare, vol >= 60% AND price > 80% of 12-month high | 157 | 15.3% | 4.5% |

**Haircut.** Survivorship bias is worst in healthcare, because failed biotechs and medtechs delist and drop out of this sample. I halve these rates. That gives working priors of about **6.5% (healthcare overall)**, **about 11% (high-vol plus deep drawdown: URGN, PGEN, SNDX, ABEO)** and **about 7.5% (high-vol near highs: DCTH)**. Each candidate's adjustment chain starts from these priors.

## Search funnel

| Source | Query | Result |
|---|---|---|
| yfinance screener (region us; NMS/NYQ/NGM/NCM/ASE; sector Healthcare; cap $130M-$5.5B) | all | 469 names |
| same, plus TTM revenue > $15M AND (quarterly revenue growth > 30% OR TTM revenue growth > 30%) | growth | 109 names |
| Idea list from general knowledge (about 150 tickers: 2024-26 drug launches, medtech coverage/CPT/NTAP stories) | enriched via `Ticker.info` | 237 names enriched. 167 within $120M-$6B with revenue >= $10M |
| SEC XBRL companyfacts (duration-aware quarterly revenue, op income, COGS, cash, debt, dei shares) | about 35 names | quarterly ramps, TTM, 3-year share CAGR |
| SEC 8-K Ex-99.1 (Q3-26 releases) and 10-K/10-Q text | about 20 names | launch metrics, guidance, TAM claims, debt terms |
| Web search | why each cheap launch is cheap | PGEN (VOCERYQ approval), URGN (Q3 miss vs Street), SNDX (axatilimab IPF fail), ARDX (guidance cut, XPHOZAH Medicare loss) |

Names checked against the lens (about 45): URGN, PGEN, SNDX, DCTH, ABEO, ZVRA, ETON, NUVB, VSTM, IOVA, MESO, TARS, ARQT, XERS, SPRY, ACOG, SENS, PROF, FENC, GERN, CARL, KMTS, CBLL, BBNX, MOBI, VVVV, RCEL, ARDX, AGIO, KURA, OMER, AUTL, VERA, LQDA, KALV, FRNM, HROW, AXGN, INSP, NVCR, SGHT, ESTA, TNXP, LENZ, MIST, CVRX, NYXH, AQST.

---

## Candidate 1: UroGen Pharma (NASDAQ: URGN). Non-surgical bladder-cancer launch with a stated TAM above $5B

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | $28.78 last (bid 28.88 / ask 28.96). yfinance close $28.70 | IBKR conid 274950744, ts 2026-12-09 18:28:31 UTC; yfinance 2026-12-09 |
| 52w range / vol | $16.50 to $50.81. 30-day historical vol 99% | IBKR misc_statistics / historical_vol |
| Shares | 49.05M (cover, 2026-10-28). Q3 basic weighted 50.56M | 10-Q filed 2026-11-04 (dei / XBRL) |
| Market cap | **$1.41B** (49.05M x $28.78) | computed |
| 3-mo ADV | $40.0M | yfinance history |
| TTM revenue | **$250.3M**, +159% YoY (prior TTM $96.5M) | XBRL companyfacts (FY25 10-K; 2026 10-Qs) |
| Quarterly ramp (total) | Q1-26 $51.0M, Q2 $72.5M, Q3 $89.0M (+224% YoY) | XBRL |
| ZUSDURI | Q2-26 $50.4M (+73% QoQ). Q3-26 $68.0M (+35% QoQ). 662 prescribers, 331 repeat. JELMYTO Q3 $21.0M (down from $25.7M) | 8-K Ex-99.1 2026-08-05 and 2026-11-04 |
| Gross margin | 91.4% TTM; 91.6% Q3 | XBRL (revenue less cost of revenue) |
| Op margin | -12.4% TTM; **+9.4% Q3-26** (op income +$8.3M) | XBRL |
| Cash / debt | $91.9M cash + ST investments; $200.0M long-term debt. **Net debt ~$108M** | XBRL 2026-09-30 |
| EV | ~$1.52B, or 4.3x annualised Q3 revenue | computed |
| 3-yr share CAGR | **16.9%** (30.87M in Nov 2023 to 49.05M in Oct 2026) | SEC dei |
| TAM claim | 82,000 treatable LG-IR-NMIBC patients a year (59,000 recurrent). "Total addressable market opportunity ... potentially over $5.0 billion" | 10-K filed 2026-03-02 |
| Catalysts | UGN-103 NDA accepted, **PDUFA 2027-06-14**. New method-of-treatment patent to July 2044, Orange-Book listed. UGN-501 Phase 1 dosed | 8-K 2026-11-04 |

**Why it is cheap:** the stock fell from $50.81 (2026-08-19) to about $25 after Q3 (web: Earnings Whispers / finviz). Reasons: profit below the Street, QoQ deceleration (73% to 35%), and JELMYTO decline.

**5-year math (to touch 5x = $143.90)**
- Diluted shares: about 54M (50.56M basic weighted plus about 3-4M options/RSUs; the option count is an assumption, UNVERIFIED). Equity needed about $7.8B. Plus net debt $0.1B gives EV of about $7.9B.
- One path: 2030-31 revenue of **$1.5B** (ZUSDURI about $1.3B, roughly 25% of the company's own >$5B TAM claim; JELMYTO and UGN-103 about $0.2B). Op margin 45% (GM is 91%), so EBIT about $675M. At 12x EV/EBIT that is $8.1B, which works.
- Plausibility:
  - Revenue input: needs about 4.8x the Q3 ZUSDURI run-rate ($272M) in about 4 years, roughly a 48% CAGR. Aggressive, because QoQ growth is already decelerating. This is the binding input.
  - Margin: plausible.
  - Multiple: plausible for a growing, patent-protected oncology franchise.
  - M&A: a $7-8B urology takeout would itself need visible ~$1B ZUSDURI momentum.

**P5_touch adjustment chain:** prior 11% (healthcare, high vol, deep drawdown, haircut) x1.2 (verified steep ramp, company already op-profitable, large stated TAM, 2044 IP) x1.05 (UGN-103 PDUFA as a nearer catalyst) x0.85 (binding revenue input needs about 48% CAGR on a decelerating curve; $200M debt; JELMYTO eroding) = **~12%**.

**Red flags:** QoQ deceleration. JELMYTO decline plus a CMS discarded-drug true-up. $200M debt. About 17%/yr share CAGR. TAM is a company estimate.

---

## Candidate 2: Precigen (NASDAQ: PGEN). Profitable rare-disease launch, now facing a competitor

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | $4.69 last (bid 4.69 / ask 4.70). yfinance close $4.65 | IBKR conid 402333233, ts 2026-12-09 18:56:53 UTC; yfinance |
| 52w range / vol | $3.04 to $8.98. 30-day historical vol 118% | IBKR |
| Shares | 358.55M basic (cover, 2026-10-30). **421.2M diluted** (Q3-26 weighted) | 10-Q filed 2026-11-04 (dei / XBRL) |
| Market cap | **$1.68B basic; ~$1.98B diluted** | computed |
| 3-mo ADV | $34.7M | yfinance |
| TTM revenue | **$156.9M**. Q3-26 $74.1M vs $2.9M (Q3 YoY +2,438%; launch Aug 2025) | XBRL |
| PAPZIMEOS | Q3-26 $72.9M (+37% QoQ). $151M launch-to-date. 500+ patients initiated, 300+ completed. J-code J3404 from 2026-04-01. Coverage about 315M lives | 8-K Ex-99.1 2026-11-05 |
| Gross margin | 74.5% TTM (yfinance). Q3 cost of product and services about $6.5M per the release (implied GM about 90%) | yfinance `grossMargins`; 8-K |
| Op margin | 21.4% TTM; **52.1% Q3-26** (op income $38.7M); net income $35.8M | XBRL; 8-K |
| Cash / debt | $51.0M cash + investments; $94.3M long-term debt. **Net debt ~$43M**. Operating cash flow +$11.9M in Q3 | 8-K; XBRL |
| 3-yr share CAGR | **12.9%** (248.9M to 358.6M) | SEC dei |
| Market size | About 27,000 US adults with RRP (company estimate) | 10-K filed 2026-03-25 |
| Competitor | INOVIO VOCERYQ (INO-3107) got accelerated approval on 2026-10-30. Orders ship in about 60 days; full launch Q1-27. PGEN fell about 26% on 2026-11-02 | INO 8-K Ex-99.1 2026-11-02; tikr / stocktwits |
| Other catalysts | EMA MAA validated and under review (submitted Nov 2025; decision date UNVERIFIED). Redosing study. PRGN-2009 data at a future R&D day (date UNVERIFIED) | 8-K 2026-11-05 |

**5-year math (to touch 5x = $23.45)**
- Diluted shares about 421M (more if the price rises), so equity needed is about $9.9B. Plus net debt $0.04B gives EV of about $9.9B.
- One path: revenue **about $1.4B** x 55% op margin = $770M EBIT, at 13x = $10.0B. Alternatively about 7x sales on $1.4B.
- Plausibility:
  - Revenue: Q3 annualises to $292M. A rough implied net revenue per completed course is about $0.5M ($151M / ~300 completed, which overstates because partial courses also book revenue; UNVERIFIED as a price). $1.4B a year would then need about 2,800 full courses a year, about 10% of the company's 27,000-patient prevalent pool every year.
  - Headwinds: a 51% durable CR rate depletes the pool, and VOCERYQ (simpler dosing) launches in Q1-27. Low plausibility.
  - Upside not in the math: EU, redosing, pediatric, and AdenoVerse/PRGN-2009 in HPV+ cancers.

**P5_touch adjustment chain:** prior 11% x1.1 (already very profitable; launch momentum verified) x0.85 (competitor approval; first-mover share erosion unknown) x0.85 (a 5x needs a $1.4B rare-disease product with pool depletion) x1.05 (pipeline and EU optionality; 118% vol) = **~9%**.

**Red flags:** single product (>96% of revenue per web source). Competitor launching Q1-27. Diluted count 17% above basic (warrants/options). Prior preferred-stock/warrant history (deemed dividend of $179M in Q3-25).

---

## Candidate 3: Syndax (NASDAQ: SNDX). Two-product launch with a frontline AML option, trading at about 2.7x sales

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | $9.44 last (bid 9.43 / ask 9.44). yfinance close $9.36 | IBKR conid 224441189, ts 2026-12-09 18:57:23 UTC |
| 52w range / vol | $8.41 to $25.59. 30-day historical vol 87% | IBKR |
| Shares | 89.99M (balance sheet 2026-09-30; release: 90.0M) | 10-Q filed 2026-11-02 |
| Market cap | **$849M** | computed |
| 3-mo ADV | $38.6M | yfinance |
| TTM revenue | **$289.4M**, +160% YoY (prior TTM $111.6M). Q3-26 $83.3M (+82% YoY) | XBRL; 8-K Ex-99.1 2026-11-02 |
| Mix | REVUFORJ net revenue $60.7M (+90% YoY, +11% QoQ; new patients +20% QoQ). NIKTIMVO collaboration revenue $22.6M (50% of profit on $67.4M Incyte net sales) | 8-K 2026-11-02 |
| Gross margin | not meaningful (collaboration revenue is net of costs). Not reported here | n/a |
| Op margin | -61.7% TTM; -50.3% Q3 (op loss -$41.9M) | XBRL |
| Cash / debt | $551.1M cash + investments. $250M 2.25% converts due 2031 (conversion price $24.76; up to 13.6M shares). $350M Royalty Pharma royalty-interest financing liability (paid from axatilimab revenue). **Net debt-like ~$49M**. Stockholders' deficit | 10-Q filed 2026-11-02 |
| EV | about $0.90B, or 2.7x annualised Q3 revenue | computed |
| 3-yr share CAGR | **8.7%** | SEC dei |
| Negative events | axatilimab missed in IPF Phase 2 MAXPIRe (Oct 2026, about -15% to -17%). The stock fell from about $24 (Apr) to $9.44 | 8-K 2026-11-02; Fierce / Stocktwits |
| Catalysts | Q4-26 frontline combination data at ASH (BEAT AML, SAVE, 7+3). Axatilimab + rux Phase 2 topline Q1-27. Axatilimab Phase 3 (with steroids) early 2028. Frontline Phase 3s EVOLVE-2 / REVEAL-ND ongoing (**readout dates not disclosed, UNVERIFIED**) | 10-Q / 8-K |

**5-year math (to touch 5x = $47.20)**
- Diluted shares about 103M (90.0M + 10.1M from converts at $24.76 + about 3M options, the last an assumption). Equity needed about $4.9B. After conversion: cash $0.55B less the $0.35B royalty liability gives net cash of about $0.2B, so EV is about $4.7B.
- One path: 2031 revenue **about $1.2B** (REVUFORJ $0.9B including frontline; NIKTIMVO share $0.3B) at 4x EV/S, or about 35% op margin at 11x EBIT.
- Plausibility:
  - The REVUFORJ revenue input depends on a frontline Phase 3 win, then approval and a ramp by about 2030. The timing is undisclosed.
  - Kura's KOMZIFTI is competing: Kura claims "majority share" of R/R NPM1m new starts, while Syndax claims dominance across all subtypes, which conflicts.
  - The touch target is 1.85x the 52-week high.

**P5_touch adjustment chain:** prior 11% x1.1 (two growing commercial products; EV/S about 2.7x) x0.85 (still burning about $40M a quarter; frontline timing unknown; menin competition) x0.85 (5x is far above recent highs; royalty liability caps NIKTIMVO economics) = **~8%**.

**Red flags:** stockholders' deficit. Royalty Pharma claim on axatilimab revenue. Pipeline setbacks in 2026. CFO change in Nov 2026.

---

## Candidate 4: Abeona Therapeutics (NASDAQ: ABEO). Gene-therapy launch priced near cash

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | $2.52 last (bid 2.51 / ask 2.52). yfinance close $2.50 | IBKR conid 571221112, ts 2026-12-09 18:51:47 UTC |
| 52w range / vol | $2.09 to $7.65. 30-day historical vol 111% | IBKR |
| Shares | 57.15M (cover, 2026-11-05) + 4.494M issued to Ellodi + 6.4M PIPE shares + 1.6M pre-funded warrants = **~69.6M pro forma** | 10-Q filed 2026-11-09; 8-K filed 2026-11-09 (Items 1.01/3.02) |
| Market cap | **~$175M pro forma** ($144M on 57.15M) | computed |
| 3-mo ADV | $6.3M | yfinance |
| Revenue | Q1-26 $8.7M, Q2 $11.4M, **Q3 $13.5M** (+18% QoQ). TTM about $39.0M (yfinance) | XBRL; 8-K Ex-99.1 2026-11-09 |
| Launch metrics | 15 ZEVASKYN treatments since launch, 6 in Q3. 8 QTCs, 4 have treated. NTAP effective 2026-10-01 | 8-K 2026-11-09 |
| Gross margin | 57.7% Q3 | XBRL |
| Op margin | -96% Q3 (op loss -$13.0M) | XBRL |
| Cash / debt | $134.9M cash + ST investments at 9/30 plus a ~$30M PIPE (at ~$3.75/share, closed about 2026-11-10); $11.85M debt. **Pro forma net cash ~$153M**, so **EV is about $22M** | 8-K; XBRL |
| 3-yr share CAGR | **32.0%** (24.8M to 57.2M, before the Nov-26 issuance) | SEC dei |
| Deal | Acquired APT-1011 / ABO-801 (fluticasone ODT for EoE) for $20M in stock, plus $30M on approval and up to $30M in sales milestones and royalties. It "brings ... learnings from two completed Phase 3 studies" and needs a new Phase 3. The stock roughly halved around the announcement | 8-K Ex-99.1 2026-11-09; yfinance price path |

**5-year math (to touch 5x = $12.60)**
- With about 70M shares (more is likely), equity needed is about $880M, so EV is about $730M.
- One path: ZEVASKYN at about 50 treatments a year x about $2.25M net (Q3 $13.5M / 6 treatments) = about $110M, with positive operating income, plus ABO-801 Phase 3 success. At about 5-6x sales and some pipeline value, EV of about $700M works.
- Plausibility: the treatment run-rate (24 a year) has to roughly double, and the ABO-801 Phase 3 has to succeed on a re-run. Further dilution is likely while the company burns about $13M a quarter. Moderate-to-low plausibility, but the starting EV of about $0 gives convexity.

**P5_touch adjustment chain:** prior 11% x1.15 (EV about $22M; cash covers about 3 years of burn; 111% vol) x0.75 (slow launch at 6 treatments a quarter; 32%/yr dilution; the market punished the EoE deal; ABO-801 has prior Phase 3 baggage) x0.8 (needs two things to go right) = **~7%** (rounded from 7.6%).

**Red flags:** heavy historical dilution. Ramp limited by QTC capacity. Diversification deal with an unproven asset. ADV only $6.3M.

---

## Candidate 5: Delcath Systems (NASDAQ: DCTH). Profitable interventional-oncology launch, but TAM caps the 5x

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | $20.27 last (bid 20.20 / ask 20.29). yfinance close $20.14 | IBKR conid 388549086, ts 2026-12-09 18:56:43 UTC |
| 52w range / vol | $8.48 to $22.51. 30-day historical vol 89% | IBKR |
| Shares | 34.79M common (cover, 2026-10-30). 36.07M basic weighted (with pre-funded warrants). **41.0M diluted** | 10-Q filed 2026-11-09 |
| Market cap | **$705M** (common) / $731M (with pre-funded warrants) | computed |
| 3-mo ADV | $9.3M | yfinance |
| TTM revenue | **$110.0M**, +38% YoY. Q3-26 $35.1M (+71% YoY): HEPZATO $32.7M, CHEMOSAT $2.4M | XBRL; 8-K Ex-99.1 2026-11-09 |
| Guidance | 2026 revenue $115-117M, raised; HEPZATO volume at least +41% | 8-K 2026-11-09 |
| Gross margin | 87.6% TTM; 88.8% Q3 | XBRL |
| Op margin | 5.2% TTM; **20.3% Q3** (net income $7.0M; adjusted EBITDA $11.5M) | XBRL; 8-K |
| Cash / debt | **$104.3M cash + investments; no debt** | 8-K |
| 3-yr share CAGR | **16.6%** | SEC dei |
| TAM | mUM addressable market (US + Europe) "approximately $600 million per year" (company estimate) | 10-K filed 2026-02-26 |
| Catalysts | DELUMA Phase 2 (liver-dominant HER2- mBC, about 90 patients) dosing since 2026-07-09. Cholangiocarcinoma IND early 2027. Oxaliplatin PHP preclinical by mid-2027 | 8-K 2026-11-09 |

**5-year math (to touch 5x = $101.35)**
- Diluted 41.0M shares, so equity needed is about $4.16B. Less net cash of $0.1B gives EV of about $4.05B.
- Paths: about $600M of revenue at 7x EV/S, or about $230M EBIT at 18x.
- Plausibility: $600M equals 100% of the company's own mUM TAM, so the target needs new indications (breast, CRC, CCA). Those are only in Phase 2 or pre-IND, so approval before about 2030 is unlikely. Low plausibility despite excellent unit economics.

**P5_touch adjustment chain:** prior 7.5% (healthcare, high vol, near 52-week high, haircut) x1.1 (profitable, net cash, steep volume growth) x0.75 (5x is inconsistent with the stated core TAM; expansions arrive too late) = **~6%**.

**Red flags:** single-indication revenue. Procedure-capacity-limited ramp (33 active centers). 16.6%/yr share CAGR historically.

---

## Rejected (checked, one-line reasons)

| Ticker | Reason (all figures verified this run unless marked) |
|---|---|
| ZVRA | Profitable, EV about $360M (cap $569M; cash $270.9M; debt about $62M). But MIPLYFFA enrollment forms are slowing (13 in Q3; 197 cumulative), the EU MAA is at re-examination after a negative opinion, and the celiprolol Phase 3 has only 4 events. TTM op margin is inflated by a Q1-26 one-off. P5 ~4% |
| AGIO | Cap $1.96B, cash $907M. Mitapivat Q3 $55.4M. SCD PDUFA 2027-02-01. A 5x needs about $9.8B and Q3 op loss was -$77M. P5 ~5% |
| ETON | Acquisitive rare-disease roll-up, not a single launch. Already +282% in 12 months. A 5x needs about $9B. P5 <5% |
| IOVA | Cap $3.2B, so a 5x needs $16B. 21.9%/yr share CAGR |
| NUVB | IBTROZI only $27.5M in Q3; ROS1 is a niche. A 5x needs about $9.2B |
| GERN | IMpactMF Phase 3 discontinued 2026-10-28 (futility on OS). RYTELO +5% QoQ |
| ARDX | Outside the launch window (IBSRELA 2022). IBSRELA guide cut in Aug 2026, XPHOZAH lost the Medicare reimbursement fight, 20% RIF on 2026-12-01 |
| VSTM | Shares 87.8M to 126.0M during 2026. Q3 revenue fell to $24.0M from $40.1M. Op loss -$75M |
| KURA | KOMZIFTI only $13.9M in Q3. Heavy burn. The frontline readout is years out |
| OMER | YARTEMLEA $35.9M in Q3. EU negative on re-exam. A 5x needs $5.6B for a niche (TA-TMA) |
| AUTL | Q3 revenue fell QoQ ($45.7M to $41.2M). Op loss -$43.5M a quarter. Runway < 2 years |
| VERA | Launch just started ($10.3M Q3). Op loss -$96M a quarter, so it needs financing. Cap $2.2B |
| SPRY | neffy Q3 $37.7M against a -$34M op loss. $138M cash vs $122M debt. Runway < 24 months |
| SENS | -$32M op loss a quarter against $126M cash and $54M debt. Runway about 1 year |
| PROF | Medtech reimbursement story, but cash of $33M against a -$8M/qtr op loss. Runway < 24 months |
| ACOG | Cash $37.8M against a -$6-8M/qtr op loss. Runway about 18 months |
| RCEL | Cash $10.5M against $45.5M debt. Already +430% off its 52-week low |
| FENC | Single product (PEDMARK) with about an $80M run-rate. A 5x needs $2.7B. At its 52-week high |
| TARS / XERS / ARQT | Caps $3.4-4.0B, so a 5x needs $17-20B |
| LQDA | Cap $5.9B, above the lens ceiling |
| KALV | Taken private 2026-06-11 (yfinance profile). Does not trade |
| MESO | IFRS filer. Cash $47M against $127M debt (Jun-26). Runway concern |
| FRNM | Q3-26 gross profit of $183M is mostly a one-off, not a launch ramp |
| MOBI, VVVV, CARL, KMTS, CBLL, BBNX | Medtech launches at -59% to -135% op margins (recent IPOs). A 5x needs revenue of 10x+ today's |
| INSP, NVCR, SGHT, ESTA, AXGN, HROW, MNKD | No launch or coverage inflection with 5x math: negative or modest growth, or caps that already price the ramp |
| TNXP, LENZ, MIST, CVRX, NYXH, AQST(*) | TNXP $56M, LENZ $83M, MIST $46M, CVRX $16M, NYXH $80M: below the $150M floor after collapses. (*) AQST is $491M but revenue is -41% with no verified launch ramp |

## Sources (all accessed 2026-12-09)
- IBKR get_price_snapshot (SMART), conids 274950744 (URGN), 402333233 (PGEN), 224441189 (SNDX), 571221112 (ABEO), 388549086 (DCTH), 462584489 (ZVRA), 131969792 (AGIO); ts 18:28-18:57 UTC
- SEC XBRL companyfacts: https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json (URGN 1668243, PGEN 1356090, SNDX 1395937, ABEO 318306, DCTH 872912, ZVRA 1434647, AGIO 1439222, IOVA 1425205)
- URGN: 8-K Ex-99.1 2026-11-04 https://www.sec.gov/Archives/edgar/data/1668243/000143774926034769/ex_1036873.htm ; 8-K 2026-08-05 https://www.sec.gov/Archives/edgar/data/1668243/000143774926025793/ex_995856.htm ; 10-K https://www.sec.gov/Archives/edgar/data/1668243/000143774926006234/urgn20251231_10k.htm ; 10-Q https://www.sec.gov/Archives/edgar/data/1668243/000143774926034780/urgn20260930_10q.htm
- PGEN: 8-K Ex-99.1 2026-11-05 https://www.sec.gov/Archives/edgar/data/1356090/000095010326016970/dp256359_ex9901.htm ; 10-K https://www.sec.gov/Archives/edgar/data/1356090/000135609026000009/pgen-20251231.htm ; 10-Q https://www.sec.gov/Archives/edgar/data/1356090/000135609026000040/pgen-20260930.htm
- INO VOCERYQ approval: https://www.sec.gov/Archives/edgar/data/1055726/000119312526442648/d150457dex991.htm ; https://www.tikr.com/blog/precigen-sinks-26-as-inovio-wins-fda-approval-for-papzimeos-rival-days-before-earnings
- SNDX: 8-K Ex-99.1 2026-11-02 https://www.sec.gov/Archives/edgar/data/1395937/000119312526443613/sndx-ex99_1.htm ; 10-Q https://www.sec.gov/Archives/edgar/data/1395937/000119312526443625/sndx-20260930.htm ; https://stocktwits.com/news-articles/markets/equity/sndx-stock-slumps-16-after-hours-what-s-driving-the-selloff/cZxIoEuRB8o
- ABEO: 8-K Ex-99.1 2026-11-09 https://www.sec.gov/Archives/edgar/data/318306/000149315226050609/ex99-1.htm ; 8-K (APT-1011 + PIPE) https://www.sec.gov/Archives/edgar/data/318306/000149315226050606/form8-k.htm ; 10-Q https://www.sec.gov/Archives/edgar/data/318306/000149315226050738/form10-q.htm
- DCTH: 8-K Ex-99.1 2026-11-09 https://www.sec.gov/Archives/edgar/data/872912/000162828026071894/dcth-q32026erex991.htm ; 10-K https://www.sec.gov/Archives/edgar/data/872912/000162828026012019/dcth-20251231.htm
- ZVRA 8-K 2026-11-03; GERN 8-K 2026-10-28 (IMpactMF discontinued) and 2026-11-04; NUVB 8-K 2026-11-04; AGIO 8-K 2026-11-05; ARDX 8-K 2026-11-03 and 2026-12-03; KURA 8-K 2026-11-10; OMER 8-K 2026-11-16 (all via EDGAR submissions API)
- Web: URGN Q3 context https://www.earningswhispers.com/article/URGN/r1637 , https://finviz.com/news/416477/urogen-misses-eps-target-but-edges-toward-breakeven-as-zusduri-scales-jelmyto-cut-and-a-normalizing-launch-curve-complicate-the-story ; ARDX guidance cut https://scanx.trade/stock-market-news/companies/ardelyx-stock-falls-18-q2-revenue-miss-guidance-cut/48221736
- yfinance 1.8: screener (sector Healthcare, cap, growth), `Ticker.info`, daily and 3-month history (ADV, 52-week data)
- Calibration: `05_calibration/px_monthly.pkl` with sectors from `01_screen/data/universe_raw.csv` (computed this run)
