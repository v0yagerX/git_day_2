# Discovery lens: Micro-cap inflections ($50M-$300M, growth >40%, GM >40%, near breakeven, low dilution)

Run date: 2026-12-09. Analyst lens: micro-cap inflections. Universe: NYSE / Nasdaq / NYSE American, market cap $50M-$300M, 3-month ADV >= $0.5M.
Every figure below comes from a tool call made in this run: SEC EDGAR (XBRL companyfacts and frames, submissions, filing documents, full-text search), yfinance 1.8, the IBKR snapshot, or web search. The source sits next to each figure. Anything not verified is marked UNVERIFIED and left out of the math.

## Bottom line

**No name in this lens gets anywhere near P5_touch > 50%.** Two names pass the lens and come out above the base rate. Neither comes close to the CIO's bar.

| Rank | Ticker | Price (IBKR, 2026-12-09) | Mkt cap | P5_touch (honest) | One-line thesis |
|---|---|---|---|---|---|
| 1 | **MRAM** (Everspin Technologies) | $11.44 | $281M | **~12%** | Q3-26 revenue +47% YoY, a record. Non-GAAP profitable, about $43M net cash, about 5%/yr dilution. The stock already ran 6.4x in two months in 2026. Risks: ITC exclusion case (STT-MRAM) and a BIS export matter. |
| 2 | **OSS** (One Stop Systems) | $4.90 | $123M | **~9%** | Rugged edge-AI compute. 9M-26 revenue +48% (FY26 guide about +40%), GM 48%, about breakeven once a $6.25M one-off settlement is excluded. Overhangs: a $50M ATM equal to 41% of the market cap, and small scale. |

