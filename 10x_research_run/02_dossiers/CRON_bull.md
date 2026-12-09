# CRON: Stage-2 Bull Dossier (archetype A)

## 0. Header

| Field | Value |
|---|---|
| Ticker | CRON (NASDAQ + TSX), IBKR conid 308077703 |
| Company | Cronos Group Inc. (CIK 1656472; incorporated in British Columbia; US domestic filer on 10-K/10-Q; FY = calendar year) |
| Archetype | A (inflecting grower) |
| **P0** | **$3.08**, IBKR `get_price_snapshot` last (SMART, status REALTIME), ts 1796842979 = **2026-12-09 19:02:59 UTC**. Bid/ask $3.07/$3.08. 52-week range $2.38-$3.91 (IBKR misc_statistics). Cross-check: yfinance currentPrice $3.075 (2026-12-09). |
| Date | 2026-12-09 |
| 5x / 10x price | **$15.40 / $30.80**. At 371.6M fully diluted shares that is a **$5.72B / $11.44B** market cap, against $1.13B today. |
| One-line thesis | The bull case is a cash-rich (~70% of market cap), now-profitable cannabis CPG/export platform. Organic revenue is growing 50-75%. Pro-forma EV is ~$390M against ~$90M of run-rate adjusted EBITDA, and there is $0.8B of dry powder for accretive M&A. That supports a credible 1.3-3x. A 5x would need ~$1B of revenue and a cannabis-mania multiple. **Verdict: the honest answer to ">50% for 5-10x" is NO (P5_touch ~4.5%).** |

Context the bull must face up front:
- **New, dated negative (not in Stage-1 notes).** On or about **2026-12-02**, Israel's Trade Levies Commissioner issued a preliminary decision imposing a **provisional anti-dumping security (duty) of 140.3% on "GROWCO"** for six months. GROWCO is Cronos Growing Company Inc., Cronos' 50%-owned, consolidated Kingsville supplier. The decision names Cronos Growing Company Inc. as a principal exporter. Most other cooperating Canadian exporters got 10.9%-51.4%. Israel was **$15.1M (24%) of Q3-26 net revenue**, and Israel sales carry no excise tax. Sources: Israel Ministry of Economy preliminary decision PDF (ref. 2026-1129-4-160381), §5.3 and §6, tables extracted 2026-12-09; Jerusalem Post article 916907, dated 2026-12-02; 10-Q Q3-26 geographic table.
- **Stock reaction.** CRON closed at $3.315 on 2026-12-02 and $3.19 on 2026-12-03 (-3.8%). It has since drifted to $3.08. The post-earnings high close was $3.72 on 2026-11-05 (yfinance daily).
- **Five-year record.** The stock closed at $4.49 on 2021-12-09 (yfinance), so the 5-year return is -31%. Operating losses from 2020 to 2025 totalled **-$801.5M** (SEC XBRL annual OperatingIncomeLoss: -219.4, -292.0, -111.4, -84.8, -76.5, -17.4). Management has burned through roughly half of Altria's 2019 cash infusion before the current turnaround.

---

## 1. Verified Financial Baseline

