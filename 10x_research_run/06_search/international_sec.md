# Discovery lens: International SEC registrants (40-F / 20-F / 6-K / 10-K filers domiciled outside the US)

Run date: 2026-12-09. Lens: non-US companies (Canada, Europe, UK, Israel, Australia, Japan, LatAm; China/HK/Macau excluded) with a US listing, SEC filings, a $150M-$5B market cap and an inflection.
Every figure below comes from a tool call made in this run: SEC EDGAR (submissions, XBRL companyfacts, 6-K/8-K/10-Q exhibits), yfinance 1.8, IBKR snapshots, or web search. The source is given next to each figure. Anything not verified is marked UNVERIFIED and left out of the math.
Already covered elsewhere and not repeated here: ERO, LEGN, CRON.

## Bottom line

**No international SEC registrant checked comes anywhere near P5_touch > 50%.** The three names returned are the best asymmetric setups found. Each is roughly 1.0-1.4x the ~6% base rate, not more:

| Rank | Ticker | Setup | P5_touch_quick | P10 (rough) |
|---|---|---|---|---|
| 1 | TROX (Tronox Holdings plc, UK) | Levered TiO2 producer at trough EBITDA, stock at about 18% of its 52w high, creditors circling | **0.08** | ~0.02 |
| 2 | GAU (Galiano Gold, Canada / Ghana) | Unhedged gold producer from 2027, revenue +51% YoY, no debt, stock at 59% of its 52w high after the gold pullback | **0.07** | ~0.015 |
| 3 | ODD (Oddity Tech, Israel) | Profitable DTC beauty platform derailed by a customer-acquisition-cost shock, stock at 29% of its 52w high, shares shrinking | **0.06** | ~0.01 |

Why >50% is structurally unreachable here. For a stock priced with a fair expected return, Doob's maximal inequality bounds P(ever touching 5x within T) by E[S_T]/(5*S_0). A 50% touch probability therefore needs an expected 5-year multiple above 2.5x, i.e. the market would have to be mispricing the name by more than 150%, and that is just the bound. As a cross-check I ran a GBM first-passage calculation (5x barrier, T = 5y, drift 6%/yr): sigma 50% gives 9.6%, 70% gives 15.1%, 80% gives 16.9%, 100% gives 19.1%, 120% gives 20.2%. Even a 150%-vol stock with a positive drift tops out around 20% under GBM, and real high-vol names (distress, dilution, delisting) realise well below GBM. Nothing in this lens deserves a confidence level anywhere near the user's 50% target. Continuing to search would not change that conclusion; it is a property of the target, not of the lens.

## Search funnel (what was actually scanned)

| Step | Method | Result |
|---|---|---|
| 1. Universe | SEC submissions JSON for the pipeline universe tickers (2,796 resolved to a CIK), plus 271 extra US-exchange tickers from SEC company_tickers_exchange.json | state of incorporation and business address for each |
| 2. Non-US filter | business address / incorporation outside the US, or 20-F / 40-F / 6-K filer | 453 flagged; 426 kept after excluding China / HK / Macau / Taiwan-HQ issuers |
| 3. Fundamentals | yfinance 1.8 `.info` (cap, revenue, growth, margins, cash, debt, 52w range) | 388 names with usable data in $150M-$5B (some failed with HTTP 401 crumb errors after retries) |
| 4. Screens | (a) at < 35% of the 52w high and cap < $1B; (b) revenue growth > 20% and positive gross profit; (c) cash > 50% of cap; (d) sector-specific inflections (gold/silver, lithium, crypto, ad-tech, DTC) | about 60 names checked by hand |
| 5. Deep dives | SEC XBRL companyfacts (us-gaap / ifrs-full / dei) and the latest 6-K / 8-K / 10-Q exhibits; IBKR snapshot for price, 52w range, realised vol and USD ADV | TROX, GAU, ODD, CNCK, ADCT, LAC, BTDR, TBLA, FVRR, NNDM |
| 6. Gates (STAGE1_PLAN) | 3y share CAGR > 25%/yr means exclude, > 10%/yr means penalty; 90-day ADV < $2M means exclude; hard exclusions (OTC, China VIE, pre-revenue shells, binary biotech, banks / insurers / REITs, pending targets) | CNCK (ADV), LAC and BTDR (dilution), PICS (bank) and others removed |

