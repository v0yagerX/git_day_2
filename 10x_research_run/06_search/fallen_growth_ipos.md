# Discovery lens: fallen growth leaders and busted 2023-2026 IPOs

Run date: 2026-12-09. Lens: (a) IPOs and direct listings from 2023-2026 trading well below their IPO price, with revenue growth above 30% and improving margins; (b) former growth leaders down more than 70% from their 3-year high, with intact fundamentals, net cash and low dilution. Universe: US-listed, $150M-$5B. MNDY, OMDA, ANGX and the 41 already-examined tickers are excluded.

Every figure below comes from a tool call made in this run: SEC EDGAR (XBRL companyfacts, submissions, 8-K/6-K/10-Q/424B documents), the IBKR snapshot, yfinance 1.8, or web search. The source sits next to each figure. Anything not verified is marked UNVERIFIED and left out of the math.

## Bottom line

**No name in this lens comes anywhere near P5_touch > 50%. The best is about 12%.** All five candidates below sit at or modestly above the base rate for their price-behaviour class. That class is deeply fallen stocks with about 100% realized volatility, whose generic 5-year 5x-touch rate is about 10-12%, not the 6% headline rate. None shows the extraordinary, name-specific evidence that would be needed to reach 50%: no contracted revenue that alone supports 5x, no hard asset value at 5x the price, no forcing event.

| Rank | Ticker | Price (IBKR, 2026-12-09) | Mkt cap | P5_touch (honest) | One-line thesis |
|---|---|---|---|---|---|
| 1 | **INOD** (Innodata) | $31.10 | $1.07B | **~12%** | AI training-data vendor. Q3-26 revenue +53%, GAAP profitable, about $153M net cash. Down 75% from a $121.5 close (2026-06-04). Two customers are 73% of revenue and margins are compressing. |
| 2 | **HIMS** (Hims & Hers) | $13.88 | $3.25B | **~8%** | Former growth leader down 80%. Q3-26 revenue +49% (international +321% via acquisitions; US +21%). The 5x level (~$69) is about its Feb-2025 peak. GM fell 74%→57%, GAAP losses, net debt about $0.69B. |
| 3 | **ODD** (ODDITY Tech) | $13.03 | $0.61B | **~7%** | Down 83%. Earned $119M operating income in 2025, then revenue fell (FY26 guide -18.5%) after an ad-platform "account dislocation". Share count shrinking about 6%/yr; cash roughly equals the exchangeable notes. |
| 4 | **LIME** (Neutron Holdings) | $15.90 | $1.04B | **~7%** | July-2026 IPO at $25, now -36%. Revenue above $1B TTM (+20%), Q3 GAAP net income $44M, $418M cash and no funded debt. EV about 2.4x FY26 adjusted EBITDA guide. Lock-up release is happening now. |
| 5 | **MNTN** (MNTN Inc.) | $5.74 | $0.44B | **~6%** | May-2025 IPO at $16, now -64%. EV about $183M against FY26 adjusted EBITDA of $66-68M. Revenue turns negative in Q4-26 (guide -12 to -14% YoY); CEO and COO replaced. |

Why >50% is structurally out of reach for this lens:
1. **Volatility math.** For a fairly priced stock with ~100% volatility (all five have 1-year realized vol of 0.88-1.09, from yfinance daily data), the GBM probability of ever touching 5x in 5 years is ~20% (σ=1.0, μ=8%). With vol decaying to 60-70%, it is 14-16%. With the low drift typical of lottery-like stocks (μ=0, σ=0.7), it is ~12%. Getting above 50% needs a mispricing so large that the expected 5-year multiple is above 2.5x. No name here shows that.
2. **Fallen names fell for reasons that are still visible.** INOD has customer concentration and a program loss, HIMS a gross-margin collapse and leverage, ODD a revenue decline, MNTN a go-to-market breakdown, and LIME a lock-up overhang. The cheapest names (MNTN and LIME at about 2.5x EV/EBITDA; COUR at 80% net cash/cap) are cheap because growth stalled or turned negative, not because the market missed a 5x.
3. **The lens filters clash.** Names that pass "growth >30% and improving margins" (BLLN, RSI, LIF) are not down 70% or below their IPO price, and their 5x targets are $15-24B. Names that pass "down >70% with net cash" mostly have stalled growth (FVRR, UPWK, AI, RXST, COUR).