| Metric | Value | Source | Period/date |
|---|---|---|---|
| Price (P0) | $3.08 | IBKR snapshot conid 308077703 | 2026-12-09 19:02:59 UTC |
| Basic shares outstanding | 366,471,299 | 10-Q cover, dei:EntityCommonStockSharesOutstanding, accn 0001656472-26-000075 | as of 2026-11-02 |
| RSUs outstanding | 5,085,838 (no strike, so 100% counted under TSM; time-vesting, no performance criteria) | 10-Q Q3-26 Note 8(c) | 2026-09-30 |
| Stock options | 588,317 at weighted-average strike C$5.68. That is **out of the money** at P0 = C$4.42 (USDCAD 1.43368, yfinance 2026-12-09), so 0 are counted under TSM. | 10-Q Note 8(b) | 2026-09-30 |
| DSUs | 905,079, carried as a financial liability ($2.99M), i.e. cash-settled. Excluded from the count; including them would give +0.9M shares. | 10-Q Note 8(d) | 2026-09-30 |
| Warrants / converts / term loans | **None issued by Cronos.** Cronos is a *lender*: it holds a C$30M High Tide junior secured convertible loan (carried at $17.6M) and the High Tide warrant ($4.7M). | 10-Q balance sheet, Note 3 | 2026-09-30 |
| **Fully diluted shares (TSM at P0)** | **371.56M** (372.46M if DSUs settled in shares) | derived: 366.471 + 5.086 + 0 | 2026-12-09 |
| Market cap | $1,128.7M basic / **$1,144.4M fully diluted** | derived at P0 | 2026-12-09 |
| Cash + restricted + ST investments + non-current interest-bearing deposits | **$840.6M** (cash 411.2 + restricted 3.8 + STI 330.0 + non-current GICs 95.6) | 10-Q balance sheet; Ex-99.1 "Other Data" | 2026-09-30 |
| Less: CanAdelaar closing cash (post-quarter) | -€42.5M = **-$47.6M** (EURUSD 1.1195 on 2026-10-15, yfinance) | 10-Q Note 15; 8-K accn 0001656472-26-000061 | 2026-10-15 |
| Pro-forma cash | **~$793.0M**, before Q4 operating cash flow and buybacks (not disclosed) | derived | ~2026-10-15 |
| Debt | **$0 financial debt**; lease obligations $1.2M. Stage-1 flag `DEBT_TAGS_ABSENT_ASSUMED_0` is **confirmed** on the balance sheet: total liabilities are $73.4M, none of it borrowings. | 10-Q balance sheet | 2026-09-30 |
| Non-controlling interest (50% partner in Cronos GrowCo) | $52.7M book. NCI took $9.56M of 9M-26 net income, so its fair value is above book (UNVERIFIED). | 10-Q balance sheet and income statement | 2026-09-30 |
| **Enterprise value** | **$342.0M** reported basis (mkt cap - 840.6 cash + 1.2 leases + 52.7 NCI); **$389.6M pro forma** for the CanAdelaar cash outflow; $366.6M excluding High Tide loan and other investments ($23.0M) | derived | 2026-12-09 |
| TTM revenue | **$206.2M** (+55.8% YoY vs $132.4M) | SEC XBRL RevenueFromContractWithCustomerExcludingAssessedTax, Q4-25..Q3-26 | TTM to 2026-09-30 |
| Pro-forma TTM revenue incl. CanAdelaar | ~$250.7M. CanAdelaar is ~€41.1M ≈ $44.5M on a 1H-26 annualized basis (base price €57.5M = "~1.4x net revenue"). | CanAdelaar closing PR, Ex-99.1, 8-K 0001656472-26-000061; EURUSD 1.0831 (yfinance 2026-12-09) | 1H-26 annualized |
| Gross margin | **46.6% TTM** (vs 43.4% prior TTM); Q3-26 50.9%; Q2-26 53.7% | SEC XBRL GrossProfit; Ex-99.1 | TTM to 2026-09-30 |
| Operating margin (GAAP) | **3.4% TTM** ($7.1M); Q3-26 14.2% ($9.0M); Q2-26 14.0% ($7.4M) | SEC XBRL OperatingIncomeLoss | TTM to 2026-09-30 |
| Adjusted EBITDA | $35.7M TTM (9M-26 $35.243M + Q4-25 $0.456M); Q3-26 $17.1M | Ex-99.1 Q3-26; FY25 10-K reconciliation ($10.110M FY25 vs $9.654M 9M-25) | TTM to 2026-09-30 |
| FCF (OCF - PP&E capex) | **$65.4M TTM** (OCF 81.1 - capex 15.7). **Caveat:** OCF includes ~$33.8M of interest received and a $12.1M income-tax refund. Excluding interest, FCF is ~$31.6M (15.3% margin); excluding both, ~$19.4M (9.4%). | SEC XBRL; 10-Q cash-flow statement; FY25 10-K (interest received $39.13M FY25 vs $32.148M 9M-25) | TTM to 2026-09-30 |
| SBC as % of revenue | 3.1% ($6.43M TTM) | SEC XBRL ShareBasedCompensation | TTM to 2026-09-30 |
| 3-year share count CAGR | **-0.9%/yr** diluted WASO (381.1M Q3-23 to 370.7M Q3-26). Basic count is -4.0% YTD (381.59M at 12/31/25 to 366.47M at 11/2/26) from buybacks of 15.46M shares / $42.3M in 9M-26. | SEC XBRL WeightedAverageNumberOfDilutedSharesOutstanding; 10-Q Note 9 | 2023-09-30 to 2026-11-02 |
| GAAP net income TTM | $68.7M. **Low quality:** it includes $36.5M of interest income and $33.7M of 9M-26 FX gains. | SEC XBRL ProfitLoss; Ex-99.1 | TTM to 2026-09-30 |
| P/B, P/TBV | 1.05x / 1.13x (equity attributable $1,071.9M; goodwill $64.0M; intangibles $7.7M) | 10-Q balance sheet | 2026-09-30 |
| Largest holder | **Altria Group: 156,573,537 shares**, 41.6% at the April 2026 proxy. That is **~42.7% of today's count** if Altria has not sold; buybacks raise its stake. | DEF 14A accn 0001656472-26-000021 (2026-04-24); FY25 10-K said 41.0% at 12/31/25 | 2026-04-24 |

Valuation snapshot (derived):
- Pro-forma EV is **$389.6M**. That is 1.55x pro-forma TTM revenue and **6.8x pro-forma TTM adjusted EBITDA**: $35.7M plus CanAdelaar's ~€19.8M ≈ $21.5M, where base price €57.5M = "2.9x 1H-26 annualized adjusted EBITDA" per the 8-K Ex-99.1.
- On a Q3 run-rate basis (4 x $17.1M + $21.5M ≈ $89.8M), EV is **~4.3x**.
- The adjusted EBITDA figures include 100% of GrowCo, half of whose economics belong to the NCI partner.

---

## 2. SEC filing & unit-economics forensics