Why >50% is structurally out of reach here:
1. **The price process.** If a stock is priced fairly (a martingale), the chance it ever touches 5x is at most 1/5 = 20% (Doob's maximal inequality). Getting above 50% needs a mispricing so large that the expected 5-year multiple is above 2.5x. No name screened shows evidence of that.
2. **Real inflections leave the band fast.** The micro-caps whose fundamentals fit best (PAYS, FEIM, LPTH, ISSC, BWAY) have already re-rated to $380M-$780M, outside the lens cap. What is still under $300M is either earlier, riskier, or already round-tripped (MRAM and OSS both fell more than 75% from their 2026 highs).

## Search funnel (what was actually scanned)

| Source | Query | Result |
|---|---|---|
| yfinance screener (region us; NMS/NYQ/NGM/NCM/ASE) | cap $45-320M AND (TTM rev growth >30% OR quarterly >35%) AND GM >35% (129 hits) or GM 20-35% (34 hits) | 163 names. 125 with ADV >= $0.35M enriched via `Ticker.info` |
| yfinance screener | cap $45-320M AND growth >20/25% AND (GM >38% & EBITDA margin >-8%) OR OCF >0 OR EBITDA 1-yr growth >50% | 134 names, 57 new liquid names enriched |
| SEC XBRL **frames** (us-gaap revenue tags, CY2026Q3 vs CY2025Q3 and CY2026Q2 vs CY2025Q2) | quarterly revenue $3M-$90M, YoY > +40%, listed on Nasdaq/NYSE/NYSE American | 250 issuers, cross-checked against yfinance caps and margins (independent of yfinance growth fields) |
| EDGAR full-text search, 8-K, 2026-06-01..2026-12-09 | "largest order in", "largest contract in", "largest award in", "record backlog", "record bookings", "multi-year supply agreement", "exclusive supply agreement" | 89 listed issuers, almost all large caps. Micro-caps enriched (AMPG, KRMD, SMID, LGL, SHIM, BWEN, GENC...) and none fit |
| Idea list from general knowledge (≈100 tickers: micro-cap medtech, SaaS, defense, semis, consumer) | enriched via yfinance, then filtered | added PAYS/FEIM/LPTH/ISSC/BWAY (all > $300M now) and nothing new inside the band |

Names quantitatively checked: about 330 enriched, about 45 examined in detail. Deep-dived on SEC filings: MRAM, OSS, CXDO, INTT, ACOG, AISP, AIRO, SVCO, VTSI, QUIK, DUOT, CPIX, GUNN, TRX, VOXR.

## Calibration added in this run (conditioning the base rate on volatility)

Using `05_calibration/px_monthly.pkl` (same universe and biases as `base_rates.json`), pooled over the 7 start dates and with start caps of $150M-$1B, I split names by trailing 12-month volatility:

| Start-cap $150M-$1B, trailing vol | n | touch >=5x in 60m | touch >=10x |
|---|---|---|---|
| all | 5,029 | 8.4% | 2.0% |
| < 40% | 3,171 | 3.6% | 0.7% |
| 40-60% | 1,009 | 14.2% | 3.1% |
| 60-80% | 438 | 18.5% | 4.6% |
| 80-120% | 309 | 19.4% | 6.5% |
| > 120% | 102 | 24.5% | 9.8% |
| vol > 80% and price < 40% of 12-m high | 89 | 39.3% | 18.0% |

**Caveat (large):** the sample holds only names that are listed today at ≥ $150M. High-volatility names that failed were delisted and are missing, so the high-vol rows are inflated far more than the 8.4% average. I haircut the high-vol buckets by about 50% to get a working prior of about 9-11% for an 80-120% vol micro-cap. I treat the "vol > 80% and deep drawdown" row (39%) as mostly survivorship, not signal.

---

## Candidate 1: Everspin Technologies (NASDAQ: MRAM). Inflection with a reflexive narrative

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | $11.44 last (bid 11.42 / ask 11.45); yfinance close $11.43 | IBKR conid 251176725, ts 2026-12-09 18:25:47 UTC; yfinance 2026-12-09 |
| 52w range / vol | $8.00 to $51.50 (high in May 2026); 30-day historical vol 114% | IBKR misc_statistics / historical_vol |
| Shares | 24,534,193 (cover, 2026-11-11) | 10-Q filed 2026-11-13 (dei) |
| Market cap | **$280.7M** | computed |
| 3-mo ADV | $10.3M | yfinance history |
| TTM revenue | **$69.1M** (Q4-25 $14.80M from FY25 $55.2M less 9M-25 $40.40M; Q1-26 $14.87M; Q2-26 $18.74M; Q3-26 $20.65M) | XBRL companyfacts (10-K 2026-03-04, 10-Qs) |
| Growth | Q3-26 **+47%** YoY ($20.65M vs $14.06M); 9M-26 +34%. Q4-26 guide $21.5-22.5M, i.e. +45-52% vs Q4-25 $14.8M | 8-K Ex-99.1 2026-10-28 |
| Gross margin | 52.2% TTM; 51.4% Q3-26 | XBRL / Ex-99.1 |
| Operating margin | GAAP **-23% TTM** (Q3 GAAP opex $18.5M included $6.0M litigation and a $2.7M BIS regulatory provision). Q3 non-GAAP net income **+$3.1M** ($0.12/sh) | Ex-99.1 |
| OCF | +$1.59M 9M-26 | XBRL |
| Cash / debt | $43.0M cash; LT debt about $0.02M, so **net cash about $43M**, EV about $238M | 10-Q 2026-09-30 |
| 3-yr share CAGR | **5.1%/yr** (21.023M on 2023-10-31 to 24.534M on 2026-11-11) | XBRL dei |
| Backlog-type evidence | $41.4M total consideration across 3 engineering-services agreements (1 signed in Q3, 3 YTD), recognised over time | 10-Q note "Deferred Revenue" |
| Shelf | $100M universal shelf effective; base prospectus 2026-11-20, no takedown supplement yet | 424B5 0001628280-26-075274 |

**Catalysts and dates**
- Q4-26 results: about late Feb or early Mar 2027 (FY25 10-K was filed 2026-03-04). The guide implies about +49% YoY at the midpoint.
- **ITC Inv. 337-TA-1487** (Avalanche Technology, STT-MRAM patents): instituted 2026-02-27, target date moved to **2027-08-16**. Claims partly withdrawn (Commission declined review on 2026-12-01). Everspin says Toggle MRAM and sensors are not implicated. The Delaware case is stayed.
- BIS voluntary self-disclosure (distributor sales to Asian end-users): $2.7M provision taken in Q3-26. Final resolution date UNVERIFIED.
- Short thesis: Kerrisdale Capital, 2026-05-19, $14 target (per news coverage), published near the $51.50 peak.
- A 2x leveraged single-stock ETF exists (MRAX, IBKR contract search). That is evidence of heavy retail and speculative interest, which matters for the "touch" definition.

**5-year 5x math** (target $57.20; diluted shares about 27M in 2031 at about 2%/yr dilution, so required equity is about $1.54B; with about $80M of 2031 net cash, required EV is about $1.46B)
- *Path A, fundamental:* revenue of about $250M at a 25% non-GAAP operating margin gives about $62M EBIT at about 23x, or $1.44B EV. From a Q4-26 run-rate of about $88M, that needs about 25-30% revenue CAGR for 4-5 years and non-product revenue that does not fade. Plausibility: **low-moderate**. The 2026 acceleration is real, but FY24 to FY25 growth was only +9.5% ($50.4M to $55.2M), and part of 2026 is lumpy licensing and engineering revenue ($3.7M in Q3 vs $1.4M).
- *Path B, narrative spike:* the stock already traded at $51.50 in May 2026, roughly $1.2B of equity on about 23.5M shares. A touch needs a repeat mania about 11% above that peak. Plausibility: **moderate**. The reflexivity has been demonstrated, but the prior peak drew a short report and round-tripped about 78%.
- Kill risks: an ITC exclusion order on STT-MRAM products (Aug 2027), BIS penalties, and dilution through the $100M shelf if the price spikes again (this would actually help the company but slows per-share gains).

**P5_touch adjustment chain:** 8.4% pooled base ($150M-$1B) → 19.4% raw for the 80-120% vol bucket → haircut about 50% for survivorship, about 10% → +3 pts for verified fundamentals (+47% growth, non-GAAP profit, net cash about 15% of cap, low dilution, $41M of engineering contracts) and a demonstrated speculative bid → −1 pt for the ITC exclusion binary, the BIS matter, and a target above the prior spike high. **About 12%** (10x touch about 3%).

---

## Candidate 2: One Stop Systems (NASDAQ: OSS). Rugged edge-AI compute

**Verified data**
| Item | Value | Source / date |
|---|---|---|
| Price | $4.90 last (bid 4.90 / ask 4.91) | IBKR conid 305186144, ts 2026-12-09 18:27:03 UTC; yfinance close $4.90 |
| 52w range / vol | $3.80 to $20.88; 30-day historical vol 108% | IBKR |
| Shares | 25,037,445 (2026-10-23) | 10-Q cover (dei) |
| Market cap | **$122.7M** | computed |
| 3-mo ADV | $6.6M | yfinance |
| TTM revenue (continuing ops; Bressner sold 2025-12-30) | **$42.0M** (Q4-25 $11.99M from FY25 $32.22M less 9M-25 $20.23M; Q1-26 $8.07M; Q2-26 $9.35M; Q3-26 $12.58M) | XBRL; 10-Q |
| Growth | Q3-26 **+35.9%**; 9M-26 **+48.3%** ($30.0M vs $20.2M). FY26 guidance raised to about +40% (from 25-30%). YTD book-to-bill 1.46x | 8-K Ex-99.1 2026-10-28 |
| Gross margin | 48.1% TTM; 42.6% Q3-26 (45.6% a year ago; mix-driven decline) | XBRL / Ex-99.1 |
| Operating margin | GAAP **-17% TTM**, but that includes the $6.25M Disguise legal settlement in Q2-26 (paid in Q3). Ex-settlement about **-2%**. Q3 adj. EBITDA +$0.3M, about $1.2M ex bad-debt and legal items | 10-Q; Ex-99.1 |
| Cash / debt | $5.64M cash + $13.25M short-term investments = **$18.9M**; no funded debt (operating lease $1.3M) | 10-Q 2026-09-30 |
| 3-yr share CAGR | **6.7%/yr** (20.604M on 2023-10-31 to 25.037M on 2026-10-23) | XBRL dei |
| Dilution overhang | **$50M ATM** with Piper Sandler dated 2026-10-28, equal to 41% of the current market cap | 8-K 1.01 and 424B5 0001193125-26-435254 |

**Catalysts and dates**
- Q4-26: management "expect[s] several large, multimillion-dollar orders to close during the fourth quarter" (Ex-99.1, 2026-10-28). FY26 results about mid-March 2027 (FY25 10-K was filed 2026-03-18).
- U.S. Army SOSA-aligned ground-vehicle compute appliance: development award of **$2.75M** (2026-11-09; some aggregators misprint it as "$275M", which is wrong). Working systems are due 2H-2027 and could lead to a production program.
- Signals intelligence server award of $8.4M, with possible follow-ons of up to $44M over 4 years (June 2026 press coverage; the follow-on is UNVERIFIED in SEC filings).

**5-year 5x math** (target $24.50; diluted shares about 33M in 2031 if about $30M of the ATM is used plus SBC, so required equity is about $810M)
- At 3.5x EV/sales, revenue needs to reach about $220M. At a 15% EBIT margin and 20x, about $270M. From an FY26 base of about $45M, that is **37-43% CAGR for 5 years**. Plausibility: **low**. It needs one or more defense production programs; the current contracts are $1-8M.
- Narrative path: the stock touched $20.88 in June 2026 (4.3x today's price) on defense/AI momentum. A touch at $24.50 needs a bigger version of that episode, with the ATM supplying stock into any spike.

**P5_touch adjustment chain:** high-vol bucket, about 10% after the survivorship haircut → +1 pt for a 2026 growth reacceleration with a book-to-bill of 1.46 and a defense edge-AI narrative that has already produced a 4x run → −2 pts for tiny scale, an ATM equal to 41% of the cap, falling GM, legal and bad-debt noise, and customer concentration. **About 9%** (10x touch about 2%).

---

## Rejected (checked, did not make the cut)

| Ticker | Reason (figures from SEC XBRL/filings or yfinance `info`, both pulled 2026-12-09) |
|---|---|
| ACOG (Alpha Cognition) | Approved-product ramp is real (Zunveyl Q3-26 rev $7.78M, +174%; GM about 94%). But Q3 op loss -$6.4M, cash $37.8M, ATM (HCW), and heavy dilution (diluted wtd shares about 6.0M in Q2-24 vs 22.0M now). 5x needs about $1.2B+ equity, i.e. about $300M of sales in a generic-dominated AD market. P5 about 6% |
| CXDO (Crexendo) | The +44% Q3 growth is acquisition-driven (ESI: $26.2M cash + $7.4M stock). Software Solutions only +2%. Share CAGR 8.6%. P5 about 4% |
| INTT (inTest) | Q3 revenue about +34% (below 40%), cyclical semi/test capital equipment; profitable but no 5x driver. S-3 filed 2026-11-09. P5 about 5% |
| GUNN (Gunnison Copper) | Q3-26 revenue $36.1M, but copper revenue nets against Nuton (Rio Tinto)-funded Stage 2 costs, with excess repaid to Nuton. Nuton holds a 49% JV right after Stage 2. Shares went from 361M to 515M (pre-30:1 consolidation) in 9M-26. The MD&A assumes "availability of financing to continue as a going concern". Listed on NYSE American only since 2026-10-26 |
| TRX (TRX Gold) | Growth tracks gold prices. FY25 (Aug) profit attributable to owners $0.69M vs total profit $6.57M (large NCI). Sub-$1 share price ($0.83); Tanzania jurisdiction |
| VOXR (Vox Royalty) | Market cap about $305M (above the cap); shares 50.0M (2023) to 69.5M, about 11.6%/yr dilution; royalty growth tracks gold |
| AISP (Airship AI) | Shares 22.85M (Mar-24) to 34.44M, about 16%/yr; lumpy revenue ($4.1M Q2, $6.2M Q3-26); op losses; NI distorted by warrant marks |
| AIRO (AIRO Group) | 9M-26 OCF -$27.1M vs $37.8M cash (runway < 24 months); S-3 filed 2026-11-12; revenue very lumpy |
| SVCO (Silvaco) | Q3-26 revenue -13% YoY ($16.3M vs $18.7M); 9M OCF -$17.3M; repeated 424B5s |
| DUOT (Duos Tech) | Shares 7.24M (2023) to 34.28M (2026); GM about 38% |
| QUIK (QuickLogic) | GM about 37%, persistent op losses, share CAGR about 10.6% |
| CPIX (Cumberland) | Sold its commercial brands to Apotex ($100M, closed 2026-07-01). Now a single-asset, pre-revenue NDA story (ifetroban, DMD cardiomyopathy), so hard exclusion |
| VTSI (VirTra) | Market cap $47M (below the $50M floor); revenue volatile |
| SILC, KVHI, ESP, GLAS, ELVA, AZ | Gross margin 21-34%, below the >40% requirement |
| CLPT, PROF, SPIR, MXCT, HYPR, NRXS, KDK | Operating margins -67% to far worse; not near breakeven (NRXS cash $4.5M) |
| GUER, NNNN, FTLF, ICCC, BUDA | 3-month ADV below $0.5M |
| PAYS ($775M), FEIM ($652M), ISSC ($444M), LPTH ($419M), BWAY ($381M) | Fundamentals fit (e.g. PAYS +43% growth / 20% op margin; FEIM +70%) but they have already re-rated above the $300M lens cap |
| BRUN | Debt $594M vs $306M market cap |
| FWDI, SDEV, TONX, HSDT, DFDV | Crypto-treasury vehicles, not operating inflections |
| LAND, PINE, SEVN, RWT, CMTG, MBI, OSG, BETR | REIT, insurer or mortgage: excluded by rule |
| SY, XNET, PRE, GMM, HLP, ADAG | China/HK-domiciled: hard exclusion |
| IMPP, EDRY, PXS, EPSN, REI | Shipping and E&P: growth is commodity-rate driven, outside the lens |

## Sources
- SEC EDGAR XBRL companyfacts and frames API (us-gaap Revenue tags CY2025Q2-CY2026Q3), accessed 2026-12-09.
- Everspin: 8-K Ex-99.1 https://www.sec.gov/Archives/edgar/data/1438423/000162828026067890/mram-20260930xexx991.htm ; 10-Q https://www.sec.gov/Archives/edgar/data/1438423/000162828026073823/mram-20260930.htm ; 424B5 https://www.sec.gov/Archives/edgar/data/1438423/000162828026075274/a424b5prospectusnov2026.htm
- ITC 337-TA-1487 notices: https://www.usitc.gov/secretary/fed_reg_notices/337/337_1487_notice02272026sgl.pdf ; https://www.usitc.gov/sites/default/files/secretary/fed_reg_notices/337/337_1487_notice08262026sgl.pdf ; https://www.usitc.gov/sites/default/files/secretary/fed_reg_notices/337/337_1487_notice12012026sgl.pdf
- MRAM May-2026 spike and Kerrisdale short (news coverage): https://invezz.com/en-ae/news/2026/05/11/q1-beat-dollar40m-contract-are-old-news-why-is-mram-stock-soaring-today-then/ ; https://stocktwits.com/news-articles/markets/equity/mram-hpai-ai-linked-momentum-drives-two-specialty-small-cap-plays-nearly-50-higher-overnight/cZX9wMcReWk
- One Stop Systems: 8-K Ex-99.1 https://www.sec.gov/Archives/edgar/data/1394056/000119312526435175/oss-ex99_1.htm ; 10-Q https://www.sec.gov/Archives/edgar/data/1394056/000119312526435152/oss-20260930.htm ; ATM 424B5 https://www.sec.gov/Archives/edgar/data/1394056/000119312526435254/oss-20261028.htm ; Army $2.75M award https://investingnews.com/oss-awarded-2-75-million-contract-by-u-s-army-to-develop-next-generation-compute-appliance-for-tactical-ground-vehicles/ ; $8.4M award https://www.barchart.com/story/news/2490771/oss-receives-8-4-million-contract-from-a-leading-defense-and-technology-solutions-company
- Crexendo Q3-26 Ex-99.1 (accession 0001654954-26-009477); Gunnison Copper 6-Ks (0001493152-26-051627, -051825) and F-10 (0001493152-26-052619); Cumberland Q3-26 Ex-99.1 (0001087294-26-000076); Alpha Cognition 10-Q (0001213900-26-118702).
- IBKR snapshots (conids 251176725, 305186144), 2026-12-09 ~18:26 UTC. yfinance 1.8 screener, `Ticker.info` and history, 2026-12-09.
- Volatility-conditioned base rates: computed from `05_calibration/px_monthly.pkl` in this run (method as in `base_rates.py`).