## Calibration added in this run (lens-specific priors)

Using `05_calibration/px_monthly.pkl` (same universe and survivorship bias as `base_rates.json`): quarterly start dates 2011-12 to 2021-09, start cap $150M-$5B, 60-month forward window. Observations overlap and are not independent.

| Condition at start | obs | names | touch ≥5x (raw, survivors) | touch ≥10x |
|---|---|---|---|---|
| all | 59,941 | 2,382 | 6.6% | 1.6% |
| price ≤30% of 36-m high (down ≥70%) | 3,203 | 556 | 26.4% | 9.3% |
| down ≥70% and start cap <$1B | 2,082 | 445 | 33.0% | 12.1% |
| down ≥70% and start cap $1-5B | 1,069 | 239 | 12.5% | 3.9% |
| down ≥70% and trailing vol >80% | 1,426 | 252 | 30.3% | 12.6% |
| down 50-70% | 4,765 | 1,049 | 14.1% | 3.8% |
| listed <3y and below 0.6x first price | 1,740 | 450 | 22.9% | 9.0% |
| trailing vol 80-120% | 2,615 | 385 | 21.7% | 7.8% |

**Caveat (very large):** the sample holds only names listed today at $150M-$10B. Fallen names that went bankrupt, were delisted, were bought out cheaply, or stayed below $150M are missing. Survivorship inflates the "down ≥70%" rows far more than the 6.6% average. I apply a 55-65% haircut (an assumption, UNVERIFIED), which gives a working prior of about **10-12%** for a sub-$1B, deeply fallen, ~100%-vol name and **about 6-8%** for a $1-5B one. This roughly matches the GBM cross-check above (12-16%) once you allow for low drift in high-vol stocks.

## Search funnel (what was actually scanned)

| Source | Query | Result |
|---|---|---|
| yfinance screener (region us; NMS/NYQ/NGM/NCM/ASE) | cap $150M-$5B AND (TTM revenue growth >25% OR quarterly >25%) | 687 names |
| Stage-1 universe (`universe_raw.csv`, 3,285 names, `firstTradeDateMilliseconds`) and monthly prices (`px_monthly.pkl`) | (a) first trade ≥2023-01-01 and >15% below first-month close: 105 names. (b) price ≤35% of 36-month high (monthly closes and 52w high): 287 names | 435 names with ADV ≥$0.8M enriched via `Ticker.info`; 26 China/HK-domiciled names dropped |
| SEC EDGAR enrichment (XBRL quarterly series, balance sheet, share counts, shelf/M&A filings) | 26 names: INOD, MNTN, HIMS, SOUN, COUR, LIME, NMAX, PRCT, AMPX, OFRM, LIF, IBTA, BLLN, ODD, VIA, MBLY, RSI, BBNX, AIP, UMAC, EQPT, ITG, EROC, RMIX, BRCB, WYFI, AVEX | Earnings releases read for INOD, MNTN, HIMS, ODD (including Q3-2023), OFRM, LIME; IPO prospectuses read for LIME and OFRM; INOD ATM 424B5 read |
| Known 2023-2025 IPO tickers checked by name | NAVN, KLAR, HNGE, KVYO, TTAN, FIG, CAVA, BIRK, LOAR, WAY (above $5B or not in band); GEMI, ETOR, FIGR, MIAX, BTGO (capital markets / crypto); VIA, PTRN, HTFL, CARL, SI, KMTS, CBLL, AMBQ, KRMN (at or above IPO-month levels) | none fit lens (a) |
| Look-through check | ACMR vs ACM Research (Shanghai) 688082.SS | see rejected table |

Names quantitatively checked: about 435 enriched, about 45 examined in detail.

---