Sources: 10-Q for Q3-26 (accn 0001656472-26-000075, filed 2026-11-05); Q3-26 earnings release Ex-99.1 (accn 0001656472-26-000074); FY25 10-K (accn 0001656472-26-000016); partial Q3-26 call transcript (EarningsWhispers, fetched 2026-12-09).

**Quarterly trajectory ($M; SEC XBRL quarterly series in the Stage-1 pack, reconciled to Ex-99.1):**

| Quarter | Revenue | YoY | Gross margin | GAAP op. income | OCF |
|---|---|---|---|---|---|
| Q4-25 | 44.5 | +47% | 36.4% | -7.5 | 11.8 |
| Q1-26 | 45.2 | +40% | 42.4% | -1.8 | 10.9 |
| Q2-26 | 53.0 | +58% | 53.7% | +7.4 | 24.0 |
| Q3-26 | 63.5 | +75% | 50.9% | +9.0 | 34.3 |

**Geographic mix** (10-Q Note 1, by customer location):

| Region | Q3-26 | Q3-25 | YoY | Share of Q3-26 revenue | 9M-26 |
|---|---|---|---|---|---|
| Canada | $35.1M | $23.1M | +52% | 55% | $89.2M |
| Israel | $15.1M | $11.4M | +33% (+19% constant currency per Ex-99.1) | 24% | $44.3M |
| Other countries (mainly Germany) | $13.2M | $1.9M | +614% | 21% | $28.2M |

- Revenue growth is mix-driven. Israel and Germany carry no excise tax; Canada pays heavy excise ($20.5M of $83.9M gross revenue in Q3-26).
- So the export markets are the margin engine. They are also exactly where the regulatory risk now sits (Israel duty, German MedCanG amendment).

**Backlog / RPO / NDR:** Not applicable. Cronos sells packaged consumer and medical product to provincial wholesalers and distributors on purchase orders. No RPO is disclosed, no XBRL RPO tag exists (Stage-1 pack: UNVERIFIED), and the 10-Q text has 0 hits for "backlog". NDR is not a relevant metric.

**Customer concentration** (10-Q Note 1(f)):
- **Three customers = 52% of Q3-26 net revenue before excise** ($43.8M), vs two customers = 46% in Q3-25. For 9M-26, two customers = 42%.
- 38% of accounts receivable is due from two customers.
- The customers are not named. They are presumably Canadian provincial boards and/or the Israeli and German distribution partners (UNVERIFIED).

**Incremental margins:**
- Last-4Q vs prior-4Q: ΔOperating income = +$28.4M (from -$21.3M to +$7.1M) on ΔRevenue = +$73.8M, an **incremental operating margin of 38.4%**.
- Opex fell from 52% to 37% of net revenue in Q3 YoY (CFO on the Q3 call). Total opex grew 23% YoY in Q3 vs revenue +75%.

**DSO and inventory:**
- DSO (AR / quarterly net revenue x 92): 64.1 days in Q3-26 vs 68.6 days in Q3-25. On gross (pre-excise) revenue it is 48.5 vs 51.0 days. Not deteriorating.
- DIO (inventory / quarterly COGS x 92): **169.9 days vs 253.2 days**. This is a large improvement: inventory is $54.5M vs $48.2M while COGS rose 69%.
- Inventory write-downs rose to $1.6M in Q3-26 from $0.5M, linked to discontinued lines (10-Q MD&A). This is small but worth watching.

**Quality-of-earnings flags:**
1. GAAP net income is dominated by interest income (TTM $36.5M) and FX. Core operating income was only $7.1M TTM.
2. TTM OCF includes a $12.1M tax-receivable inflow and a $12M working-capital inflow in Q3 (CFO on the call).
3. Adjusted EBITDA excludes SBC, the restatement-litigation and anti-dumping legal costs, and, from Q3-26, credit-loss provisions on GICs (Ex-99.1, Non-GAAP note).
4. 50% of GrowCo profit belongs to the NCI partner, and GrowCo's dividends to that partner were $3.7M in 9M-26.
5. Governance history includes an SEC/OSC Settlement Order over the 2019 and 2021 restatements, which led to loss of the Reg A/Reg D exemptions (Ex-99.1 forward-looking statements).

**The Israel duty: detail from the primary document** (Israeli preliminary decision PDF, translated from Hebrew):
- **Timeline:** complaint filed 2026-07-30 by Evergreen Solomon Pharma and Trichome; investigation opened 2026-08-05.
- **Market:** Israel's medical-cannabis market is about **63 tonnes/yr (2024-2025)**. The **import share rose from 27% (2023) to 51% (2025)**, per Ministry of Health data cited in the decision.
- **GrowCo pricing:** GrowCo's export price is **C$800-1,300/kg**, against a "normal value" of C$2,100-2,600/kg. That gives a dumping margin of 140.3% and an injury margin of 246.3%; under the lesser-duty rule the duty is **140.3%**. Other sampled exporters: Cielo 10.9%, "Alberta" 51.4%, Koots 19.5%, other cooperating exporters 30.6%, non-cooperating 246.3%.
- **Terms:** the provisional security runs for **six months**. Final findings go to an advisory committee and then to the Minister of Economy (decision §6).
- **Why it matters two ways:** this independently verifies GrowCo as the lowest-cost exporter in the sample, which is good for the moat argument. It also means GrowCo-sourced flower now faces a tariff 2-13x higher than its Canadian competitors' in Israel.
- **Mitigants:**
  - The 2024-25 case ended with the Finance Minister vetoing the duty in April 2025 (10-Q Note 10).
  - "Cronos Israel G.S. Cultivations" at Kibbutz Gan Shmuel appears in the decision's list of *local* producers, so some local sourcing may be possible. The extent is UNVERIFIED.
  - GrowCo flower could be redirected to Germany.

