# Discovery lens: Insider buying and founder-owners

Run date: 2026-12-09. Universe: US-listed, $150M-$5B. Every figure below comes from a tool call made in this run: SEC EDGAR (Form 345 insider data sets, Form 4 XML, XBRL companyfacts, 10-Q and 8-K documents), yfinance 1.8, the IBKR snapshot, OpenInsider, or web search. Each figure carries its source. Anything not verified is marked UNVERIFIED and left out of the math.

## Bottom line

**No name in this lens gets anywhere near P5_touch > 50%. The best is about 14%.** Insider buying is real but weak evidence. Studies of open-market purchases find a few percentage points a year of abnormal return, not the 2.5x+ expected 5-year multiple a 50% touch probability needs. (For a fairly priced stock, Doob's maximal inequality caps P(touch 5x) at E[S_T]/5S_0. A 50% touch therefore needs an expected 5-year multiple above 2.5x, and that is only the upper bound.) None of the clusters found comes with contracted revenue, an asset floor or an approved product ramp that supports 5x on conservative numbers.

The lens still surfaces a useful group: **founders and large holders buying their own stock after a 70-80% drawdown.** These have the highest touch probabilities of the 70+ names checked:

| Rank | Ticker | Insider signal (verified Form 4) | Price (IBKR, 2026-12-09 ~19:07 UTC) | 5x target | 24-month high | P5_touch_quick |
|---|---|---|---|---|---|---|
| 1 | UPST | Co-founder/CEO Paul Gu: 4 buys, $4.12M; co-founder Dave Girouard: $0.95M | $17.12 | $85.60 | $88.77 (2025-02-12) | **0.14** |
| 2 | GLXY | Founder/CEO Mike Novogratz: $21.7M in 5 weeks; CFO and 2 directors also bought | $10.48 | $52.40 | $42.86 (2025-10-21) | **0.12** |
| 3 | FUN | Director Rehan Jaffer (H Partners): $40.7M (3.70M sh) since 2026-11-06; CEO, Exec Chair and CLO also bought | $10.72 | $53.60 | $49.64 (2024-12-26) | **0.10** |
| 4 | CTEV | Ares (10% holder): ~$9.1M; CEO $0.45M | $21.54 | $107.70 | $72.58 (2025-08-26) | **0.08** |
| 5 | STUB | 2 directors: $3.55M; founder-CEO Eric Baker | $5.04 | $25.20 | $22.00 (2025-09-17) | **0.08** |

## Outside-view anchor, and the conditional anchor used here

- Unconditional (CIO file `05_calibration/base_rates.json`): P(touch >= 5x in 60 months | start cap $150M-$5B) = 2.8%-7.9%, typical ~6%.
- **Conditional anchor, computed in this run** from the same price file (`05_calibration/px_monthly.pkl`, 7 start dates 2011-12 to 2021-06, start cap $150M-$5B, n = 10,459 stock-windows). Survivors only, so biased up:

| Start condition | n | touch >= 5x |
|---|---|---|
| all | 10,459 | 6.1% |
| price <= 25% of trailing-24m high | 239 | 29.7% (16% to 48% across windows) |
| price 25-40% of 24m high | 361 | 18.8% |
| price 40-60% of 24m high | 908 | 10.7% |
| trailing-12m vol >= 80% | 855 | 14.3% |
| price <= 30% of 24m high and vol >= 60% | 256 | **29.3%** |

- The deep-drawdown rows have the worst survivorship bias. The sample only contains stocks still listed today above $150M, so the deep-drawdown names that failed, were delisted, or shrank below $150M are missing, and almost none of them would have touched 5x. I assume roughly half of each deep-drawdown cohort is missing. That gives a haircut of x0.45 and a **drawdown/high-vol anchor of about 13%** for the five candidates (all at 23-30% of their 24-month high, realised vol 71-146%). Every chain below starts from this 13% and states each adjustment.

## Search funnel

| Step | Source | Result |
|---|---|---|
| 1 | SEC Form 345 insider data sets 2026Q2 + 2026Q3 (sec.gov/files/datastandardsinnovation/.../2026q2_form345.zip, 2026q3_form345.zip). Code P, trade date 2026-06-09 to 2026-09-30 | P transactions parsed |
| 2 | OpenInsider screener, purchases filed 2026-10-01 to 2026-12-09, value >= $10k | 1,918 purchase rows |
| 3 | Combined; rule: >= 3 distinct insiders OR a single purchase >= $1M | 619 tickers |
| 4 | Intersected with a yfinance screen of US-listed equities at $150M-$5B (3,153 names); removed the ALREADY EXAMINED list | 290 tickers |
| 5 | Removed IPO allocations booked as code P (e.g. ASPE, BRVE, ATTO, BLSM, KARD, BBTX, ADRX, PBLS, SCTX, WWB, DPC), closed-end funds/BDCs (FINS, TYG, CCD, ARDC, PSEC...), banks/REITs/insurers (the ~60 bank clusters such as FCBM, CLBK, FSBC), SPACs (PNAQ, CAES, MTAK) and China/HK names (UXIN, PRE) | ~70 operating companies |
| 6 | Founder-owner screen: yfinance pctheldinsider >= 15% and quarterly revenue growth >= 25%, $150M-$5B | 174 names; ~30 operating names checked |
| 7 | Quantitative check (yfinance price, cap, revenue, margins, cash, debt, 2-year high, realised vol) | 74 names. Deep-dived (SEC XBRL, 10-Q/8-K, Form 4 XML, IBKR): UPST, GLXY, FUN, CTEV, STUB, VISN, COUR, TROX, OPTU |

Every insider purchase cited for the five candidates was re-verified against the Form 4 XML on EDGAR. Values below are from the Form 4s.

---

## Candidate 1: Upstart Holdings (NASDAQ: UPST). Founders buying after an 80% drawdown

**Insider evidence (Form 4 XML, EDGAR).** CEO and co-founder Paul Gu bought 50,000 shares in each of four open-market purchases: 2026-09-10 @ $25.55, 11-11 @ $20.57, 11-16 @ $19.00 and 11-19 @ $17.20. Total $4.12M (accessions 0001832812-26-000010/-012/-014/-016); he holds 120,000 directly after the last buy. Co-founder and director Dave Girouard bought 60,000 @ $15.85 on 2026-11-20 ($0.95M; 0001832805-26-000011) and holds 9,041,340 directly, about 9.1% of shares outstanding, so this is below the 15% founder test. The lens qualifies it on single purchases of $1M or more. Neither buy is large relative to their holdings: Girouard's is about 0.6% of his stake by value.

| Item | Value | Source |
|---|---|---|
| Price | $17.12 last; 52w range $15.54-$52.10; 30-day hist. vol 71% | IBKR conid 460492620, 2026-12-09 19:08 UTC |
| Shares / market cap | 98.91M sh (2026-09-30) -> **$1.69B**. Q3-26 weighted diluted shares 125.4M (includes convertible notes) | Q3-26 8-K Ex.99.1 (0001647639-26-000083); XBRL |
| TTM revenue | **$1,339.5M** (FY25 $1,043.9M - 9M25 $747.8M + 9M26 $1,043.4M) | XBRL companyfacts |
| Growth | Q3-26 revenue $370.5M, **+34% YoY**; originations $4.1B, +44%; fee revenue $364M, +41% | 8-K Ex.99.1 |
| Margins | No GAAP gross margin (marketplace lender); contribution margin 60% (non-GAAP). GAAP operating margin TTM 4.6% ($62.0M); Q3-26 9.7%; adj. EBITDA Q3 $89.3M (24%) | XBRL; Ex.99.1 |
| Guidance (cut 2026-11-03) | FY26 total revenue ~$1.35B (cut); fee revenue ~$1.32B (raised); adj. EBITDA ~$260M | Ex.99.1; web (stockstory, TIKR) |
| Cash / debt | Cash $461.5M (+ restricted $667.0M); borrowings $2,027.3M (convertible notes plus funding facilities); loans on balance sheet $940.7M; equity $887.4M | Ex.99.1 balance sheet 2026-09-30 |
| 3-yr share CAGR | 85.06M (2023-11-01) -> 98.91M (2026-10-27) = **+5.2%/yr** | XBRL dei |

**Catalysts.** Q4-26/FY27 guidance (~Feb 2027, UNVERIFIED date). Fed rate path and consumer-credit performance, because funding-partner appetite drives originations. Secured products (auto/HELOC) reached positive contribution margin in Q3-26, a quarter ahead of target.

**5-year 5x math.** Target $85.60, about $9.4-10.7B of equity on 110-125M diluted shares. Path: originations compound about 25%/yr (vs +44% now), so 2030-31 revenue is about $3.3B. Adj. EBITDA margin of 25% (24% in Q3-26) gives about $825M. At 12-13x EV/adj. EBITDA, EV is about $10-10.7B, and with corporate net debt roughly offset that is about $85-95/share. Input plausibility: the growth is plausible but needs a benign credit cycle. The margin is plausible. The multiple is moderate for Upstart, which traded far richer in 2021 and early 2025. **The target is essentially the Feb-2025 high ($88.77), so the stock has been there inside the last 24 months.** That reflexivity is the main source of touch probability.

**P5_touch_quick chain.** Drawdown/high-vol anchor 13%. x1.10 for the founder cluster (4 CEO buys at falling prices plus a co-founder buy, but small relative to their holdings). x1.10 for the business still growing 34% and GAAP-profitable. x0.90 for credit-cycle and funding risk (the guidance cut came from defaults and rates) and convert dilution. Result: about 14%. **P5_touch_quick = 0.14.**

**Red flags.** Funding depends on partners' risk appetite. Balance-sheet loans and $2.0B of borrowings. Convertible dilution (125M diluted vs 98.9M basic). Guidance cut 2026-11-03. Consumer-credit downturn risk. Founder buys are small relative to their wealth.

---

## Candidate 2: Galaxy Digital (NASDAQ: GLXY). Founder-CEO buying, with a contracted AI data-centre lease

**Insider evidence (Form 4 XML).** Mike Novogratz bought 760,000 Class A shares on 2026-11-05 at $12.69-13.63 ($9.86M; 0001380615-26-000013). He then bought 415,000 @ ~$11.73 on 11-20 ($4.87M; -000016), 86,913 @ $10.99 on 11-25 ($0.96M; -000018), 202,000 @ $9.92 on 12-07 ($2.00M; -000022) and 406,087 @ $9.89 on 12-08 ($4.02M; -000025). **Total $21.7M; direct Class A holding now 1.87M.** His main economic stake is in Class B/LP units; the percentage is UNVERIFIED, so the 15% founder test is not confirmed. The CFO (Paquette) bought $0.27M on 11-25. Director Deason bought 6 times ($0.30M); director Bandrowczak bought $0.10M.

| Item | Value | Source |
|---|---|---|
| Price | $10.48; 52w $9.54-$36.10; 30-day hist. vol **146%** | IBKR conid 784233662, 2026-12-09 19:09 UTC |
| Shares / cap | Class A 189.14M + Class B 196.60M = 385.74M (2026-11-06) -> **$4.04B** total-equity value (Class A float only $1.98B) | 10-Q cover (0001859392-26-000112) |
| Revenue | Q3-26 $8,057M, -72% YoY. This is gross digital-asset sales and not meaningful. Data-centre operator revenue $9.9M in Q3 (10-Q table). The CEO said Helios Phase I leasing runs at about $80M/quarter (web: earnings call transcript) | 10-Q MD&A; webull transcript |
| Profitability | Q3-26 adj. EBITDA $455M; net income $323M (web summaries of the 2026-10-27 release). GAAP margins not meaningful on gross-sales revenue | finviz/techflow, UNVERIFIED vs primary |
| Cash / debt | Cash $1,324.8M (plus stablecoins $812M and US Treasuries $2,756M); notes payable $6,748M (current $441M + non-current $6,307M, up from $2,433M); loans payable $210M; total equity $2,991M including NCI $1,077M | 10-Q balance sheet 2026-09-30 |
| Commitments | **$3,158.9M of outstanding Helios construction commitments** | 10-Q note 15 |
| 3-yr share CAGR | N/A (reorganized and Nasdaq-listed May 2025). A+B 391.1M (2025-12-31) -> 385.7M (2026-11-06), so -1.4%, with a $200M buyback | 10-Q |

**Catalysts.** Helios Phase II data halls begin delivering in Q2-2027 (web; the release says construction is funded). Further CoreWeave capacity: total commitment of 800 MW gross per one report, UNVERIFIED. The crypto cycle. Buybacks ($200M authorisation per web).

**5-year 5x math.** Target $52.40, about $20.2B of equity, which is 22% above the 24-month high. Helios: Phase I runs at about $320M/yr for 133 MW of critical IT, about $2.4M per MW-yr (derived). If roughly 526 MW of IT load is eventually leased (UNVERIFIED), rent is about $1.26B/yr. At 85% NOI and 16x that is about $17B gross, less project debt (already $6.3B non-current and rising), so Helios equity is about $9-11B. The digital-asset, trading and asset-management business carries about $3B of book equity and maybe $4-8B of value in a crypto bull market. **Bull sum: $13-19B, about 3.3-4.7x.** A 5x needs all of Helios built and leased, more power capacity monetised, and a crypto bull market together. The 146% volatility is the main reason a 5x touch is still possible.

**P5_touch_quick chain.** Anchor 13%. x1.10 for a large, repeated founder purchase ($21.7M). x1.10 for contracted CoreWeave rent already flowing. x0.80 because the target is above any price in the last 24 months, plus project leverage, $3.2B of commitments, CoreWeave concentration and crypto-beta drawdowns. Result: about 12.6%. **P5_touch_quick = 0.12.**

**Red flags.** Heavy and rising project debt. Single-tenant concentration (CoreWeave). Earnings are crypto-dependent. Dual-class (Class B) control. Third-party summaries of Q3 figures conflict (revenue $8.06B vs $8.69B), so this file uses the 10-Q.

---

## Candidate 3: Six Flags Entertainment (NYSE: FUN). Activist director buying $41M of a levered equity

**Insider evidence (Form 4 XML, filer = issuer CIK 1999001).** Director Rehan Jaffer, founder of H Partners, which joined the board after the May-2026 annual meeting per web. He bought 700k @ $10.00 on 11-06, then on 15 more days through 2026-12-04, at $10.00-12.05. **Total $40.7M (3.70M sh); his holding rose from 4.9M to 8.60M shares (8.4% of 102.3M).** Accessions 0001999001-26-000113/-119/-121/-124/-127/-129. On 2026-11-06 Exec Chair Haddrill bought $0.09M (-000111) and CLO Bennett $0.05M (-000109). CEO Reilly bought $0.25M on 08-12 (0001671356-26-000005). That is 4 distinct insiders.

| Item | Value | Source |
|---|---|---|
| Price | $10.72; 52w $6.68-$26.26; 30-day hist. vol 95% | IBKR conid 712108704, 2026-12-09 19:08 UTC |
| Shares / cap | 102.31M (2026-10-30) -> **$1.10B** | XBRL dei |
| TTM revenue | **$2,913.7M**. Q3-26 $1,173.1M, **-11.0% reported** (8 parks sold or closed), **+1.4% same-park**; 9M -7.6% reported, +2.8% same-park | XBRL; Q3 release (8-K Ex.99.1, 0001999001-26-000103) |
| Adj. EBITDA | TTM **$778.7M** (reported); 9M-26 same-park +10.7%. Q4-26 same-park guide $140-150M vs $167M (weather, Six Flags Over Georgia ride incident) | Q3 release |
| Margins | Adj. EBITDA margin 26.7% TTM. GAAP operating margin -18.8% TTM (-$548M, including a $687.7M Q3 impairment). Gross margin not meaningful (COGS is only food/merchandise, 8.5% of revenue) | XBRL; release |
| Debt / cash | Total debt $4,906M; cash $267.9M; **net debt $4,656M (6.0x TTM adj. EBITDA)**; liquidity $1.06B; 9M operating cash flow $498.5M (+36.5%); FY26 capex guide $350-375M | Q3 release |
| EV | about $5.75B, or 7.4x TTM adj. EBITDA | computed |
| 3-yr share CAGR | N/A (Cedar Fair / Six Flags merger, Jul-2024). 100.28M (2024-08-02) -> 102.31M = +0.9%/yr | XBRL dei |

**Catalysts.** FY26 results and 2027 outlook (~Feb 2027, UNVERIFIED date). Season-pass sales into 2027: 3.7M passholders expected, flat to slightly up. Ride-safety review after the October incident. Possible further asset sales (7 parks already sold to EPR). Activist influence through the board seat.

**5-year 5x math.** Target $53.60, $5.48B of equity. If FCF of about $200-250M/yr takes net debt to about $3.6B by 2030-31, the required EV is $9.1B, which is **$1.0B of adj. EBITDA at 9x or $0.91B at 10x**. That is +17-28% from $779M, or 3-5%/yr. Bear/base case: EBITDA flat at about $780M, 8x, net debt $4.2B, giving about $20/share (1.9x). The bull case needs merger-era EBITDA targets finally delivered on a portfolio now 8 parks smaller, plus a rerating to historical 9-10x. Operating leverage on a 6x-levered equity makes 5x arithmetically reachable. Attendance is flat and reported revenue is shrinking.

**P5_touch_quick chain.** Anchor 13%. x1.15 for a very large, repeated activist-director purchase near the lows (~$40.7M) plus 3 other insiders. x0.70 for 6.0x leverage, falling reported revenue, the Q4 guide-down, the safety incident, and a target above the 24-month high. Result: about 10.5%. **P5_touch_quick = 0.10.**

**Red flags.** 6.0x net leverage and about $376M/yr of interest. Repeated large impairments ($1.52B in Q3-25, $688M in Q3-26). Weather and consumer exposure. A ride-safety incident with litigation risk.

---

## Candidate 4: Claritev (NYSE: CTEV). Ares adding to a highly levered equity stub

**Insider evidence (Form 4 XML).** Ares Management LLC, a 10% owner, filed the same trades under two entities; de-duplicated they are 70,834 sh on 10-23/26 at about $23.5-24.1 ($1.68M), 115,579 sh on 11-09/10 at $24.42-26.14 ($2.94M), 13,587 sh on 11-11 @ $28.73 ($0.39M) and **200,000 sh on 12-02 @ $20.50 ($4.10M)**. Total about **$9.1M**; Ares holding 2,263,105 (13.3%). Accessions 0001104659-26-119177, -126281, -128661, -134821. CEO Travis Dalton made 5 purchases (3 filings) totalling $0.45M (0001628280-26-059472, -073944; 0001841409-26-000009). The single $4.1M purchase meets the >= $1M criterion.

| Item | Value | Source |
|---|---|---|
| Price | $21.54; 52w $11.51-$44.15; 30-day hist. vol 114% | IBKR conid 728168227, 2026-12-09 19:06 UTC |
| Shares / cap | 17.07M (2026-11-02) -> **$368M** | XBRL dei |
| TTM revenue | **$1,017.0M** (FY25 $965.4M - 9M25 $718.9M + 9M26 $770.5M). Q3-26 $268.3M, **+9.1% YoY** | XBRL |
| Margins | GAAP operating margin TTM 4.2% ($43.1M); Q3 7.7%. Net loss -$61.8M in Q3 (interest burden). Gross margin not reported in XBRL (yfinance 72.8%). EBITDA ~$542M per yfinance (UNVERIFIED vs company) | XBRL; yfinance 2026-12-09 |
| Cash / debt | Cash $10.1M; long-term debt $4,649M + current $14.7M | XBRL 2026-09-30 |
| 3-yr share CAGR | 649.49M (2023-10-30), adjusted for the 1-for-40 reverse split to 16.24M, -> 17.07M = **+1.7%/yr** | XBRL dei |

**Catalysts.** Revenue reacceleration (9M +7.2%, Q3 +9.1%) and the Q4-26 print (~late Feb 2027, UNVERIFIED). Future refinancing and deleveraging. The stock ran from $6.02 (2024-12-20) to $72.58 (2025-08-26) once already (yfinance), which shows how reflexive the equity is.

**5-year 5x math.** Target $107.70, $1.84B of equity. If debt stays about $4.65B (FCF is thin after interest), the required EV is $6.5B: **about $720M of EBITDA at 9x**, vs ~$542M (yfinance) = +33%, or about 6%/yr. That is achievable only if the revenue growth (+7-9%) converts to EBITDA at a high incremental margin and no further dilutive refinancing occurs. At 8.6x leverage, small EBITDA misses can wipe the equity.

**P5_touch_quick chain.** Anchor 13%. x1.10 for a 10% holder buying repeatedly, with a $4.1M purchase at the recent low, plus the CEO. x0.55 for 8.6x leverage, $10M of cash, persistent GAAP net losses, and a target above the 24-month high. Result: about 7.9%. **P5_touch_quick = 0.08.**

**Red flags.** Leverage. Interest likely around $90-95M/quarter (inferred from the net-loss gap, UNVERIFIED). Ares's buying may protect a broader debt-plus-equity position. Customer concentration (payers). A history of a near-wipeout.

---

## Candidate 5: StubHub (NYSE: STUB). Founder-led, broken IPO, directors buying

**Insider evidence (Form 4 XML).** Director Sameer Bhargava bought 282,500 @ $5.31 on 2026-11-13 ($1.50M; 0001628280-26-074602). Director Andrew Raab bought 200,000 @ $5.28 on 11-13 and 200,000 @ $4.96 on 11-16 ($2.05M; -074600). Total $3.55M. Founder, Chairman and CEO Eric Baker's ownership is UNVERIFIED.

| Item | Value | Source |
|---|---|---|
| Price | $5.04; 52w $4.46-$16.60; 30-day hist. vol 74% | IBKR conid 814089479, 2026-12-09 19:09 UTC |
| Shares / cap | Class A 357.43M + Class B 24.75M = 382.18M (2026-09-30) -> **$1.93B** | Q3 8-K Ex.99.1 (0001628280-26-072769) |
| TTM revenue | **$1,970.2M**. Q3-26 $502.0M, **+7.2%**; 9M +17.4%; GMS $2.62B, +7% | XBRL; Ex.99.1 |
| Margins | GAAP operating margin TTM 3.0% ($59.9M); Q3 8.4%. Adj. EBITDA Q3 $124.1M (25%, +84%). FY26 adj. EBITDA guide $400-420M (reiterated). Gross margin not in XBRL (yfinance 83.8%) | XBRL; Ex.99.1 |
| Balance sheet | Cash $1,167M, **but payments due to buyers and sellers are $861M**. Long-term debt $1,298M (maturities extended 3.5 years in Oct-2026). **Redeemable preferred liquidation preference $736M**, senior to common. Net leverage 2.5x per company | Ex.99.1 balance sheet |
| EV | about $3.66B (cap + debt + preferred - cash + seller payables), about 8.9x FY26 adj. EBITDA guide midpoint | computed |
| Share count | N/A for 3 years (IPO Sep-2025). Class A+B 346.07M (2025-12-31) -> 382.18M (2026-09-30) = **+10.4% in 9 months** (vesting of IPO RSUs) | Ex.99.1 |

**Catalysts.** FY26 results and the first FY27 guide (~Mar 2027, UNVERIFIED). The 2026 FIFA World Cup demand is already in the 2026 numbers. Preferred redemption and deleveraging. The CFO departs in January 2027 (web: ticketnews).

**5-year 5x math.** Target $25.20, about $9.6B of equity, plus about $1.0B of net debt including seller float and $0.74B of preferred, so EV is about $11.4B. That is **$760M of adj. EBITDA at 15x or $950M at 12x**, vs $410M guided: 13-18%/yr EBITDA growth for 5 years plus a rerating to the top of ticketing peers. GMS growth is +7%. The target is above the post-IPO high of $22.00.

**P5_touch_quick chain.** Anchor 13%. x1.05 for the director cluster ($3.55M, 2 people). x1.05 for the founder-CEO, the 84% adj. EBITDA growth and falling leverage. x0.60 because the target is above the all-time high, plus SBC dilution (+10% in 9 months), the senior preferred, and the CFO exit. Result: about 8.6%. **P5_touch_quick = 0.08.**

**Red flags.** Heavy SBC dilution. Preferred stock ahead of common. Cash is mostly customer float. Q3 free cash flow swung sharply negative (web). Regulatory scrutiny of ticket fees. Two-class structure.

---

## Checked and rejected (one line each)

| Ticker | Reason |
|---|---|
| VISN | CommScope remainder after the CCS and RUCKUS sales. Paid $16.50/sh of distributions in 2026 ($1.50 paid 2026-11-06), so on an adjusted basis it is **not depressed**: yfinance adjusted 24m low $0.61 (Apr-2025), high $5.34 (Jun-2026). Now $4.05 (IBKR), cap $824M (203.58M sh), cash $683M on 9/30 less about $305M distribution, no debt; Aurora segment Q3 revenue $319.7M (-5.4%), FY26 adj. EBITDA guide $180-200M, so EV/EBITDA is about 2.7x. 4 insiders bought $1.25M (Watts $1.03M). Cheap, but 5x ($20.25) needs about $3.8B of EV, or 20x EBITDA. P5 ~5% |
| OPTU | Former Altice USA. 10% holder Neil Subin bought about $6M at $0.51-0.85. Debt $27.0B vs EBITDA $2.8B (yfinance), cap $292M. Company tendered for 120M sh at $2.50 in June-2026 and the stock is now $0.757 (IBKR). Restructuring/LME risk dominates. P5 ~7% |
| TROX | CEO, CFO, CCO and 2 directors bought, but only $0.32M in total. Two creditor groups hired restructuring advisers (WSJ 2026-11-17; company statement 11-18). Net leverage 10.5x, $3.2B debt. Equity wipe-out risk. P5 ~6% |
| BORR | Director Tor Olav Troim bought >$100M (SEC 2026Q2/Q3 + OpenInsider; $30.5M on 11-20 @ $3.38) plus CEO, COO and 2 directors. Strong signal, but 5x = $21.35 vs 24m high $6.61; debt $2.49B; revenue -5% (yfinance). P5 ~4% |
| COUR | 10% holder Pale Fire Capital bought ~$42.8M ($31.5M on 11-03 @ $3.76). After the Udemy merger: 253.3M sh, cash $670.6M, Q3 revenue $376.7M, operating loss -$28.9M (XBRL), EV about $300M (~0.2x sales). But revenue is roughly flat pro forma and edtech faces AI disruption; 5x needs ~2.8x EV/sales. P5 ~5% |
| GLOO | 4 insiders bought at $3.25-3.45; now $2.18; operating margin -47%, cash $17.5M vs burn (yfinance). Survival/dilution risk. P5 ~5% |
| BLND | 2 insiders bought $3.5M at $1.44-1.74; now $0.757; revenue flat +0.7%, operating margin -9% (yfinance). P5 ~6% |
| ATEC | CEO bought $1.01M @ $8.81, plus 3 more insiders; now $6.98; revenue +12.6%, operating margin -3%, debt $594M. 5x = $34.9, above the 24m high of $22.68. P5 ~5% |
| LUMN | CEO and 3 others bought ~$1.5M. 5x = $22.85 vs 24m high $11.83; debt $13.5B. P5 ~2% |
| PLBY | 10% holder Docler bought ~$10.3M at $1.05-1.34. Revenue $128M, debt $188M; 5x = $6.60, far above the 24m high of $2.71. P5 ~3% |
| PAMT | Moroun (10% holder) $31.2M single buy @ $9.56; trucking with operating margin -12%. P5 ~2% |
| FTK | Matt Wilks $34.3M single buy @ $26.01 (control group, likely a block/placement); cap $939M; 5x = $4.7B. P5 ~3% |
| KNOP | Director Seglem's purchases ($25.0M @ $20.00, $43.5M @ $20.88, $34.9M @ $12.50) are priced above the $10.10 common price. Not verified as open-market common purchases (likely preferred units or a block). Shipping MLP. Not pursued |
| LILA | John Malone and others bought ~$56M, but at two price tiers (~$5-9 and ~$20). Telecom with $9.0B debt; 5x = $51 vs 24m high $10.30. P5 ~2% |
| GSHD | Founder-CEO buying ($18.5M by 2 insiders). Cap $1.71B; 5x = $8.5B, needing a doubling of the 2025 peak multiple. P5 ~3% (insurance broker, not an underwriter) |
| BH, AVO, GIII, LRN, DOLE, ENR, CC, HOG, PVH, LKQ, FUL | Owner/insider buying in mature, low-growth businesses; 5x needs 3-4x their historical valuations. P5 <= 3% |
| ALM (founder screen) | Tungsten; revenue +382%, cash $1.15B, but cap $2.13B and the stock already fell from $24.41 to $7.47. No insider buying found. P5 ~5% |
| JOBY (founder screen) | Founder-led eVTOL, down ~70% in a year, revenue mostly non-core; certification-binary, close to the pre-revenue exclusion. Not pursued |
| PAYS, SEZL, CDRE, WLFC, NMAX, KPLT, EVC, RUM (founder screen) | Founder/insider >= 15% and growing, but either not depressed (PAYS near its 52w high), too large for 5x (SEZL $4.9B, CDRE $1.4B on 30% growth), or heavily levered/loss-making (WLFC debt $2.55B, KPLT $2.56B, RUM operating margin -96%). P5 <= 5% |
| FRMI, TMC, PCT, KDK | Insider buys exist, but these are pre-revenue or near-zero-revenue with large burn (hard-exclusion spirit) |
| QVCG | GoldenTree 3-insider cluster; already covered by the special-situations lens (P5 0.10) |
| Biotech IPO "purchases" (ASPE, BRVE, ATTO, ADRX, KARD, BBTX, LYEL, PEPG, ETRA...) | Code-P rows are IPO or private-placement allocations, not open-market buys; mostly single-asset biotech |
| ~60 bank clusters (FCBM, CLBK, FSBC, NPB...), BDCs, closed-end funds, REITs | Excluded by the lens rules |

## Why nothing reaches 50%

1. The best observable conditional pattern in this lens is deep drawdown plus high volatility plus founder buying. Even before the survivorship haircut, it touches 5x only about 29% of the time (16-48% by window). After a realistic haircut it is about 13%, and insider buying adds perhaps x1.1-1.2.
2. Every top candidate's 5x target sits at or above its 24-month high. Getting there needs reflexive rerating plus fundamental delivery (UPST, GLXY) or successful deleveraging of a 6-9x levered equity (FUN, CTEV).
3. None has a verifiable hard floor (net cash, contracted revenue or asset value) worth more than about 1.5-2x the current price. The CIO's >50% bar needs about 3-5x of that floor.

## Sources

- SEC Form 345 data sets 2026Q2/2026Q3: https://www.sec.gov/dera/data/form-345 (files `2026q2_form345.zip`, `2026q3_form345.zip`, downloaded 2026-12-09)
- OpenInsider screener (purchases, filed 2026-10-01 to 2026-12-09): http://openinsider.com/screener
- Form 4 XML, EDGAR (issuer CIKs 1647639 UPST, 1859392 GLXY, 1999001 FUN, 1793229 CTEV, 1337634 STUB, 1517228 VISN); accessions cited inline
- UPST Q3-26 release: https://www.sec.gov/Archives/edgar/data/1647639/000164763926000083/upst991prq32026.htm ; XBRL companyfacts CIK0001647639
- GLXY 10-Q Q3-26: https://www.sec.gov/Archives/edgar/data/1859392/000185939226000112/glxy-20260930.htm
- FUN Q3-26 release: https://www.sec.gov/Archives/edgar/data/1999001/000199900126000103/sixflags-exh991xq32026.htm
- STUB Q3-26 release: https://www.sec.gov/Archives/edgar/data/1337634/000162828026072769/q32026stubhubearningsrelea.htm
- CTEV XBRL companyfacts CIK0001793229
- VISN 10-Q Q3-26: https://www.sec.gov/Archives/edgar/data/1517228/000119312526448579/visn-20260930.htm ; Q3 release 0001193125-26-448564 Ex.99.1
- IBKR get_price_snapshot, 2026-12-09 19:06-19:09 UTC (conids 460492620, 784233662, 712108704, 728168227, 814089479, 137407031, 280153137)
- yfinance 1.8 (quotes, 2-year histories, info fields), 2026-12-09
- Web: [24/7 Wall St on UPST insider buys](https://247wallst.com/investing/2026/11/24/upstarts-ceo-keeps-buying-the-stock-and-now-its-co-founder-is-too/); [TIKR on the UPST guidance cut](https://www.tikr.com/blog/upstart-is-67-below-its-high-its-ceo-and-executive-chairman-just-bought-1-8-million-of-stock); [stockstory UPST Q3](https://stockstory.org/us/stocks/nasdaq/upst/news/earnings-call/upst-q3-deep-dive-macro-pressures-prompt-reduced-outlook-despite-strong-operational-execution); [Galaxy Q3 coverage (finviz)](https://finviz.com/news/408923/galaxy-digital-reports-323-million-q3-net-income-as-data-center-operations-expand); [Galaxy Q3 call transcript (webull)](https://www.webull.com/news/15820525528731648); [cryptobriefing on the Novogratz buy](https://cryptobriefing.com/novogratz-buys-galaxy-shares-stock-decline/); [Tronox company update (PCI)](https://www.pcimag.com/articles/115551-tronox-responds-to-creditor-restructuring-report); [Optimum tender final results](https://www.morningstar.com/news/business-wire/20260703555797/optimum-subsidiary-announces-final-results-of-tender-offer-for-shares-of-optimums-class-a-common-stock); [StubHub Q3 (ticketnews)](https://www.ticketnews.com/2026/11/stubhub-q3-2026-earnings-cash-flow-cfo/); [Six Flags board seat (streetinsider)](https://www.streetinsider.com/Board+Changes/Six+Flags+appoints+H+Partners+founder+to+board/26528700.html)
- Conditional base rates: computed in this run from `05_calibration/px_monthly.pkl` + `01_screen/data/universe_raw.csv` (scratch: /tmp/claude-0/s/834364320345/scratchpad/search/insider/cond_br.pkl)