## Candidate 1: Innodata (NASDAQ: INOD). Fallen AI-data leader, still growing above 40%

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | **$31.10** last (bid 30.90 / ask 31.12); yfinance close $30.99 | IBKR conid 4813508, ts 2026-12-09 19:24:38 UTC |
| 52w range / vol | 52w high $125.14 (IBKR); highest daily close $121.50 on 2026-06-04 (yfinance). 30-day HV 117%; 1-year realized 108% | IBKR misc_statistics / historical_vol; yfinance |
| Shares / mkt cap | 34,412,692 (cover, 2026-10-30), so **$1,070M** | 10-Q filed 2026-11-05 (dei) |
| TTM revenue | **$350.2M** (9M-26 $277.9M + Q4-25 $72.4M). TTM YoY **+46.9%**. Q3-26 $95.6M, **+52.9%**. FY26 guide "~42% or more" growth | XBRL; 8-K Ex-99.1 2026-11-05 |
| Gross margin | GAAP **41.5% TTM**, but Q3-26 37% vs 41% a year ago (adjusted 40% vs 44%) | Ex-99.1 reconciliation |
| Operating margin | **14.9% TTM** (9M-26 op income $41.4M = revenue - direct costs - S&A; Q4-25 $10.9M). Q3-26 9.1% vs 18.8% in Q3-25 (S&A $26.9M vs $13.7M). Adjusted EBITDA Q3 $17.7M (18.5%) | Ex-99.1 income statement; XBRL |
| Net income / OCF | 9M-26 NI $39.6M; 9M-26 OCF $80.5M, capex $7.7M | Ex-99.1 |
| Cash / debt | Cash $164.0M (about $153.7M net of customer prepayments); long-term obligations $11.3M. **Net cash about $153M** | Ex-99.1 balance sheet |
| 3-yr share CAGR | **6.2%/yr** (28.71M on 2023-10-27 to 34.41M on 2026-10-30; option exercises, SBC $19.9M in 9M-26) | XBRL dei |
| Concentration | One customer was 31% of Q3-26 revenue (56% a year ago); another was 43%. Over 9M-26 the two were 41% + 32% = 73% | 10-Q note, filed 2026-11-05 |
| Dilution overhang | **$300M ATM** (Goldman et al.) dated 2026-08-06, equal to 28% of the market cap. "No sales were made ... during the three months ended September 30, 2026" | 424B5 0001104659-26-092131; 10-Q |

**Catalysts and dates**
- Q4-26 / FY26 results: **2027-02-25** (Benzinga listing, web; FY25 results were filed 2026-02-26).
- Management stated on 2026-11-05: an additional ~$18M Q4 program with the new largest customer; five new hyperscaler programs, with ">$20 million of revenue from this customer in 2027" forecast; a verbal federal win of $5M/yr for 5 years "expected to sign by the end of the fourth quarter"; physical-AI and robotics pilots (one pilot is about $7M in 2027 if successful). A program "wind-down" at a large customer is expected to be replaced in Q1-27.
- New CEO (Rahul Singhal) took over in Q3-26 (8-K items 5.02, 2026-08-06 and 2026-09-15). The Q3 release was his first report.
- Why it fell (web, Zacks): adjusted EBITDA margin fell to 18.5% in Q3 from about 27.5% in Q2, a leading customer ended a sizable program, and 2026 EPS consensus was cut from $1.32 to $1.19.

**5-year 5x math** (target $155.50; diluted shares about 40M in 2031 at about 3%/yr from SBC and possible ATM use, so required equity is about $6.2B; with about $0.5B of 2031 net cash, required EV is about $5.7B)
- *Path A, fundamental:* FY26 revenue ≥ $357M (1.42 × FY25 $251.7M). 2031 revenue of about $1.4B (a **31% CAGR for 5 years**) at a 15% EBIT margin gives $210M EBIT at 27x, or $5.7B. Plausibility: **low-moderate**. AI post-training and evaluation demand is real and INOD has grown 13 straight quarters, but two customers are 73% of revenue, work is project-based and at-will, and gross margin is falling.
- *Path B, narrative spike:* in June 2026 the stock closed at $121.50 (about $4.2B equity) on roughly $360M run-rate revenue. Paying a similar EV/sales on about $600M of 2028 revenue would clear the target, which is only 1.24x the June-2026 peak. Plausibility: **moderate-low**. The reflexive bid has been demonstrated (3.1x from March to June 2026), and the ATM would supply stock into any such spike.
- Kill risks: the loss of either top customer, or labs insourcing data work or switching to synthetic data.

**P5_touch adjustment chain:** prior for a deeply fallen ~$1B name with ~100% vol: about 10% (survivor-adjusted table above; the GBM check gives 12-16%) → +3 pts for verified fundamentals (+53% growth, GAAP profitable, net cash 14% of cap, 6%/yr dilution) and a recent peak only 1.24x below the target → −1 pt for 73% two-customer concentration, margin compression and $300M ATM supply. **About 12%** (10x touch about 3%).