---

## 3. The nonlinear 1-5 year catalyst(s)

The strongest honest bull case rests on four separable levers:

1. **Export mix shift (live, trackable quarterly).**
   - "Other countries" revenue rose 7x YoY to $13.2M in Q3-26, led by Germany. Cronos and GrowCo flower is sold there without excise, which lifts consolidated ASP and gross margin (10-Q MD&A).
   - Germany imported ~201-205 t of medical flower in 2025, and Canada supplied 46% in 2025 and ~53% in Q1-26 (BfArM data via mmjdaily, cannabismarketcap and Prohibition Partners; secondary sources).
   - The CEO said "We still see growth ahead in Germany" but acknowledged "a real amount of price compression" (Q3 call).
   - The Canadian FOB flower export price fell from C$2,826/kg (2020) to C$2,168 (2025) and C$1,872 (Jan 2026), per Canna Monitor as quoted in the Israeli decision.
   - **KPI:** the "Other countries" line in each 10-Q.
2. **CanAdelaar, Netherlands (closed 2026-10-15).**
   - CanAdelaar is #1 by volume and revenue in the Wietexperiment (management survey), supplying "nearly all 69" coffee shops from a 540,000 sq ft greenhouse.
   - It was bought for €57.5M, about 2.9x 1H-26 annualized adjusted EBITDA (~€19.8M), plus an earnout of 0.5x normalized EBITDA for 2026 and 2027 (8-K 0001656472-26-000061).
   - It adds ~$44.5M of revenue and ~$21.5M of adjusted EBITDA from Q4-26, i.e. **+60% to TTM adjusted EBITDA**.
   - The nonlinear piece would be the Netherlands nationalizing the experiment. The program is scheduled to run to ~April 2029 with an optional 18-month extension (cannabizzz.nl; UNVERIFIED against official sources).
   - The CEO himself said national expansion is "certainly not something we would rely on" (Q3 call).
   - **Open risks:** the Bibob background review was still unresolved at closing, and a €12.5M DCMR odor penalty is proposed (8-K Item 1.01; seller indemnities apply).
3. **Capital deployment at distressed multiples.** $793M of pro-forma cash earns ~3-4%. If redeployed at CanAdelaar-like 3-5x EBITDA, every $100M adds $20-33M of EBITDA against a $390M EV. This is the single most controllable lever. Management has also bought back $42.3M of stock in 9M-26 under a $50M program that expires 2027-05-13 (10-Q Note 9).
4. **Regulatory binaries (low probability, high impact).**
   - (a) US: the DEA final rule (Federal Register 2026-08176, effective 2026-04-28) moved state-licensed *medical* marijuana to Schedule III. Broader rescheduling went through an 11-day evidentiary hearing in June-July 2026, and the ALJ recommendation was still pending as of September 2026 (Morgan Lewis). Schedule III alone does not let a Nasdaq/TSX issuer sell US THC; that needs descheduling or legalization (UNVERIFIED timing).
   - (b) Germany: adult-use commercial supply, status UNVERIFIED.
   - (c) An Altria buy-in of the remaining ~57%. There is no evidence of intent (UNVERIFIED).

**Dated or trackable negatives that offset these:**
- **Israel:** 140.3% provisional duty on GrowCo from ~2026-12-02 for six months; final determination expected around mid-2027.
- **Germany:** the MedCanG amendment (Bundestag Drucksache 21/3061, first reading 2025-12-18, committee hearing 2026-01-14) would ban first-time remote prescription and mail-order of flower. As of the GvW note (September 2026) it was still a draft. Final passage status as of 2026-12-09 is UNVERIFIED.
- **Seasonality:** the CFO flagged Q4 softness in Canadian provincial-board purchasing (Q3 call).

---

## 4. Moat & competitive reality

**Top 3 direct competitors (with evidence):**
1. **Tilray Brands (TLRY).**
   - It is in Cronos' own 10-K performance-graph peer group (FY25 10-K Item 5).
   - Prohibition Partners' 2024 Canada report put Tilray at ~10% Canadian share vs Cronos at 5-6%.
   - Tilray is also a major German medical supplier (UNVERIFIED share).
   - yfinance (2026-12-09): EV/Sales 0.44x, operating margin -6%.
2. **Organigram Global (OGI).**
   - It is in the 10-K peer group and had ~7% Canadian share (Prohibition Partners 2024).
   - It is the main rival in edibles and vapes (UNVERIFIED current share).
   - yfinance: EV/Sales 0.57x, revenue growth +49%.
