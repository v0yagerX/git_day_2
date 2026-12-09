# Discovery lens: AI data-center supply chain (optics, power, thermal, packaging/test, networking silicon), $150M-$5B

Run date: 2026-12-09. Analyst lens: `ai_infra_semis`. Universe: NYSE / Nasdaq / NYSE American, market cap $150M-$5B, AI data-center supply-chain exposure.
Every figure below comes from a tool call made in this run: IBKR snapshot, yfinance 1.8, SEC EDGAR (XBRL companyfacts, submissions, filing exhibits) or web search. The source sits next to each figure. Items marked UNVERIFIED are left out of the math. KLIC and the other names on the do-not-return list were not re-examined.

## Bottom line

**No name in this lens has an honest P5_touch anywhere near 50%.** The best one, AAOI, comes out at about 15%. That is about 2.5x the base rate, but it is still a one-in-seven bet, not a better-than-even one.

| Rank | Ticker | Price (IBKR, 2026-12-09 ~18:42 UTC) | Mkt cap | P5_touch | One-line thesis |
|---|---|---|---|---|---|
| 1 | **AAOI** (Applied Optoelectronics) | $36.16 | $3.28B | **~15%** | Q4-26 guide is $385-420M revenue (+187-213% YoY) and GAAP was profitable in Q3. The stock trades at about 16x annualized Q4 non-GAAP EPS, 84% below its May-2026 high. Overhangs: a $550M ATM and 37%/yr share growth. |
| 2 | **BW** (Babcock & Wilcox) | $4.19 | $0.61B | **~9%** | Backlog is $2.5B, 4x the market cap, and the 2027 Adj. EBITDA target is $125-140M (gas power for AI data centers). The stock is 81% below its May-2026 high. Risks: EPC execution history, preferred stock and pension claims. |
| 3 | **ICHR** (Ichor Holdings) | $25.81 | $0.97B | **~7%** | Revenue is up 37% YoY. The Q4 guide implies non-GAAP EPS of about $2.80 annualized, so about 9x P/E. The stock is 77% below its July-2026 high. 5x needs a new all-time high and twice the margin. |
| 4 | **AXTI** (AXT Inc) | $34.02 | $2.24B | **~7%** | InP substrates: Q3 revenue +162%, GM 56%, OM 39%, $491M net cash. All production is in Beijing and depends on per-order MOFCOM export permits. |
| 5 | **POET** (POET Technologies) | $3.90 | $0.68B | **~6%** | Trades below net cash ($766M). Revenue is only $1.0M a quarter. This is a pure option on co-packaged optics. |

Rough basket view: these five are highly correlated (all are AI-capex beta). P(at least one touches 5x) is about 25-35%, so even the basket stays under 50%.