---

## Candidate 2: Hims & Hers Health (NYSE: HIMS). Former growth leader, 5x target about equal to its 2025 peak

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | **$13.88** last (bid 13.87 / ask 13.89) | IBKR conid 466188387, ts 2026-12-09 19:25:12 UTC |
| 52w range / vol | 52w high $39.77; highest close in 3 years $68.74 (2025-02-19, yfinance). 30-day HV 89%; 1-year realized 90% | IBKR; yfinance |
| Shares / mkt cap | 226,020,475 Class A + 8,377,623 Class V = 234.4M (2026-09-30), so **$3,253M** | 10-Q filed 2026-11-09 (balance sheet) |
| TTM revenue | **$2,869.5M**, TTM YoY **+29.8%**. Q3-26 $890.4M, **+48.6%** (US +21%, rest of world +321%, the latter acquisition-driven: Zava purchase agreement referenced in the 10-Q). FY26 guide $3.13-3.15B | XBRL; 8-K Ex-99.1 2026-11-09 |
| Gross margin | **63.8% TTM**; Q3-26 57% vs 74% | XBRL; Ex-99.1 |
| Operating margin | **-8.1% TTM** (Q1-Q3-26 op losses of $78M, $97M, $66M). FY26 adjusted EBITDA guide cut to $257-277M (8-9%) | XBRL; Ex-99.1 |
| Cash / debt | Cash $605.6M + ST investments $106.6M = $712.2M. 0% converts: $1.0B due 2030 + $402.5M due 2032 (carrying value $1,367.4M). **Net debt about $690M** (on principal) | 10-Q |
| 3-yr share CAGR | **3.6%/yr** (diluted weighted shares, 2023-09-30 to 2026-09-30) | XBRL |
| Speculative interest | Several 2x/3x single-stock products exist (HIMZ, HIMC, 3HIM, etc.) | IBKR contract search |

**Catalysts and dates**
- Q4-26 results about late Feb 2027 (Q4-25 was reported 2026-02-23). Q4 guide: revenue $875-895M, adjusted EBITDA $70-90M. Management is "intentionally pacing marketing spend ahead of several planned expansions to our platform in the fourth quarter".
- Convert maturities in 2030 and 2032. Conversion prices UNVERIFIED, so convert dilution is excluded from the math beyond a share allowance.

**5-year 5x math** (target $69.40; about 260M diluted shares in 2031 gives about $18.0B equity, plus about $0.7B net debt, so required EV is about $18.7B)
- *Path A:* 2031 revenue of $6.3B (15% CAGR from $3.14B) at a 17% adjusted EBITDA margin gives $1.07B at 17.5x, or $18.7B. Plausibility: **low**. It needs the EBITDA margin to double from 8.5% while GM is falling and the US business grows only 21%.
- *Path B:* a retail-driven re-rate back to the Feb-2025 peak, when TTM revenue was about half today's level. Plausibility: **low-moderate**. The reflexivity is proven, but the stock is now a levered, lower-margin, acquisition-assembled business.

**P5_touch adjustment chain:** prior for a $1-5B deeply fallen ~90%-vol name: about 7% → +2 pts because the target equals a prior peak, revenue has doubled since then, and there is a strong retail/leveraged-ETF bid → −1 pt for net debt, GM collapse, GAAP losses, compounding/regulatory exposure and an $18B required EV. **About 8%** (10x touch about 1.5%).

---