3. **Village Farms (VFF).**
   - It had ~8% Canadian share (Prohibition Partners 2024).
   - Its subsidiary **Leli Holland is one of the ten licensed Wietexperiment growers**, the direct competitor to CanAdelaar (Village Farms press releases, 2026).
   - yfinance: EV/Sales 1.11x, EV/EBITDA 5.0x.

In Israel, the competitors are domestic growers (Trichome, Evergreen Solomon Pharma; the complainants) and other Canadian exporters that now hold a tariff advantage: Cielo at 10.9%, Koots at 19.5%, 13 named exporters at 30.6%.

**What is defensible (verified):**
- **Brand share in Canada** (Ex-99.1, Hifyre data):
  - Spinach is the #2 cannabis brand nationally (6.3% share).
  - It is #1 in edibles for nine straight quarters (21.8% share).
  - It is #1 in vapes for three straight quarters (11.4%).
  - Spinach retail sales grew +41% YoY vs national retail sales growth of +1%.
- **Low-cost flower:** GrowCo's export price is the lowest of the sampled Canadian exporters in the Israeli decision.
- **Altria (~42.7% holder)** is an aligned large incumbent rather than a threat.
- **No hyperscaler-style threat:** large consumer-staples companies are kept out of THC by US federal illegality and stock-exchange rules.

**What is not defensible:**
- Canadian cannabis is a near-zero-growth market (+1% nationally, Hifyre via Ex-99.1) with a 0.4-0.6x EV/Sales peer valuation (yfinance).
- Brand share in vapes and edibles has historically rotated quickly (UNVERIFIED).
- Export pricing is falling roughly 5-10%/yr (Canna Monitor via the Israeli decision).
- Export markets are policy-dependent: Israel's duty, Germany's MedCanG.

**Hiring, reviews, supply chain:**
- 610 full-time employees at 12/31/25: 507 in Canada, 36 in the US, 67 in Israel (FY25 10-K Human Capital). Hiring trends since then: UNVERIFIED.
- Consumer reviews: UNVERIFIED (not searched beyond retail-share data).
- Supply chain: supply comes mostly from 50%-owned GrowCo under a right to buy up to 70% of its output (FY25 10-K). GrowCo expanded in late 2025, and "tight flower supply" persists (CEO, Q3 call).

---

## 5. Reverse-engineered math bridge

**Common assumptions:**
- Start: pro-forma cash $793M; FD shares 371.6M; non-operating loans and investments $23.0M; leases $1.2M.
- Year 3 = FY2029 and Year 5 = FY2031. "EBITDA" = consolidated adjusted EBITDA, 100% of GrowCo.
- The NCI partner's claim on GrowCo is deducted explicitly at an estimated value (UNVERIFIED; book is $52.7M).
- Interest is 3.0% on cash, after tax.
- Operating FCF excludes interest.
- Buybacks retire shares at the P0 path. SBC adds +0.8%/yr of shares: TTM SBC is 3.1% of revenue, and outstanding RSUs are 1.4% of shares.
- The CanAdelaar earnout is ~$10M per year in 2027 and 2028 (0.5x normalized EBITDA; estimate).
- No dividends.

**Exit multiples, justified vs peers** (yfinance 2026-12-09; some peers report in CAD, so treat as indicative):

| Peer | EV/Sales | EV/EBITDA |
|---|---|---|
| Tilray | 0.44x | – |
| Canopy | 0.50x | – |
| Organigram | 0.57x | 10.8x |
| Aurora | 0.58x | – |
| SNDL | 0.38x | – |
| High Tide | 0.41x | 8.4x |
| Village Farms | 1.11x | 5.0x |
| Green Thumb | 1.27x | 6.0x |
| Curaleaf | 2.14x | 13.8x |
| Altria | – | 11.9x |

- Bear at 6x EBITDA ≈ 0.6x sales, in line with the Canadian LP peers.
- Base at 9x, between Green Thumb/Village Farms and Curaleaf/Altria.
- Bull at 20-22x. **That is above every current peer.** It requires a legalization-driven sector re-rating. CRON's own monthly close peaked at $21.64 in February 2019 (yfinance), during the last cannabis mania.