## Calibration used (05_calibration/px_monthly.pkl, my own conditional slices)

Rolling 6-month start dates 2011-2021, $150M-$5B, P(touch >= 5x within 60 months). The price panel is **survivor-biased** (delisted and bankrupt names are under-represented), so every bucket rate below gets a 0.35-0.6 haircut before use.

| Bucket | Raw (survivor-biased) touch rate |
|---|---|
| All names | 6.6% |
| International registrants only | 11.9% |
| Price < 25% of 12m high | 33.8% |
| Price < 25% of 12m high, cap < $1B | 40.3% |
| Price < 25% of 12m high, cap < $1B, realised vol > 80% | 44.8% |
| Price < 35% of 12m high, cap < $1B | 38.4% (36.1% excluding 2020 starts) |
| Price 35-60% of 12m high, cap < $1B | 21.2% |

The deep-drawdown buckets look attractive only because the losers that went to zero or were delisted dropped out of the panel. The haircuts reflect that. The task's stated base rate (2.8-7.9%, about 6%; P10 0.5-2.4%) is the anchor.

---

## Candidate 1: Tronox Holdings plc (NYSE: TROX), UK-incorporated, levered TiO2 trough

**Situation.** The world's largest vertically integrated TiO2 / zircon producer is at the bottom of a cycle caused by Chinese overcapacity and weak coatings demand. In 2026 the Middle East conflict also hit its Yanbu (Saudi) plant. TTM EBITDA is about a third of its 2021-22 level, and net leverage is 10.5x. On 2026-11-17 the WSJ reported that creditors had hired restructuring advisers. The stock fell about 21% to around $1.92. On 2026-11-18 Tronox said it had not engaged in such talks. The equity is now a small, highly volatile stub on a $3.2B capital structure. If the TiO2 cycle turns, a modest EBITDA recovery moves the equity by multiples. If it doesn't, a liability-management exercise (LME) or a debt-for-equity exchange could wipe out or heavily dilute current holders.

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | $1.925 last (bid 1.92 / ask 1.93), REALTIME | IBKR snapshot conid 357888136, ts 2026-12-09 19:22:54 UTC |
| 52w range / vol | $1.22 to $10.43; open 52 weeks ago $4.70; 30-day historical vol 151.7% | IBKR misc_statistics / historical_vol, 2026-12-09 |
| Shares outstanding | 159,704,662 | 10-Q cover (as of 2026-10-20), SEC |
| Market cap | about $307M (159.70M x $1.925) | computed |
| 3y share CAGR | 156,793,755 (2023-10-20) to 159,704,662 (2026-10-20), so about **+0.6%/yr** | SEC 10-Q covers / dei XBRL |
| TTM revenue | **$3,185M** (FY25 $2,898M - 9M25 $2,168M + 9M26 $2,455M). Prior TTM $2,844M, so YoY **+12.0%**. Q3-26 $827M, +18% YoY | SEC XBRL companyfacts; 8-K Ex-99.1 2026-11-04 |
| Gross margin | TTM GP about $215M (269 - 230 + 176), so about **6.8%** | SEC XBRL |
| Operating margin | TTM operating income about -$164M, so about **-5.1%** | SEC XBRL |
| Adj. EBITDA | Q3-26 $101M (12.2% margin); Q4-26 guide $80-90M; TTM about $295M | 8-K Ex-99.1 2026-11-04 |
| Historical EBITDA proxy (OI + D&A) | 2021 $874M; 2022 $727M; 2023 $461M; 2024 $504M; 2025 $49M | SEC XBRL |
| Debt / cash | Total debt $3.2B, net debt $3.1B, net leverage 10.5x TTM. Liquidity $509M (cash $136M + $373M revolver). XBRL LTD $3,116M; cash incl. restricted $154M. No financial maintenance covenants on the term loans or bonds. Next significant maturity 2029 | 8-K Ex-99.1 2026-11-04 (https://www.sec.gov/Archives/edgar/data/0001530804/000114036126042049/ef20084959_99-1.htm) |
| Interest burden | about $185-189M/yr | SEC XBRL InterestExpense |
| FCF | FY26 free cash flow is a use of cash; Q4 FCF guided at +$20-45M | 8-K Ex-99.1 2026-11-04 |
| Net cash | about **-$3,100M** | 8-K Ex-99.1 |
| Precedent | 2016 low $2.47, then a $19.77 monthly high in Jan 2018 (about 8x) | yfinance monthly history |

**Catalysts and dates.**
- Creditor positioning and any LME announcement, which is the main risk (live now; the WSJ report was 2026-11-17).
- Anti-dumping duties reinstated in India and an EU anti-absorption probe into Chinese TiO2 (2026, ongoing). Capacity cuts at the Botlek and Fuzhou plants.
- Q4-26 results and the 2027 guide, around Feb 2027 (date UNVERIFIED).
- Recovery of TiO2 prices and Yanbu.

**5-year 5x math.** Target $9.625 (5 x 1.925), which is below the 52w high of $10.43. At 159.7M shares that is $1.54B of equity. Add about $3.1B of net debt for an EV of about **$4.6B**. At a 7-8x mid-cycle EV/EBITDA, that needs **$580-660M of EBITDA**, about 2x TTM (~$295M) and similar to 2022-23 levels ($461-727M). That is achievable in a normal TiO2 upcycle. It requires (a) no dilutive restructuring before the upturn, and (b) the cycle turning by 2028-29, inside the window and before the 2029 maturities force a recap. If debt is exchanged for equity first, the share count multiplies and 5x on today's price becomes practically impossible.

**P5_touch_quick adjustment chain**
1. Base rate: 6%.
2. Bucket (cap < $1B, below 25% of 12m high, vol > 80%): survivor-biased 44.8% x 0.35 distressed/survivorship haircut = about 15.7%.
3. Restructuring / LME probability (creditor advisers hired, 10.5x leverage, about $190M/yr interest, negative FCF in FY26): x 0.5 = about 7.8%.
4. Small offsets: the 5x target sits below the 52w high; the business is a real scale asset with a 2016-18 8x precedent; there are no maintenance covenants; and the 2029 maturity leaves time. Net about **8%**.
5. GBM sanity check: sigma 150% with a positive drift gives about 20%. Realised outcomes for distressed equities are far below GBM because the drift is negative in the default states.

P10: about 2% (needs EBITDA above 2022 levels with no dilution).

**Red flags.** Restructuring or LME risk that could wipe out or dilute equity; 10.5x net leverage; about $190M/yr interest; negative FY26 FCF; Chinese TiO2 overcapacity; Yanbu disruption from the Middle East conflict; Tronox has denied engaging advisers, but creditors are organised.

---

## Candidate 2: Galiano Gold Inc. (NYSE American: GAU; TSX), BC Canada, single-asset Ghana gold producer

**Situation.** Galiano owns 90% of the Asanko Gold Mine in Ghana. After a production ramp, revenue is growing quickly and the company has no debt. The hedge book that capped realised prices in 2025-26 expires at the end of 2026: 15,000 oz remain for Q4-26, after which the company is fully exposed to spot. The stock has fallen with gold, from an all-time high of $5,589/oz on 2026-01-28 to about $3,781/oz on 2026-12-07. A 5x needs gold to recover toward its highs **and** production to grow to about 200koz/yr at stable costs.

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | $2.15 last (bid 2.15 / ask 2.16) | IBKR snapshot conid 419580027, ts 2026-12-09 19:25:00 UTC |
| 52w range / vol | $1.66 to $3.62; 30-day historical vol 78.6%; 1-year vol about 70% (yfinance) | IBKR misc_statistics / historical_vol, 2026-12-09; yfinance |
| Shares outstanding | 262,054,430 | yfinance `.info` 2026-12-09 |
| Market cap | about **$563M** (262.05M x $2.15) | computed |
| 3y share CAGR | XBRL weighted shares 225.18M (FY2023) to 258.38M (FY2025) to about 262M now, so about **5%/yr** | SEC XBRL companyfacts (ifrs-full) |
| Revenue | Q3-26 **$172.1M vs $114.2M, +50.7% YoY**. Quarterly: Q3-25 114.2, Q4-25 159.7, Q1-26 166.5, Q2-26 156.6, Q3-26 172.1, so TTM **$654.9M**. 9M-26 $495.2M vs about $288M (+72%). FY2025 $447.8M | 6-K Ex-99.5 filed 2026-11-05 (acc. 0001062993-26-005779); SEC XBRL |
| Realised price | Q3 gross $4,247/oz; net of hedges $3,557/oz | 6-K Ex-99.5 |
| Margins | Q3 income from mine operations $72.2M (**42%**); adj. EBITDA $93.3M (54%); 9M adj. EBITDA $265.7M; net income $40.5M ($0.15/sh). FY2025: GP $66.0M, OI $36.5M (8.2% OM) | 6-K Ex-99.5; SEC XBRL |
| Cash flow | Q3 operating cash flow $57.0M; Nkran Cut 3 development stripping $24.6M in Q3; third-party estimate of Q3 FCF $11.3M | 6-K Ex-99.5; web |
| Cash / debt | Cash $86.8M plus $25.9M restricted (garnishee order); **no debt**. Net cash about **+$87M** | 6-K Ex-99.5 |
| Guidance | FY26 140-160koz at AISC $2,300-2,600/oz; Q3 AISC $2,346/oz. Reserves update Q1 2027. Abirem and Miradani leases extended to 2041 and 2043. Ghana sliding-scale royalty from 2026-03-10 | 6-K Ex-99.5 |
| Gold | about $3,781/oz on 2026-12-07; all-time high $5,589 on 2026-01-28 | web (meltvalue; Kitco) |
| History | all-time-high monthly close $9.30 (2011); 2024 low $0.52 | yfinance monthly |

**Catalysts and dates.**
- The hedge book expires after Q4-26, so from 2027-01-01 every ounce sells at spot.
- Reserves / mine-plan update in Q1 2027.
- Nkran Cut 3 stripping completes, which should cut AISC and lift FCF in 2027-28 (timing UNVERIFIED).
- Gold price recovery.
- Resolution of the garnishee order on the restricted cash.

**5-year 5x math.** Target $10.75, which is above the 2011 all-time-high monthly close of $9.30. At about 262M shares (275M with ~1%/yr creep) that is about $2.8-3.0B of equity. Assuming 8-10x steady-state FCF (my assumption, not a sourced multiple), the target needs about **$280-350M/yr of after-tax FCF**. Example: 200koz x ($4,800 gold - $2,300 AISC) = $500M pre-tax margin; less an assumed ~35% tax/royalty take and the 10% minority gives about $290-330M. That works with gold near $4,800 (about +27% from today, still below the January peak) plus a production increase of about 33%. At today's gold ($3,781) and 150koz the same arithmetic gives about $130-150M FCF, roughly a 2-2.5x stock. That is solid but not 5x. A take-out by a larger producer at a premium is also possible, but it would not reach 5x unless gold rose a lot.

**P5_touch_quick adjustment chain**
1. Base rate: 6%.
2. Bucket (35-60% of 12m high, cap < $1B): 21.2% x 0.6 survivorship haircut = about 12.7%.
3. A 5x needs two independent conditions together (gold recovers about 25-30% **and** production grows to about 200koz). Single-asset, single-jurisdiction risk (Ghana fiscal terms, the garnishee dispute). The 5x target is above the 2011 all-time high. x 0.55 = about **7%**.
4. GBM sanity check: sigma 70-79% with a 6% drift gives 15-17%. The haircut reflects that gold is the main driver, and a 2.3x gold move would be needed for the stock to 5x on price alone at its current ~2x operating leverage.

P10: about 1.5%.

**Red flags.** Single mine in Ghana (fiscal regime changes; sliding-scale royalty from 2026-03-10); $25.9M of cash restricted by a garnishee order; heavy development stripping eats FCF; AISC of about $2,300-2,600 leaves thin margins if gold falls further; mild ongoing dilution (about 5%/yr); the stock depends almost entirely on the gold price, so this is not an idiosyncratic inflection.

---

## Candidate 3: Oddity Tech Ltd. (NASDAQ: ODD), Israel, data-driven DTC beauty platform

**Situation.** Oddity grew revenue 25% in FY2025 to $809.8M with about 15% GAAP operating margins. On 2026-02-25 the stock fell about 50% after an ad-platform algorithm change raised customer-acquisition costs. Management cut FY26 guidance to revenue down about 18.5%. The business is still profitable on adjusted EBITDA, gross margins are about 68%, and the company is buying back stock heavily (basic weighted shares fell 19% YoY). Q3-26 revenue declined only 2% YoY, against -20% for 9M. A return to growth is the inflection to watch.

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | $13.03 last (bid 12.97 / ask 13.05) | IBKR snapshot conid 642846199, ts 2026-12-09 19:21:46 UTC |
| 52w range / vol | $9.25 to $45.47; 30-day historical vol 87.9% | IBKR misc_statistics / historical_vol, 2026-12-09 |
| Shares | Q3-26 basic weighted 46.52M (diluted 48.2M) vs 57.34M basic in Q3-25, **-19% YoY** | 6-K Ex-99.1 filed 2026-11-11 |
| Market cap | about **$606M** basic (46.52M x $13.03); about $628M diluted | computed |
| 3y share CAGR | negative (IPO July 2023; -19% YoY via buybacks; $86M authorization remaining). SEC XBRL carries no share tags for ODD, so the exact 3-year CAGR is UNVERIFIED | 6-K Ex-99.1 |
| TTM revenue | **$676.2M** (FY25 $809.8M - 9M25 $657.1M + 9M26 $523.4M). Q3-26 $145.0M, **-2% YoY**; 9M **-20.3%** | 6-K Ex-99.1 2026-11-11 (https://www.sec.gov/Archives/edgar/data/0001907085/000110465926125812/tm2629351d1_ex99-1.htm); FY25 20-F |
| Gross margin | Q3 67.4%; 9M **68.7%** | 6-K Ex-99.1 |
| Operating margin | 9M operating loss -$16.65M (**-3.2%**); TTM OI about -$15M. FY25 OI $118.8M (14.7%) | 6-K Ex-99.1; FY25 20-F |
| Adj. EBITDA | Q3 $22M; FY26 guide $32-34M on revenue about -18.5% | 6-K Ex-99.1 |
| Cash / debt | Cash $168.3M + marketable securities $30.1M + $362.2M = **$561M**; 0% exchangeable notes due 2030 carried at $538.0M; $350M undrawn facilities. Net cash about **+$23M** | 6-K Ex-99.1 |
| History | monthly high $75.47 (Jun 2025) | yfinance |

**Catalysts and dates.**
- Q4-26 / FY26 results and the FY27 guide (around late Feb 2027; date UNVERIFIED). A return to YoY growth would be the first proof that the CAC shock has been absorbed.
- Continuing buybacks ($86M left).
- New-brand launches and international expansion (scope and timing UNVERIFIED).

**5-year 5x math.** Target $65.15, below the June-2025 high of $75.47. At about 48M diluted shares that is about $3.1B of equity, and EV is about $3.1B (net cash about +$23M). At 12-15x EV/EBITDA, that needs **$210-260M of EBITDA by about 2030-31**. Example path: revenue bottoms at about $660M in FY26-27, then compounds about 13%/yr to about $1.2B by 2031 with a 20% EBITDA margin, giving about $240M. FY25 adjusted EBITDA (UNVERIFIED, so not used) was well above FY25 OI of $118.8M. The path is plausible only if paid-social acquisition economics recover. Buybacks help per-share math, but the $538M exchangeable notes cap how much the company can retire.

**P5_touch_quick adjustment chain**
1. Base rate: 6%.
2. Bucket (below 35% of 12m high, cap < $1B): survivor-biased 38.4% x 0.4 haircut = about 15%.
3. The business is still shrinking on a 9M basis (-20%) and the GAAP operating margin is negative. It depends on one acquisition channel (paid social), and the evidence of a turn is a single quarter (Q3 at -2%). x 0.4 = about **6%**.
4. GBM sanity check: sigma 88% gives about 18%; DTC names that de-rate on CAC rarely re-rate fully (UNVERIFIED general observation, so it is not used numerically).

P10: about 1%.

**Red flags.** Dependence on Meta/Google ad algorithms (the cause of the 2026 crash); revenue -20% for 9M; GAAP operating loss; the $538M exchangeable notes are effectively debt and future dilution; Israel-domiciled (geopolitical / operational risk); the evidence of recovery so far rests on one quarter.

---

## Rejected (one line each)

| Ticker | Country | Reason |
|---|---|---|
| CNCK | Japan | Coincheck: IBKR 90d avg USD volume $47K (yfinance ADV $0.05M), so it fails the $2M ADV gate. Monex holds about 71%, KDDI 14.9% (13D 2026-06-09, bought at $2.28). Q2 FY27 revenue -43%, net loss ¥4.1B. P5 would be about 9% but the stock is untradeable |
| ADCT | Switzerland (to Delaware) | 3y share CAGR about 16% (penalty); Oct-2026 PIPE at $1.42 incl. 48.1M pre-funded warrants; S-4 registers up to 246.9M shares for the redomicile (EGM 2027-01-26); TTM OI -$83M. P5 about 4% |
| LAC | Canada | Lithium Americas: shares 161.8M (2023-12-31) to 377.3M, about 34%/yr dilution (gate exclusion); pre-revenue; capex raised to $3.83B (2026-11-11). P5 about 6% |
| BTDR | Singapore | Bitdeer: shares about 112M (2023) to about 276M, about 35%/yr dilution (gate exclusion); $4.7B Tydal lease; heavy ATM use; China-founder governance. P5 about 7% if not gated |
| KEEL | US (ex-Bitfarms) | Redomiciled to the US 2026-04-01, so outside this lens; AI-DC conversion is covered by the AI lens |
| BUR | Guernsey | Burford: financial / litigation-finance company; YPF judgment reversed 2026-03-27 |
| TSAT | Canada | Telesat: already rerated about 1.9x from its low to about $2.36B; Lightspeed launches slipping to 2027, so 5x needs about $12B of equity |
| JMIA | Nigeria / Germany | Jumia: Q4 guidance cut and breakeven target dropped |
| SGML | Canada / Brazil | Sigma Lithium: mine operations paused in Q3; stock at about 17% of its high; operational and governance risk |
| MIST | Canada | Milestone: Cardamyst revenue only $1.0M in Q3; single-product launch (healthcare lens territory) |
| URGN, MESO, ESTA, VVVV | various | Covered by the healthcare-launch lens |
| TBLA | Israel | Taboola: revenue -6.9%, FCF margin 4.4%, AI-driven decline in impressions. P5 about 4% |
| FVRR | Israel | Fiverr: revenue -15.8%; cash $316M vs cap $273M, no debt. A value floor, not a 5x engine. P5 about 4% |
| NNDM | Israel | Nano Dimension: cash $397M vs cap $200M but burning cash; strategic review. A 2x is plausible, a 5x is not. P5 about 2% |
| CDLR | Denmark | Cadeler: €2.4B backlog but already about 10x EV/EBITDA; 5x math fails. P5 about 3% |
| NOA | Canada | North American Construction: levered; 5x would be well above its all-time high. P5 about 4% |
| GLOB, DLO, NYAX, KARO, GENI, TATT, BWAY, SIFY, TGB, BHC, IMAX, CLBT | various | 5x math fails at plausible 2031 revenue x margin x multiple. P5 about 3-4% each |
| PICS | Brazil | PicPay: bank (hard exclusion) |
| PSFE, OEC, DAVA | UK / Bermuda, Luxembourg, UK | Below the $150M floor or at the edge of it (about $140M, $146M, $72M) |
| ARQQ, XNDU, CRML, NWCL, IQMX, PSQL, TMC, NAK | various | Pre-revenue or token revenue (hard-exclusion territory) |
| GRRR | Taiwan HQ | Governance concerns; OM -27% |
| PSNY | Sweden (Geely-controlled) | Controlled by a Chinese parent (Geely), so it falls under the China exclusion |
| MBLY | Israel | Intel-controlled; the cap in the data feed was misstated; 5x math fails at its actual size |
| SCZM, USAS | Canada / US | Silver-price dependent. P5 about 6%, but no idiosyncratic edge over GAU |
| SNDL, CGC, ACB, HITI | Canada | Cannabis; the same thesis as the name already analysed in this lens set |
| RZLV | Israel | Heavy losses relative to revenue |
| OCS, DBVT | Iceland, France | Binary single-asset biotech (hard exclusion) |
| Shipping / tankers (various 20-F filers) | Greece, Bermuda, etc. | Cyclical, near the highs; 5x needs record rates sustained |

## Sources

- SEC EDGAR submissions and XBRL companyfacts (us-gaap, ifrs-full, dei) for TROX (CIK 1530804), GAU, ODD (CIK 1907085), CNCK, ADCT, LAC, BTDR and the screen universe, pulled 2026-12-09 with a generic User-Agent.
- TROX 8-K Ex-99.1 2026-11-04: https://www.sec.gov/Archives/edgar/data/0001530804/000114036126042049/ef20084959_99-1.htm ; TROX 10-Q cover (shares as of 2026-10-20).
- GAU 6-K Ex-99.5 (Q3-26 MD&A / financials), accession 0001062993-26-005779, filed 2026-11-05.
- ODD 6-K Ex-99.1 2026-11-11: https://www.sec.gov/Archives/edgar/data/0001907085/000110465926125812/tm2629351d1_ex99-1.htm
- IBKR price snapshots 2026-12-09: TROX conid 357888136 (19:22:54 UTC), GAU conid 419580027 (19:25:00 UTC), ODD conid 642846199 (19:21:46 UTC), plus CNCK and ADCT.
- yfinance 1.8 (`.info`, monthly history) 2026-12-09.
- Web: WSJ report on Tronox creditors hiring restructuring advisers (2026-11-17) and Tronox's response (2026-11-18); Kitco (gold all-time high 2026-01-28); meltvalue (gold 2026-12-07); reporting on Oddity's 2026-02-25 decline; SMM lithium carbonate price (2026-12-03).
- Calibration: 10x_research_run/05_calibration/px_monthly.pkl (survivor-biased monthly panel) and base_rates.json.