## Candidate 3: ODDITY Tech (NASDAQ: ODD). Fallen DTC growth leader with proven 2025 earnings power

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | **$13.03** last (bid 12.98 / ask 13.06) | IBKR conid 642846199, ts 2026-12-09 19:21:46 UTC |
| 52w range / vol | 52w high $45.47; highest close in 3 years $77.35 (2025-06-06, yfinance). 30-day HV 88%; 1-year realized 109% | IBKR; yfinance |
| Shares / mkt cap | Weighted basic 46.52M (Q3-26), so **about $606M** (yfinance mkt cap $600M) | 6-K Ex-99.1 2026-11-12 |
| Revenue | FY25 $809.8M (+25%). 9M-26 $523.4M vs $657.1M (**-20.3%**). TTM **$676.1M**. Q3-26 -2%. FY26 guide **about -18.5%**, Q4 guide -10 to -11% | XBRL (20-F); 6-K |
| Gross margin | 9M-26 68.7%; Q3-26 67.4% vs 71.6% | 6-K |
| Operating margin | FY25 14.7% ($118.8M). 9M-26 op loss $16.7M; TTM **about -2.2%**. Q3-26 +7.0%. FY26 adjusted EBITDA guide $32-34M (vs $150.8M in 9M-25) | XBRL; 6-K |
| Cash / debt | Cash $168.3M + marketable securities $392.3M = $560.7M; exchangeable notes (0%, due 2030) $538.0M carrying. **Net cash about $23M**. $350M credit facilities undrawn | 6-K balance sheet |
| 3-yr share CAGR | **-6.2%/yr** (weighted basic 56.4M Q3-23 to 46.52M Q3-26); $162.8M buybacks in 9M-26, $86M left on the 2026 plan | 6-K 2023-11-07 and 2026-11-12 |
| Domicile | Israel (R&D in Tel Aviv), foreign private issuer (20-F/6-K) | SEC submissions |

**Catalysts and dates**
- Q4-26 results about late Feb 2027 (Q4-25 6-K was 2026-02-25; the stock fell from $32.8 to $11.8 that month).
- "Working in close collaboration with our largest advertising partner to solve the IL MAKIAGE account dislocation" (6-K, 2026-11-11). Normalisation is the key unknown; its timing is UNVERIFIED.
- SpoiledChild is on track for ≥35% growth to about $350M in 2026. METHODIQ is adding prescription injectables and peptides in 2027.

**5-year 5x math** (target $65.15, below the 2025 closing high; about 42M shares by 2031 after buybacks gives about $2.7B equity; net cash about 0, so required EV is about $2.7B)
- 2031 revenue of about $1.0B (8.7% CAGR from the FY26 guide of about $660M; only 23% above FY25) at a 17% EBIT margin (FY25 was 14.7%) gives $170M at 16x, or $2.7B. Plausibility: **low-moderate**. The earnings power existed in 2025, but the flagship brand's customer acquisition still depends on one ad platform, and revenue is still falling.

**P5_touch adjustment chain:** prior for a sub-$1B deeply fallen ~100%-vol name: about 11% → +1 pt for a shrinking share count, a target below the prior peak, and SpoiledChild growth → −5 pts for the current revenue decline (-18.5%), EBITDA collapse (about -80%), an unresolved ad-platform dependency and Israel exposure. **About 7%** (10x touch about 1.5%).

---