| Line ($M unless noted) | Bear FY29 | Bear FY31 | Base FY29 | Base FY31 | Bull FY29 | Bull FY31 |
|---|---|---|---|---|---|---|
| Revenue | 232 | 244 | 330 | 390 | 550 | 900 |
| Revenue logic | Israel duty sticks; Germany price compression and MedCanG; Canada flat | (same) | Revenue +16% in FY27 (vs consensus ~+25%), then ~10%/yr; CanAdelaar steady | (same) | Germany/EU scale; Israel duty vetoed; Dutch nationalization; ~$500M of accretive M&A incl. US re-entry after reform | (same) |
| Adj. EBITDA margin | 10% | 10% | 19% | 21% | 24% | 27% |
| Adj. EBITDA | 23 | 24 | 63 | 82 | 132 | 243 |
| Operating FCF margin (ex interest) | 4% | 4% | 10% | 12% | 13% | 15% |
| Tax rate / interest income after tax | 15% / $15M | 15% / $15M | 18% / $17M | 20% / $17M | 20% / $12M | 25% / $12M |
| Capital allocation | $40M/yr buybacks; $150M value-neutral M&A (FY28) | $30M/yr buybacks | $45M/yr buybacks; $100M M&A (FY28) | $45M/yr buybacks | $500M M&A FY27-29; $20M/yr buybacks | – |
| Net cash at date | 581 | 570 | 676 | 705 | 411 | 668 |
| Diluted shares (yearly: +0.8% SBC, minus buybacks; no converts/warrants/raises) | 341M | 316M | 336M | 316M | 361M | 367M |
| Exit multiple | 6x EBITDA | 6x | 9x | 9x | 22x | 20x |
| EV | 139 | 146 | 564 | 737 | 2,904 | 4,860 |
| + net cash + non-op $23M - NCI - leases | -70 NCI | -75 NCI | -100 NCI | -110 NCI | -150 NCI | -200 NCI |
| **Equity value** | **672** | **663** | **1,162** | **1,354** | **3,187** | **5,350** |
| **Implied price** | **$1.97** | **$2.10** | **$3.45** | **$4.29** | **$8.83** | **$14.59** |
| **Multiple of P0** | **0.64x** | **0.68x** | **1.12x** | **1.39x** | **2.87x** | **4.74x** |

(Computed in `/tmp/claude-0/s/834364320345/scratchpad/CRON/model.py`.)

**Sanity checks:**
- The bear case is not hypothetical. CRON's 2023 monthly closes ran $1.75-2.52 (yfinance) with ~$860M of cash, i.e. **below net cash**.
- The base FY27 revenue of $265M sits below the Yahoo consensus of C$399.0M (≈ US$278M at 1.4337 USDCAD; 5 analysts).

**What MUST be true for 10x ($30.80; ~$11.4B equity at 371.6M shares, or $11.2B at 365M):**
- With ~$0.6B net cash left after M&A and an NCI claim of ~$0.3B, the required EV is **~$11.0B**. At 22x, that is **~$500M of adjusted EBITDA**: ~$2.0B of revenue at a 25% margin, ~8x today's pro-forma revenue and ~9x pro-forma adjusted EBITDA.
- Realistically that needs all of the following:
  - (i) US federal descheduling or legalization that lets a Nasdaq/TSX issuer own US THC assets;
  - (ii) Cronos and Altria deploying the cash balance into US/EU assets at ≤6x EBITDA without destroying value;
  - (iii) EU adult-use commercialization (Germany pillar-2 and/or Dutch nationalization);
  - (iv) a sector re-rating to >20x EBITDA sustained into the exit.
- None of these is currently scheduled with a firm date.

**Minimum conditions for 5x ($15.40; ~$5.6-5.7B equity):**
- EV of **~$5.2B**, given ~$0.65B net cash and ~$0.2B NCI. That means **~$260M of adjusted EBITDA at 20x**, or ~$520M at 10x.
- So the minimum is roughly a **4.5x increase in pro-forma adjusted EBITDA** (from $57M) *and* a mania multiple, or a ~9x increase at a normal multiple.
- In practice that means **~$1.0B of revenue by FY2031** (≈ 4x pro-forma TTM). That is achievable only with large accretive M&A plus at least one regulatory binary breaking Cronos' way.
- Even the bull row above lands at 4.74x, just short.

---

## 6. Probabilities

**Scenario probabilities:** Bear 0.35 / Base 0.57 / Bull 0.08 (sum 1.00).
- **Bear at 35%** reflects three things: the new Israel duty on ~24% of revenue; the pending German MedCanG restrictions; and the company's 2020-2025 history of capital destruction (-$801.5M cumulative operating losses).
- **Base at 57%** reflects verified momentum: four quarters of 40-75% growth, two straight quarters of GAAP operating profit, and a self-funding business.
- **Bull at 8%** needs several independent good outcomes at once.
- Probability-weighted Y5 value ≈ $4.35 (1.41x).

**Adjustment chain for P5_touch.** Base rate: P(touch ≥5x in 60 months) for $150M-$5B starts is 2.8%-7.9%, typically ~6% (05_calibration/base_rates.json; survivor-biased upward).

| Step | Factor | Running value | Reason |
|---|---|---|---|
| Start | – | 6% | Base rate |
| Cash ballast | x0.5 | 3% | ~70% of market cap is net cash (pro-forma $793M vs $1,129M). A 5x stock needs a **~13x increase in EV** ($390M to ~$5.2B), unlike the typical base-rate company where EV ≈ market cap. |
| Verified inflection | x1.6 | 4.8% | TTM revenue +55.8%; Q3 +75%; 38% incremental operating margin; adjusted EBITDA run-rate ~$90M pro forma vs $390M EV; $0.8B of dry powder; CanAdelaar bought at 2.9x EBITDA (SEC filings above) |
| Export-market policy risk | x0.7 | 3.4% | Israel 140.3% provisional duty on GrowCo (2026-12-02; Israel = 24% of Q3 revenue, excise-free); German MedCanG flower restrictions pending; CEO-acknowledged German price compression |
| Sector volatility / regulatory-binary optionality | x1.3 | **~4.4%** | Cannabis equities re-rate violently on legalization headlines: CRON's monthly close went from a $6.05 low in 2018 to $21.64 in February 2019, a 3.6x move. US rescheduling is pending. |