**Why >50% is structurally out of reach in this lens right now**
1. **The ceiling for a fairly priced stock.** For a martingale price, P(touch 5x) <= E[S_T]/(5*S_0). With equity-like drift that is about 20-30%. A GBM with 6% drift and 80-100% average volatility over 5 years gives a 17-19% touch probability (computed in this run). Getting above 50% needs an expected 5-year multiple of about 2.5x or more, i.e. a gross mispricing backed by hard evidence. No name screened has contracted economics that alone support 5x.
2. **The regime.** The AI-hardware complex had a blow-off top in April-September 2026. It then crashed in October-November 2026. Reported data points: the PHLX Semiconductor Index fell 12.25% in one day, its largest drop since March 2020, after the midterm election result. SOXX and SMH were down about 20-23% for that week. A UBS estimate said ~30% of expected 2028 US data-center capacity additions are at risk from construction pauses ([IBTimes](https://www.ibtimes.com/semiconductor-stocks-plunge-ai-spending-concerns-3809509); [MarketWatch/Morningstar headline: "$2.3 trillion weekly wipeout"](https://morningstar.com/news/marketwatch/20261120526/chip-stocks-see-23-trillion-weekly-wipeout-as-panic-grips-the-ai-trade)). Many lens names are now 70-85% below highs set 3-8 months ago. That raises touch odds through volatility. It is not evidence of a 10x-base-rate edge, because the 2000 optical bust is the obvious counter-analog: most of those names never regained their peaks.

## Search funnel

| Source | Query | Result |
|---|---|---|
| yfinance `yf.screen` (region us; NMS/NYQ/NGM/NCM/ASE; cap $120M-$6B) | industry in Semiconductors, Semi Equipment & Materials, Electronic Components, Communication Equipment, Electrical Equipment & Parts, Computer Hardware, Scientific & Technical Instruments, Specialty Industrial Machinery, Building Products, Engineering & Construction | 207 names |
| Idea list (general knowledge, verified by tool) | ~140 tickers: optics/CPO, power semis/power delivery, thermal, packaging/test, networking silicon, AI-DC developers, large-cap comparables | merged into 300 tickers enriched via `Ticker.info` (292 returned data; ATOMERA, BITF, CMBM, DZSI, EMKR, INFN, NVEE, THR returned no quote) |
| Price paths (yfinance 3y daily / weekly) | 1y realized vol, % of 52w high, monthly path | 48 lens names |
| SEC XBRL companyfacts + submissions | quarterly revenue/GP/OI (Q4 derived = FY - 9M), cash, debt, dei shares (3y CAGR) | 28 names: AAOI AXTI POET BW ICHR UCTT MXL NVTS AEHR APLD AOSL COHU ASYS INTT PSIX MEI SILC AIP PENG AMSC LMB TSSI WULF CIFR QUIK OPTX PLAB (SKYT no longer mapped) |
| SEC filing exhibits | 8-K Ex.99.1 / 10-Q / 424B5 / 6-K | AAOI, BW, ICHR, AXTI, POET |
| Web | regime (Nov-2026 chip crash), AAOI news, AXTI permits, SKYT status | see sources |

Names examined in detail: about 45. Candidate economics were checked on SEC filings for the five above.

## Calibration used: conditioning the base rate on volatility and drawdown

Computed in this run from `05_calibration/px_monthly.pkl`, the same universe and biases as `base_rates.json`. Inputs: semiannual start dates 2011-06 to 2021-06, start cap $150M-$5B, 60-month forward window. Windows overlap, so n is not independent.

| Bucket at start | n (obs) | names | touch >=5x | touch >=10x |
|---|---|---|---|---|
| all | 29,700 | 2,297 | 6.4% | 1.5% |
| trailing vol > 100% | 963 | 429 | 22.0% | 8.0% |
| vol > 80% and < 40% of 12m high | 497 | 277 | 33.8% | 13.3% |
| vol > 100% and < 30% of 12m high | 211 | 130 | 37.0% | 15.6% |
| same, start cap > $1B | 77 | 52 | 20.8% | 7.8% |
| tech hardware industries, vol > 80% and < 40% of high | 23 | 10 | 34.8% | 13.0% |

**Large caveat.** The sample holds only names that are listed today at $150M-$10B. Deep-drawdown, high-vol names that went bankrupt, were delisted or shrank below $150M are missing, so these buckets are selected on outcome. I haircut them by 40-60%, applying the bigger cut to sub-$1B names with going-concern or dilution histories. That gives working priors of about 12-15% (cap > $1B) and 15-18% (cap < $1B) before any name-specific evidence. The GBM bound above (17-19%) is consistent with this.

---

## Candidate 1: Applied Optoelectronics (NASDAQ: AAOI). 800G/1.6T transceivers plus CATV, post-crash

**Verified data**

| Item | Value | Source / date |
|---|---|---|
| Price | $36.16 last (bid 36.11 / ask 36.18). 30d HV 154%, IV 113% | IBKR conid 135423662, ts 2026-12-09 18:42:25 UTC |
| 52w range | $27.14-$223.10. Monthly weekly-close peak $190 (May-2026). Now 16% of high | yfinance history 2026-12-09 |
| Shares | 90,770,732 (10-Q cover 2026-11-02). Q4 guide uses ~96M diluted | SEC dei; 8-K Ex.99.1 2026-11-05 |
| Market cap | **$3.28B** | computed |
| TTM revenue | **$747.2M** (Q4-25 134.3, Q1-26 151.1, Q2-26 191.9, Q3-26 269.9). TTM YoY +77%. Q3 YoY +128% (vs $118.6M) | XBRL companyfacts; 8-K Ex.99.1 2026-11-05 |
| Segment mix Q3-26 | Datacenter $155.6M (vs $43.9M), CATV $110.9M (vs $70.6M) | 8-K Ex.99.1 2026-11-05 |
| Margins | TTM GM 28.8%, TTM OM -6.8%. Q3-26: GM 28.2%, GAAP NI +$6.3M | XBRL; Ex.99.1 |
| Q4-26 guidance | Revenue **$385-420M** (+187-213% vs Q4-25 $134.3M). Non-GAAP GM 29.5-31%. Non-GAAP NI $45.9-60.4M, EPS $0.48-0.63 on ~96M shares | 8-K Ex.99.1 2026-11-05 |
| Capacity | ~330k units/mo of equipment capacity now. Target >500k 800G/1.6T units/mo by YE-2026 and >1M/mo by YE-2027. The 2027 US expansion is delayed by power and construction issues | Ex.99.1 2026-11-05 |
| Cash / debt | Cash $605.4M. Bank notes/LTD $96.6M (mostly China/Taiwan bank lines). 2.75% converts due 2030 $124.9M principal (conv. price $43.31). Bank acceptances $51.5M. **Net cash ~ $380M** (excluding acceptances) | 10-Q 2026-11-05 |
| Tangible book | $2.24B, or $24.89/share, at 2026-09-30 | 424B5 2026-11-17 |
| Dilution | 3y share CAGR **+36.8%/yr** (35.5M on 2023-11-06 to 90.8M). New **$550M ATM** filed 2026-11-17 (about 12-15M shares at $36-45). The prior ATM sold 718k shares after 9/30 for $75.9M. Amazon warrant: 7.95M shares at $23.70; 1.32M vested, the rest vest with $4B of purchases | SEC dei; 424B5 2026-11-17; 10-Q |
| Customers | Amazon-warrant-linked revenue $161.7M in 9M-26. A "multi-year strategic agreement with a Tier 1 hyperscale datacenter customer" | 10-Q; Ex.99.1 |
| Other | Bought its Houston manufacturing campus (736k sq ft) for $102.25M on 2026-11-06. Convert indenture references a "Specified Divestiture" | 8-K 2026-11-12; 10-Q |

**Catalysts and dates**
- Q4-26 results, about late Feb-2027 (date UNVERIFIED), against the $385-420M guide.
- YE-2026 capacity milestone (>500k units/mo) and YE-2027 milestone (>1M/mo).
- Progress on ATM usage.
- Amazon warrant vesting, which signals purchase volume.

**5-year math (5x = $180.80)**
- Diluted shares by 2030-31 ≈ 120M: 90.8M, plus ~13-15M ATM, plus 7.9M Amazon warrant, plus 2.9M converts, plus SBC.
- That makes the 5x market cap about **$21.7B**.
- At 25x P/E this needs about $870M net income. At the Q4-guide non-GAAP net margin (~13%), that is about **$6.7B of revenue**, roughly 4x the Q4-26 annualized run-rate of $1.54-1.68B.
- The planned capacity doubling (YE-26 to YE-27) gets about halfway. A further doubling, stable pricing and no customer loss are all also required.
- Alternative path: a renewed AI-optics mania. In May-2026 the market paid about $16-17B for AAOI on a ~$600M revenue run-rate.
- Input plausibility:
  - Revenue of $5-7B by 2029-30: low to moderate.
  - 11-13% net margin: plausible at scale. Q4 guide is 12-14% non-GAAP.
  - 25x P/E: moderate.
  - Dilution: near-certain.

**P5_touch adjustment chain**

| Step | Adjustment | P |
|---|---|---|
| Base rate, $150M-$5B, 60m touch | starting point | 6% |
| Volatility and drawdown bucket: cap > $1B, vol > 100%, < 30% of 12m high (survivor-biased 20.8%) | × 0.6 survivorship haircut | 12.5% |
| Hard fundamental momentum: Q4 guide nearly triples revenue YoY, GAAP profitable, ~16x run-rate non-GAAP EPS; a 5x is below the price the market paid 7 months ago on weaker fundamentals | × 1.4 | 17.5% |
| Overhangs: $550M ATM (~15% of market cap), 37%/yr dilution history, commodity-like 29% GM against scaled Chinese competitors, delayed US build-out, post-midterm AI-capex risk, 2017-19 precedent (−92% after losing a hyperscaler) | × 0.85 | **~15%** |
| Cross-check: GBM touch at 6% drift and 80-100% average vol | 17-19% upper bound | consistent |

P10_touch is about 5%.

**Red flags:** heavy, continuous dilution (ATM plus warrant plus converts). Thin GM. Customer concentration in hyperscalers and Digicomm (56.7% of A/R). China and Taiwan manufacturing and bank lines in a tariff/FCC-restriction environment. B. Riley downgraded to Sell and the US expansion is delayed (web, Nov-2026; [Trefis 2026-11-18](https://www.trefis.com/articles/626131/how-far-could-applied-optoelectronics-stock-fall/2026-11-18), [Seeking Alpha](https://seekingalpha.com/news/4518317-applied-optoelectronics-stock-tanks-amid-soft-datacenter-revenue-weak-q4-outlook)).

---

## Candidate 2: Babcock & Wilcox (NYSE: BW). Gas and steam power for AI data centers, backlog 4x market cap

**Verified data**

| Item | Value | Source / date |
|---|---|---|
| Price | $4.19 last (bid 4.19 / ask 4.20). 30d HV 122%, IV 100% | IBKR conid 374627687, ts 2026-12-09 18:41:23 UTC |
| Price path | Weekly-close high $21.85 (May-2026). Now 19% of high | yfinance 2026-12-09 |
| Shares | 145,446,002 (cover 2026-11-03). Q3 diluted 158.7M | SEC dei; 8-K Ex.99.1 2026-11-09 |
| Market cap | **$609M** | computed |
| TTM revenue | **$985.9M** (Q4-25 161.0, Q1 214.4, Q2 319.7, Q3 290.8). TTM YoY +75%. Q3 +109%, incl. $77.8M from Base Electron | XBRL; Ex.99.1 2026-11-09 |
| Margins | 9M-26 GM 16.4% (cost of ops 690.0 / revenue 824.9). TTM OM 3.7%. Q3 Adj. EBITDA $17.7M | Ex.99.1 |
| Backlog / bookings | Backlog **$2.5B** (+571% YoY). Q3 bookings $228M. Pipeline >$16B incl. 6 GW (uncontracted) | Ex.99.1 |
| Targets | FY-2026 Adj. EBITDA $80-105M (reiterated). **FY-2027 Adj. EBITDA $125-140M** (new) | Ex.99.1 |
| Cash / debt | Cash $71.2M plus restricted $57.7M. Secured debt and bonds $166.4M (6.5% 2026 notes fully redeemed). **Net debt ~$95M** (unrestricted cash basis) | Ex.99.1 |
| Other claims | 7.75% Series A preferred: $3.7M quarterly dividend, implying ~$191M liquidation value at $25 par (derived). Pension/OPEB liability $153.0M. Customer warrants liability $51.8M | Ex.99.1; 8-K 2026-11-05 |
| Dilution | 3y share CAGR **+17.6%/yr** (89.4M to 145.4M). $259.6M of equity issued in 9M-26. $38M buyback in Q3 | SEC dei; Ex.99.1 cash-flow |

**Catalysts and dates**
- Base Electron (Applied Digital-linked) North Dakota data-center power project. Long-lead equipment is in manufacture and county permits are secured.
- Conversion of the 6 GW pipeline into new awards (no dates given).
- Q4-26 results, about March 2027 (date UNVERIFIED), and delivery against the 2027 EBITDA target.

**5-year math (5x = $20.95)**
- Equity at 158.7M diluted shares is about $3.32B.
- Adding net debt (~$0.1B), preferred (~$0.19B) and pension (~$0.15B) gives EV ≈ **$3.76B**.
- At 11x EV/EBITDA that needs about **$340M EBITDA**, 2.6x the 2027 target midpoint ($132.5M).
- Getting there requires roughly 3-4 more GW-scale data-center power awards, executed profitably at the same time as parts and services growth.
- Input plausibility:
  - Awards: possible but uncontracted.
  - Margins: B&W's fixed-price project history (2016-2020 losses, going-concern language) argues for a discount.
  - Multiple: 11x is generous for a boiler/EPC company.

**P5_touch adjustment chain**

| Step | Adjustment | P |
|---|---|---|
| Base rate | starting point | 6% |
| Bucket: cap < $1B, vol > 100%, < 30% of high (survivor-biased ~37%) | × 0.4. Bigger haircut: small cap with going-concern history | ~15% |
| Evidence: backlog 4.1x market cap and 2027 target ≈ 7.5x EV/EBITDA (not deep value) | × 1.0 | 15% |
| Execution/EPC risk, preferred and pension claims ahead of common, customer concentration (Applied Digital is itself −74% from high), labor constraints, B. Riley influence | × 0.6 | **~9%** |

**Red flags:** history of large project losses and going-concern doubt. A capital structure with preferred and pension claims. Operating cash flow was −$130M in 9M-26 (working capital on large projects). Customer-warrant accounting makes GAAP earnings noisy.

---

## Candidate 3: Ichor Holdings (NASDAQ: ICHR). Fluid-delivery subsystems for semicap, mid-ramp

**Verified data**

| Item | Value | Source / date |
|---|---|---|
| Price | $25.81 last. 30d HV 116%, IV 94% | IBKR conid 258298726, ts 2026-12-09 18:42:03 UTC |
| Price path | Weekly-close high $100.30 (Jul-2026). Now ~23% of the 52w high ($112.28 intraday) | yfinance |
| Shares / market cap | 37,576,306 (cover 2026-10-27), giving **$970M** | SEC dei |
| TTM revenue | **$1,103M** (TTM YoY +15%). Q3-26 $328.7M, +37% YoY and +12% QoQ | XBRL; 8-K Ex.99.1 2026-11-02 |
| Margins | TTM GM 13.3%, OM 1.7%. Q3: GM 15.8%, OM 6.9%, GAAP EPS $0.55, non-GAAP $0.63 | XBRL; Ex.99.1 |
| Q4-26 guide | Revenue $345-365M. Non-GAAP EPS $0.65-0.75 (annualized ≈ $2.80, so ~9x P/E). "Visibility extending well into 2027" | Ex.99.1 2026-11-02 |
| Cash / debt | Cash $213.5M. Debt $119.1M. **Net cash ~$94M** | XBRL 2026-09-25 |
| Dilution | 3y share CAGR +8.6%/yr | SEC dei |

**5-year math (5x = $129.05)**
- At ~39M diluted shares, the target market cap is about $5.0B.
- That needs non-GAAP EPS of about $7.0-7.5 at 17-18x, i.e. net income around $280M.
- At about 10% net margin that means revenue of roughly **$2.8-3.0B**: 2x the Q4 run-rate, plus a doubling of margin, plus a stock at an all-time high (the target is 29% above the 2026 peak).
- This needs the WFE super-cycle to run through 2028-29 without the usual subsystem-supplier margin squeeze. Plausibility: low.

**P5_touch chain:** base 6% → bucket (cap < $1B, vol > 100%, < 30% of high) ~37% × 0.45 survivorship ≈ 16.5% → cyclical low-margin supplier, target above the all-time high, cycle-peak risk after the Nov-2026 SOX crash × 0.45 → **~7%**.

**Red flags:** customer concentration in the big WFE OEMs (UNVERIFIED this run). Subsystem pricing power is weak. The stock went up 6x and back down within 2026, i.e. extreme beta to the semicap cycle.

---

## Candidate 4: AXT Inc (NASDAQ: AXTI). Indium-phosphide substrates, a China-gated AI-optics bottleneck

**Verified data**

| Item | Value | Source / date |
|---|---|---|
| Price | $34.02 last. 30d HV 162%, IV 112% | IBKR conid 4726868, ts 2026-12-09 18:41:43 UTC |
| Price path | 52w range $12.36-$140.83. Up ~48x from mid-2025 to May-2026, now 24% of high | yfinance |
| Shares / market cap | 65,722,351 (cover 2026-11-04), giving **$2.24B** | SEC dei |
| TTM revenue | **$171.0M** (TTM YoY +89%). Q3-26 $73.4M (+162% YoY, +54% QoQ) | XBRL; 8-K Ex.99.1 2026-10-29 |
| Margins | Q3 GM 56.0%, OM 38.7% (OI $28.4M). TTM GM 44.0%, OM 19.6% | XBRL; Ex.99.1 |
| Cash / debt | Cash $485.5M plus STI $27.3M. Debt $21.2M. **Net cash ~$491M** | XBRL 2026-09-30 |
| Corporate | 8-K 2026-10-28: Tongmei (the Beijing operating sub) is raising US$285-545M from investors led by a HK-based Asia asset manager. AXT is recapitalizing it with US$400M and will own ~73.4% (at the max raise). The parties will pursue a "Qualified IPO" of Tongmei. Minimum-amount closing is required by Dec-20-2026 | 8-K 2026-10-28 |
| Dilution | 3y share CAGR +14.6%/yr | SEC dei |

**5-year math (5x = $170.10, above the all-time high)**
- The target market cap is about $11.2B.
- At ~30x P/E that needs about $370M of attributable net income. With ~73% ownership of Tongmei, Tongmei itself needs about $500M of net income, i.e. revenue near **$1.2B at a 40% net margin**.
- That is about 4x the Q3 annualized run-rate ($294M) and sustained peak margins in a 3-supplier substrate market whose size I did not verify (UNVERIFIED).

**P5_touch chain:** base 6% → bucket (cap > $1B, vol > 100%, < 30% of high) 20.8% × 0.6 ≈ 12.5% → all production in China behind MOFCOM per-order InP export permits (the cause of 2025-early 2026 guidance cuts; [Investing.com](https://m.investing.com/news/stock-market-news/axt-stock-falls-after-lowering-q2-revenue-guidance-on-export-challenges-93CH-4130092?ampMode=1), [Yahoo Q4-25 call](https://finance.yahoo.com/news/axt-q4-earnings-call-highlights-011250091.html)), minority leakage at Tongmei, a TAM ceiling × 0.55 → **~7%**.

**Red flags:** effectively a China-operated business (US-domiciled, not a VIE, so it is not hard-excluded, but the geopolitical risk is binary). The Tongmei IPO and minority investors dilute AXT's look-through ownership.

---

## Candidate 5: POET Technologies (NASDAQ: POET). Co-packaged-optics option trading below net cash

**Verified data**

| Item | Value | Source / date |
|---|---|---|
| Price | $3.90 last. 30d HV 124%, IV 97% | IBKR conid 547618418, ts 2026-12-09 18:42:04 UTC |
| Price path | 52w range $3.42-$20.57. Now 19% of high | yfinance |
| Shares / market cap | 174,215,937 (balance sheet 2026-09-30), giving **$679M** | yfinance quarterly balance sheet |
| Revenue | Q3-26 **$1.03M** (+244% YoY, +80% QoQ). TTM about $2M (yfinance; quarterly detail UNVERIFIED) | 6-K Ex.99.1 2026-11-16 |
| Burn | Q3 operating cash use $12.7M. Net loss $7.6M | 6-K Ex.99.1 |
| Cash / debt | Cash + STI **$774.3M**. Debt $8.3M. **Net cash ~$766M, i.e. 1.13x market cap** | 6-K Ex.99.1; yfinance |
| Dilution | 3y share CAGR **+51.8%/yr** (37.8M at 2022-12-31 to 132.3M at 2025-12-31; 174.2M by 2026-09-30) | SEC dei; yfinance |
| Catalysts | First quarterly earnings call with Q4-26 results on **2027-03-01**. New CFO (ex-Silicon Labs) from 2026-11-02 | 6-K 2026-10-16, 2026-11-02 |

**5-year math (5x = $19.50, about the 2026 intraday high):** the target is a ~$3.4-3.6B market cap. On fundamentals that needs a credible path to about $250-350M of revenue by 2030 at 10-12x sales, from $4M annualized today. Otherwise it needs a repeat of the 2026 CPO mania. The cash floor limits ruin risk but does not create the upside.

**P5_touch chain:** base 6% → bucket (cap < $1B, vol > 100%, < 30% of high) ~37% × 0.4 ≈ 15% → near-pre-revenue, a decade of delayed commercialization, 52%/yr dilution × 0.4 → **~6%**.

**Red flags:** effectively pre-revenue. Value depends on design wins not yet visible in revenue. Further equity raises are likely if the price recovers.

---

## Checked and rejected (one line each)

| Ticker | Reason |
|---|---|
| MXL | $3.92B cap. 5x = $19.6B needs ~5x TTM revenue ($660M, +56%). TTM OM −0.9%. P ≈ 5% |
| UCTT | $1.68B. 5x = $175 is above the 2026 high. GM 16%, debt $635M. P ≈ 5% |
| AEHR | $1.47B cap on $72M TTM revenue. 5x = $7.4B needs ~$600M+ revenue. P ≈ 5% |
| NVTS | $1.91B cap on ~$40M TTM revenue (XBRL). TTM OI −$131M (800V GaN/SiC story already priced). P ≈ 4% |
| COHU | $1.92B. TTM OM −2.4%. 5x = $9.6B implausible. P ≈ 4% |
| PSIX | $832M, ~8x EV/TTM EBIT, but revenue flat (−0.2%). 5x = $180 is far above the all-time high ($115). Controlled by China's Weichai. P ≈ 5% |
| PENG | $2.42B. Revenue +27% TTM. 5x = $12B needs a near-hyperscale business. P ≈ 4% |
| AOSL | $715M. Revenue flat (~$170-180M/q) and op losses 5 quarters running. P ≈ 4% |
| WOLF | $1.02B post-reorg. Revenue −21%, GM −26%. P ≈ 5% |
| POWI, DIOD, VSH, BELFB, ALNT, CTS, KN, ROG | $1.4-3.7B caps, single-digit to ~25% growth, vol 60-75%. 5x math fails. P ≤ 3% |
| CAMT, ACLS, VECO | $2.3-4.0B caps. 5x math fails. P ≤ 3% |
| ACMR | Main operations in mainland China (ACM Shanghai). Fails the China screen in spirit |
| ASYS | $202M. Revenue ~$22M/q (+14%), thin OI. P ≈ 4% |
| INTT | $149M (band edge). Revenue $35M/q. P ≈ 4% |
| AIP | $906M. TTM OI −$43M. 5x = $4.5B. P ≈ 4% |
| SILC | $249M Israeli 20-F filer (no quarterly XBRL). OM −10%. P ≈ 4% |
| QUIK, OPTX, GSIT | Sub-$300M, tiny revenue ($5-9M/q), losses or breakeven. P ≈ 3-4% |
| CLFD | Revenue −4%. P ≈ 2% |
| LPTH | Mostly defense IR optics, not AI-DC. P ≈ 5% (out of lens) |
| MEI | Auto decline, $310M debt, OI around zero. Data-center power is a sub-segment. P ≈ 4% |
| AMSC, LMB, CECO, AGX, PLPC | Grid/MEP/construction. 5x math fails. P ≤ 3% |
| PLAB | Cheap (net cash ~$673M vs $1.15B cap) but revenue flat. P ≈ 2% |
| SKYT | Acquired by IonQ, closed 2026-07-31 ([Quantum Insider](https://thequantuminsider.com/2026/07/31/ionq-completes-skywater-acquisition-quantum-manufacturing/)) |
| TSSI, ALMU, SODI | Below the $150M band ($132M, $103M, $72M) |
| LWLG | Pre-revenue (hard exclusion) |
| APLD, WULF, CIFR, IREN | AI-DC developers/neoclouds: outside the supply-chain lens and heavily levered (APLD debt ~$6.5B per yfinance; CIFR LT debt $5.45B; WULF LT debt $3.06B, all SEC/yfinance). Deeply negative OI. Contracted leases do not cover a 5x of the equity. P ≈ 6-8% |
| SMCI, VICR, AAON, FORM, TTMI, AMKR, SITM, SMTC, LITE, COHR, CIEN, CRDO, ALAB, FN, MOD, POWL, IESC, VIAV | Above the $5B cap band on 2026-12-09 (yfinance) |
| FOIL, DQ, SIMO | China/HK-domiciled per yfinance: hard exclusion |

## Sources
- IBKR price snapshots, 2026-12-09 18:41-18:42 UTC: conids AAOI 135423662, BW 374627687, ICHR 258298726, AXTI 4726868, POET 547618418.
- yfinance 1.8 (screen, `Ticker.info`, history, quarterly statements), 2026-12-09.
- SEC XBRL companyfacts and submissions: AAOI CIK 1158114, AXTI 1051627, POET 1437424, BW 1630805, ICHR 1652535, UCTT 1275014, MXL 1288469, NVTS 1821769, AEHR 1040470, APLD 1144879, and others as listed in the funnel.
- SEC filings:
  - AAOI: 8-K Ex.99.1 2026-11-05 (0001683168-26-008351); 10-Q 2026-11-05 (0001437749-26-035282); 8-K 2026-11-12 (0001683168-26-008616); 424B5 2026-11-17 (0001104659-26-129051).
  - BW: 8-K Ex.99.1 2026-11-09 (0001630805-26-000080); 8-K 2026-11-05 (0001104659-26-123442).
  - ICHR: 8-K Ex.99.1 2026-11-02 (0001652535-26-000076).
  - AXTI: 8-K Ex.99.1 2026-10-29 (0001437749-26-033941); 8-K 2026-10-28 (0001213900-26-113058).
  - POET: 6-K Ex.99.1 2026-11-16 (0001171843-26-007469), 2026-11-02 (0001171843-26-007019), 2026-10-16 (0001171843-26-006677).
- Web: [IBTimes, SOX −12.25% day](https://www.ibtimes.com/semiconductor-stocks-plunge-ai-spending-concerns-3809509); [MarketWatch via Morningstar, $2.3T weekly chip wipeout](https://morningstar.com/news/marketwatch/20261120526/chip-stocks-see-23-trillion-weekly-wipeout-as-panic-grips-the-ai-trade) (headline only, page 403); [Trefis on AAOI 2026-11-18](https://www.trefis.com/articles/626131/how-far-could-applied-optoelectronics-stock-fall/2026-11-18); [Seeking Alpha on AAOI Q3](https://seekingalpha.com/news/4518317-applied-optoelectronics-stock-tanks-amid-soft-datacenter-revenue-weak-q4-outlook); [Investing.com on AXT permits](https://m.investing.com/news/stock-market-news/axt-stock-falls-after-lowering-q2-revenue-guidance-on-export-challenges-93CH-4130092?ampMode=1); [Quantum Insider on IonQ/SkyWater close](https://thequantuminsider.com/2026/07/31/ionq-completes-skywater-acquisition-quantum-manufacturing/).
- Calibration: own computation on `05_calibration/px_monthly.pkl` + `01_screen/data/universe_raw.csv` (this run).