## Candidate 4: Lime / Neutron Holdings (NASDAQ: LIME). Busted July-2026 IPO, profitable, 40% of cap in cash

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | **$15.90** last (bid 15.90 / ask 15.93) vs **IPO price $25.00** (424B4, 2026-07-02) | IBKR conid 897526971, ts 2026-12-09 19:24:29 UTC |
| 52w range / vol | 52w high $44.38 (IBKR). 30-day HV 102%; realized since IPO 88% | IBKR; yfinance |
| Shares / mkt cap | 65,339,948 (cover, 2026-10-31), so **$1,039M** | 10-Q filed 2026-11-12 (dei) |
| Revenue | Q3-26 $360.6M, **+19.6%**. 9M-26 $835.0M, **+23.4%**. TTM "exceeds $1 billion" (company); yfinance TTM $1,045M. FY26 guide $1.04-1.10B | XBRL (10-Q); 8-K Ex-99.1 2026-11-03 |
| Gross margin | 9M-26 **40.1%** vs 41.5%; Q3-26 44.6% vs 47.3% (falling) | XBRL |
| Operating margin | 9M-26 **5.8%** ($48.3M) vs 11.7% ($79.0M); Q3-26 17.9% vs 22.8%. Q3 net income $44M; FY26 adjusted EBITDA guide $253-255M; FY26 capex guide $172-177M | XBRL; Ex-99.1 |
| Cash / debt | Cash **$417.7M**; LongTermDebt 0 (converts settled by 2026-06-30). yfinance totalDebt $41.7M (likely leases), so **net cash about $376M** on a conservative basis | XBRL; yfinance |
| OCF | 9M-26 $163.9M vs $179.1M | XBRL |
| 3-yr share CAGR | n/a (listed July 2026) | |
| Lock-up | 160-day lock-up; "approximately 43.1 million shares" (excluding Uber's separate lock-up) become available on expiry, which falls about **2026-12-08** (computed from the ~2026-07-01 prospectus date) | 424B4 0001628280-26-046635 |

**Catalysts and dates**
- Lock-up expiry about 2026-12-08: an overhang equal to about 66% of the shares outstanding, being released now. The Uber lock-up has separate terms.
- Q4-26 guide: revenue $240-250M, adjusted EBITDA $43-45M. FY26 results about Feb-Mar 2027 (date UNVERIFIED).
- 8-K item 7.01 filed 2026-12-07 (content not reviewed).

**5-year 5x math** (target $79.50, 1.8x the 52w high; about 72M shares in 2031 gives about $5.7B equity; with about $1.0B of 2031 net cash, required EV is about $4.7B)
- 2031 revenue of $2.0B (13% CAGR from about $1.07B) at a 28% adjusted EBITDA margin gives $560M. Less capex of about 14% of revenue leaves $280M of EBITDA-capex, at 17x, or $4.7B. Plausibility: **low-moderate**. The growth needed is modest, but the multiple must rise from about 7.8x EV/(EBITDA-capex) today (EV about $620M vs FY26 EBITDA-capex about $80M) to about 17x, in a city-permit-dependent business whose margins are falling.

**P5_touch adjustment chain:** prior for a young, below-IPO, ~$1B name with about 90% vol: about 8% → +1 pt for verified GAAP profit, net cash 36-40% of cap and an EV/adjusted EBITDA of about 2.4x → −2 pts for the lock-up supply now, falling gross and operating margins, capex intensity, 20% growth (below the lens's 30%) and a target well above the all-time high. **About 7%** (10x touch about 1.5%).

---

## Candidate 5: MNTN (NYSE: MNTN). Busted 2025 IPO trading at about 2.7x EV/EBITDA

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | **$5.74** last (bid 5.70 / ask 5.72) vs **IPO $16.00** (2025-05-23) | IBKR conid 786172159, ts 2026-12-09 19:16:23 UTC; 10-Q note 1 |
| 52w range / vol | 52w high $13.60, low $4.34; highest close $31.47 (2025-08-05, yfinance). 30-day HV 224%; 1-year realized 107% | IBKR; yfinance |
| Shares / mkt cap | 62,879,081 Class A + 12,910,630 Class B = 75.79M (2026-10-30), so **$435M** | 10-Q cover, filed 2026-11-10 |
| TTM revenue | **$323.6M**, TTM YoY **+18.6%**. Q3-26 $80.3M, **+14.6%**. Q4-26 guide **$75-78M vs $87.1M (-10% to -14%)**. FY26 guide $311-314M | XBRL; 8-K Ex-99.1 2026-11-04 |
| Gross margin | **80.7% TTM** (Q3-26 79%) | XBRL; Ex-99.1 |
| Operating margin | **14.2% TTM** (Q3-26 op income $8.7M, 10.9%). FY26 adjusted EBITDA guide $66-68M; Q4 $8-10M | XBRL; Ex-99.1 |
| Cash / debt | Cash **$252.3M**, no borrowings, so **EV about $183M** | Ex-99.1 |
| OCF | 9M-26 $43.5M (vs $26.9M) | 10-Q |
| Buyback | $100M authorized through 2027-08-05 (23% of cap); **none executed** by 2026-09-30 | 10-Q |
| 3-yr share CAGR | n/a (IPO May 2025; pre-IPO convert and preferred conversions). UNVERIFIED | |

**Catalysts and dates**
- 2026-11-01: CEO Mark Douglas and COO replaced; board member Tony Weisman (ex-CEO of Digitas) became CEO, citing the need for "operational rigor". The CFO blamed Q3 on "unforeseen execution problems in our go-to-market organization" (8-K 2026-11-04).
- Q4-26 results about Feb 2027 (Q4-25 was 2026-02-10). Watch whether buyback execution starts.

**5-year 5x math** (target $28.70; about 85M shares in 2031 gives about $2.44B equity; with about $0.45B of 2031 net cash, required EV is about $2.0B)
- 2031 revenue of about $450M (7.5% CAGR from FY26) at a 30% adjusted EBITDA margin gives $135M at 15x, or $2.0B. Plausibility: **low**. The multiple is the cheap part, but the business is shrinking in Q4-26 and the Q4 EBITDA run-rate (about $36M annualised) is half the FY26 figure. A takeover at 5x (about $2.2B for a shrinking CTV platform) is implausible; a takeover at 1.5-2.5x is the realistic M&A range (judgment).

**P5_touch adjustment chain:** prior for a sub-$1B deeply fallen, very-high-vol name: about 11% → +1 pt for an EV of about 2.7x EBITDA, net cash at 58% of cap and the buyback authorization → −6 pts because revenue is turning negative, management turnover, a competitive CTV market, and a target that needs the stock back near its all-time high. **About 6%** (10x touch about 1%).

---

## Rejected (checked, did not make the cut)

| Ticker | Reason (figures from SEC XBRL/filings, IBKR or yfinance, all pulled 2026-12-09) |
|---|---|
| ACMR (ACM Research) | Holds a stake in ACM Research (Shanghai) (688082.SS, mkt cap CNY 129.9B, about $19.5B at 6.66 CNY/USD per yfinance) vs ACMR's own $2.7B cap. But almost all operations are in mainland China, so it fails the China screen in spirit (as ai_infra_semis also found). The look-through discount has been persistent, with no forcing event; ACMR's 2026 peak ($127) was a similar fraction of the subsidiary's value. |
| COUR (Coursera) | Net cash $775M (80% of a $962M cap). But the +44% TTM growth is the Udemy merger (Q3-26 $376.7M vs $194.2M), the op margin is -16% TTM, and the share CAGR is 20.6% (merger stock). 5x = $4.8B for a combined business with organic growth around 9-10% before the merger. P5 about 4% |
| OFRM (Once Upon a Farm) | Lens (a) fit by price: IPO at $18 (2026-02-09), now $11.17. Q3 +35%, but margins are worsening: GM 36.1% vs 42.1%, Q3 adjusted EBITDA -$1.0M. The Tractor Wheels recall cut the FY26 sales guide to $290-300M (from $327-335M) and the adjusted EBITDA guide to a $4.5-7M loss. P5 about 5% |
| SOUN (SoundHound) | Revenue +48%, but it completed a stock-funded acquisition (S-4 effective, closed 2026-09-04), filed an 8-K item 2.05 restructuring (2026-11-05), SBC is 36% of revenue, and OCF is -$118M. Fails low dilution |
| RSI (Rush Street Interactive) | Fundamentals are good (TTM revenue $1.47B +39%, op margin 10.9%, net cash $388M), but it is down only 62% from the July-2026 high, the 3-yr share CAGR is 20%, and 5x needs about $15B |
| BLLN (BillionToOne) | +47% Q3 growth, 10% op margin, but it trades above its IPO-month levels and the cap is $4.8B, so 5x would be $24B |
| VIA (Via Transportation) | About -12% vs the first-month close, +31% growth, but op margin -17% (flat) and a $3.5B cap |
| LIF (Life360) | +40% Q3 growth, 77% GM, but down only 63%, a $3.2B cap, and op margin 1.4% |
| PRCT (PROCEPT) | Down 72%, but growth is 18% and op margin -34% |
| AMPX (Amprius) | +83% Q3 growth, but GM 25%, op margin -32%, 3-yr share CAGR 19% |
| NMAX (Newsmax) | Q3 +52% was helped by midterm political advertising; TTM +23%; share-count CAGR 77% (Reg A conversion); covered by the insider lens |
| IBTA (Ibotta) | TTM growth 1.6%; op margin -2.7% |
| BRCB (Black Rock Coffee Bar) | Busted 2025 IPO (IPO price UNVERIFIED), growth 26%, GM 30%, FCF -$30M (store build), net debt |
| WYFI (WhiteFiber) | Op margin -39%, $330M convertible/short-term debt, share CAGR 24% |
| EQPT, ITG, RMIX, AVEX | 2026 IPOs with net debt (EQPT $3.9B net debt; ITG, RMIX and AVEX levered); AVEX is covered by the defense lens |
| EROC (ERock) | 2026 IPO; data-center bridge power with lumpy revenue (Q2 -42%, Q3 +311% YoY). Outside this lens; belongs to the power lens |
| UMAC (Unusual Machines) | GM 35%, op margin -76%, SBC 49% of revenue, repeated 424B5s |
| MBLY (Mobileye) | Down 90% with net cash $1.35B, but revenue +3% TTM, Intel-controlled, and 5x = $18B |
| AI, FVRR, UPWK, RXST, AMWL, LAB | Down 64-88% with large net cash, but revenue is shrinking (-13% to -29%); not intact growth |
| AIP (Arteris) | Op margin -46%, share CAGR 11%; covered by the ai_infra lens |
| BBNX, HAWK, FLY, VOYG, KRMN, AADX | Covered by the healthcare or defense lenses; BBNX op margin -73% |
| ALHC (Alignment Healthcare) | Medicare Advantage insurer: excluded by rule |
| PICS (PicPay), BULL (Webull), GEMI, ETOR, BTGO | Digital bank, broker or crypto venue: bank/capital-markets exclusion |
| CHA, PONY, WRD, ZKH, HSAI, GIBO, ZJYL | China/HK-domiciled: hard exclusion |
| KDK, SERV, XNDU, GLOO, PSQL | Pre-scale, with deep operating losses |

## Sources
- SEC EDGAR XBRL companyfacts and submissions APIs (all tickers above), accessed 2026-12-09.
- Innodata: Q3-26 Ex-99.1 https://www.sec.gov/Archives/edgar/data/903651/000110465926123324/tm2628333d1_ex99-1.htm ; 10-Q https://www.sec.gov/Archives/edgar/data/903651/000110465926123437/inod-20260930x10q.htm ; ATM 424B5 https://www.sec.gov/Archives/edgar/data/903651/000110465926092131/tm2622086-4_424b5.htm ; Zacks https://www.zacks.com/stock/news/3026547/inod-drops-15-5-in-a-week-as-program-loss-and-margin-risks-resurface ; Benzinga (next earnings 2027-02-25) https://www.benzinga.com/quote/INOD/charts ; https://business-news-today.com/innodata-nasdaq-inod-shares-fall-despite-53-revenue-growth-as-ai-margins-face-scrutiny/
- Hims & Hers: Q3-26 Ex-99.1 https://www.sec.gov/Archives/edgar/data/1773751/000177375126000242/hims-20260930x8xkearningsr.htm ; 10-Q https://www.sec.gov/Archives/edgar/data/1773751/000177375126000246/hims-20260930.htm
- ODDITY: Q3-26 6-K Ex-99.1 https://www.sec.gov/Archives/edgar/data/1907085/000110465926125812/tm2629351d1_ex99-1.htm ; Q3-23 6-K (accession 0001104659-23-115238)
- Lime: Q3-26 Ex-99.1 https://www.sec.gov/Archives/edgar/data/1699963/000162828026069478/neutronholdingsinc-q326xea.htm ; IPO 424B4 https://www.sec.gov/Archives/edgar/data/1699963/000162828026046635/neutronholdingsinc-424b4.htm ; 10-Q (accession 0001628280-26-073057)
- MNTN: Q3-26 Ex-99.1 https://www.sec.gov/Archives/edgar/data/1891027/000189102726000100/mntnearningsrelease2026-q3.htm ; 8-K 5.02 https://www.sec.gov/Archives/edgar/data/1891027/000189102726000100/mntn-20261101.htm ; 10-Q https://www.sec.gov/Archives/edgar/data/1891027/000189102726000103/mntn-20260930.htm
- Once Upon a Farm: Q3-26 Ex-99.1 https://www.sec.gov/Archives/edgar/data/1696556/000169655626000032/ofrm-ex99_1.htm ; IPO 424B4 https://www.sec.gov/Archives/edgar/data/1696556/000119312526041885/d832753d424b4.htm
- SoundHound: 8-K 2026-09-04 (0001213900-26-097712), 8-K 2026-11-05 items 2.02/2.05 (0001840856-26-000025).
- IBKR snapshots (conids 4813508, 466188387, 642846199, 897526971, 786172159, 479429945, 851828475), 2026-12-09 19:16-19:25 UTC. yfinance 1.8 screener, `Ticker.info` and daily/monthly history (including 688082.SS and USDCNY=X), 2026-12-09.
- Lens-specific base rates and the GBM touch check: computed in this run from `05_calibration/px_monthly.pkl` (method as in `base_rates.py`, quarterly starts).