- **P5_touch = 4.5%** (rounded).
- Cross-check with a GBM touch model using CRON's realized vol of 40.2% (1y) and 44.5% (3y) under martingale drift: 3.0%-4.4%. Consistent.

**P5_terminal:** base rate 0.9%-5.9% (typically ~2.5%) x0.5 x1.6 x0.7, with no volatility uplift for a terminal measure, gives **~1.4%, rounded to 1.5%**. GBM cross-check: 1.3%-1.7%. Only the right tail of the bull scenario reaches 5x at Y5 (bull central case = 4.74x), so P5_terminal (1.5%) < P(bull) (8%). Consistent.

**P10_touch:** base rate 0.5%-2.4% (typically ~1.2%) x0.5 x1.6 x0.7 x1.3 gives **~0.9%, rounded to 0.8%**. GBM cross-check: 0.3%-0.6%. A 10x requires ~$500M of EBITDA (~9x pro forma) at a 20x+ multiple.

**Consistency:** P10_touch (0.8%) ≤ P5_touch (4.5%); P5_terminal (1.5%) ≤ P5_touch. **CIO bar: P5_touch > 50%. CRON clears ~1/11th of it. Result: NO.**

---

## 7. Variant perception

**Consensus** (yfinance, CAD, fetched 2026-12-09):
- FY2026 revenue C$318.3M (5 analysts; low/high C$303.1M/C$325.1M).
- FY2027 revenue C$399.0M (+25.4%; 5 analysts).
- FY2026 normalized EPS C$0.259 and FY2027 C$0.253 (5 analysts). Flat EPS in FY27 implies the Street already expects interest income to fall and margins to plateau.
- Yahoo's price target field shows a single target of $2.93, which looks stale.
- The latest rating action is Zuanic & Associates initiating at Overweight on 2026-10-13.
- 24/7 Wall St claims Q3 revenue "missed" a $73M estimate. UNVERIFIED and inconsistent with Yahoo's CAD consensus.

**What the market may be missing (bull variant):**
- The market treats CRON as a cash box with a fading operating business: P/TBV is 1.13x, and the stock traded below cash in 2023.
- The operating business is now worth more than the ~$390M EV implies. Q3 adjusted EBITDA annualizes to $68M, plus ~$21.5M from CanAdelaar, giving ~4.3x EV/run-rate EBITDA. Peers trade at 5-14x.
- If management keeps buying EBITDA at ~3x and buying back stock below intrinsic value, a 1.5-2.5x over five years is plausible without any regulatory help.

**What the bull may be missing (bear variant; this is new information):**
- The Israel provisional duty of 140.3% on GrowCo, dated 2026-12-02, landed after the Q3 print. The stock fell only ~4% on it.
- Israel ($60M annualized) is excise-free and likely higher-margin than Canada (UNVERIFIED: no regional margin disclosure).
- If the duty becomes final and is not vetoed this time, FY27 consensus (+25%) looks too high.
- Germany's growth faces both price compression and a pending flower-prescription crackdown.

**Net:** the variant perception supports "cheap with a floor", not "5-10x".

---

## 8. Data gaps and UNVERIFIED items

- **Israel duty impact.** Cronos had filed no 8-K on the 2026-12-02 provisional duty (EDGAR list checked 2026-12-09; last filing is a Form 4 dated 2026-11-12). Still unknown: what share of Israel revenue is GrowCo-sourced vs Peace Naturals or local Cronos Israel cultivation; whether the "security" is cash-collected or bonded; and whether a petition (15-day window) was filed.
- **Regional margins.** Gross margins by geography are not disclosed (single segment).
- **CanAdelaar financials** are management-provided, unaudited, Dutch GAAP, 1H-26 annualized. The earnout fair value is undetermined (10-Q Note 15). The Bibob review outcome and the DCMR €12.5M penalty are pending.
- **Q4-26 cash flows.** Buybacks and cash balance after 2026-09-30, other than the CanAdelaar closing payment, are not disclosed.
- **NCI fair value** (GrowCo 50% partner) is UNVERIFIED; book is $52.7M.
- **Germany policy and data.** MedCanG amendment final passage status is UNVERIFIED. German import and price figures come from secondary aggregators.
- **Dutch Wietexperiment** end date (~April 2029 + 18 months) is from an industry site (cannabizzz.nl). UNVERIFIED against government sources.
- **US rescheduling.** The ALJ recommendation and final broader rule status as of 2026-12-09 are UNVERIFIED.
- **Call and Investor Day.** The full Q3-26 transcript was not obtained; only a partial EarningsWhispers extraction was used. Investor Day (2026-09-24) targets were not found.
- **Customers.** Identities of the three >10% customers (52% of Q3 gross revenue) are not disclosed.
- **Competitor shares.** Current (2026) Canadian LP market shares by company are UNVERIFIED; the Prohibition Partners figures date from 2024.
- **Peer data quality.** Peer multiples are yfinance-computed and some mix CAD/USD; treat as indicative.
- **Altria's stake.** Current holding is UNVERIFIED after the April 2026 proxy. ~42.7% assumes no sales.
- **Not checked:** hiring trends and consumer reviews.

---

## 9. Sources

- IBKR `get_price_snapshot`, conid 308077703 (SMART, REALTIME), 2026-12-09 19:02:59 UTC: last $3.08, bid/ask $3.07/$3.08, 52-week range $2.38-$3.91.
- SEC 10-Q for the quarter ended 2026-09-30, accn **0001656472-26-000075**, filed 2026-11-05: https://www.sec.gov/Archives/edgar/data/1656472/000165647226000075/cron-20260930.htm
- SEC 8-K Q3-26 results, Ex-99.1, accn **0001656472-26-000074**, filed 2026-11-05: https://www.sec.gov/Archives/edgar/data/1656472/000165647226000074/pressreleaseq32026qformat.htm
- SEC 8-K CanAdelaar closing (Items 1.01/2.01/7.01), accn **0001656472-26-000061**, filed 2026-10-15; Ex-99.1: https://www.sec.gov/Archives/edgar/data/1656472/000165647226000061/exhibit991-pressreleasexcr.htm
- SEC 8-K SPA second amendment, accn 0001656472-26-000058, filed 2026-09-11.
- SEC 10-K FY2025, accn **0001656472-26-000016**, filed 2026-02-26: https://www.sec.gov/Archives/edgar/data/1656472/000165647226000016/cron-20251231.htm
- SEC DEF 14A, accn **0001656472-26-000021**, filed 2026-04-24 (Altria 156,573,537 shares, 41.6%).
- SEC submissions JSON, CIK0001656472 (filing list checked 2026-12-09); SEC XBRL companyfacts via Stage-1 pack `01_screen/data/shortlist_enriched/CRON.json` (fetched 2026-12-09T17:04Z).
- Israel Ministry of Economy and Industry, Trade Levies Commissioner, preliminary decision "Dumped imports of medical cannabis inflorescences from Canada" (ref. 2026-1129-4-160381): https://www.gov.il/BlobFolder/reports/dumping-inquiry-cannabis-26-2/he/dumping_cannabis2026-2_Preliminary-Decision-Cannabis-2026.pdf (fetched and text-extracted 2026-12-09).
- Jerusalem Post, "temporary dumping duty of up to 246.3%", dated 2026-12-02: https://jpost.com/business-and-innovation/all-news/article-916907
- Q3-26 call (partial transcript): https://www.earningswhispers.com/transcript/CRON/Q32026 (fetched 2026-12-09).
- 24/7 Wall St Q3-26 note (UNVERIFIED estimate claim): https://247wallst.com/cards/cronos-group-q3-2026-earnings-cron-01m6nve00whacfkpayfdjnb1b0
- German MedCanG amendment:
  - GvW blog, September 2026: https://www.gvw.com/en/news/blog/detail/medical-cannabis-in-transition-the-key-changes-introduced-by-the-amendment-to-the-medcang
  - Bundestag Drucksache 21/3061: https://dserver.bundestag.de/btd/21/030/2103061.pdf
  - Bundestag text archive: https://www.bundestag.de/dokumente/textarchiv/2025/kw51-de-cannabis-1129260
- US rescheduling:
  - Federal Register 2026-08176 (2026-04-28): https://govinfo.gov/content/pkg/FR-2026-04-28/html/2026-08176.htm
  - Morgan Lewis (September 2026): https://www.morganlewis.com/de/pubs/2026/09/high-time-for-a-change-post-dea-hearing-broader-marijuana-rescheduling-questions-remain
- German imports:
  - https://www.mmjdaily.com/article/9820161/germany-s-medical-cannabis-imports-cross-200-tons
  - https://cannabismarketcap.io/news/canada-captures-50-of-german-cannabis-market-in-q1-2026
  - https://prohibitionpartners.com/2025/09/25/germany-medical-cannabis-market-overview-2025/
- Canadian LP shares (2024): https://prohibitionpartners.com/2024/11/02/north-america-canada-the-global-cannabis-report-5th-edition/
- Dutch Wietexperiment:
  - https://cannabizzz.nl/en/news/what-happens-after-wietexperiment-ends-2026
  - Village Farms/Leli Holland: https://finviz.com/news/418885/village-farms-international-reports-q3-2026-results-driven-by-record-cannabis-revenues
- yfinance 1.8 (fetched 2026-12-09): CRON info, revenue and earnings estimates (CAD), price targets, upgrades/downgrades, daily/monthly price history, realized vol; peer info (TLRY, CGC, OGI, ACB, SNDL, VFF, GTBIF, CURLF, HITI, MO); FX (CAD=X 1.43368, EURUSD=X 1.0831 and 1.1195 on 2026-10-15).
- Base rates: `05_calibration/base_rates.json` (computed 2026-12-09).
- Stage-1 inputs: `01_screen/shortlist.json` (CRON entry), `01_screen/data/triage/web_notes.json`, `01_screen/screen_report.md` §4-5.
