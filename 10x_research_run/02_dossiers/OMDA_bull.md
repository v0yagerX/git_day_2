# OMDA: Stage-2 Bull Dossier (archetype A)

## 0. Header

| Field | Value |
|---|---|
| Ticker | OMDA (Nasdaq), IBKR conid 789886445 |
| Company | Omada Health, Inc. (CIK 1611115; FY = calendar year; IPO 2025-06-06; emerging growth company) |
| Archetype | A |
| **P0** | **$12.24**. Source: IBKR `get_price_snapshot` last (SMART, status REALTIME), ts 1796839985 = **2026-12-09 18:13:05 UTC**. Bid/ask $12.24/$12.26; prior close $12.35. Cross-check: yfinance currentPrice $12.225 (2026-12-09). |
| Date | 2026-12-09 |
| 5x / 10x price | $61.20 / $122.40. On ~81-85M diluted shares by 2031, that is ~$5.0B / ~$10B of equity. |
| One-line thesis | A newly GAAP-profitable virtual cardiometabolic-care platform (TTM revenue +43%, Q3 services gross margin 84.5%, $243M net cash, no debt) at 1.8x EV/TTM sales. The bull case is real but only gets to ~2x in the central case. A 5-10x needs ~28% growth for five years, a Hinge-like 7x+ sales multiple, and a clean renewal of the Cigna/Evernorth book, which is 63% of revenue and whose master agreement expires 2026-12-31. **Verdict: the honest answer to ">50% for 5-10x" is NO (P5_touch ~4%).** |

Context the bull must face up front (IBKR `misc_statistics` and yfinance daily closes, fetched 2026-12-09):
- **Price history.** The IPO priced at $19 and closed $23.00 on day one (2025-06-06). The all-time-high close is $26.78 (2025-10-28). The stock fell to $10.94 (2026-02-11), recovered to a $25.45 26-week high (Aug 2026), and has since fallen 52% to $12.24.
- **Earnings reaction.** The stock fell **-20.4%** after Q3 results ($18.95 on 2026-11-05 to $15.09 on 2026-11-06, yfinance). It then slid to $11.83 (2026-11-25).
- **The 5x target is above any price the stock has ever traded.** $61.20 is 2.3x the all-time-high close.

---

## 1. Verified Financial Baseline

| Metric | Value | Source | Period/date |
|---|---|---|---|
| Price (P0) | $12.24 | IBKR snapshot conid 789886445 | 2026-12-09 18:13:05 UTC |
| Basic shares outstanding | 62,037,725 | 10-Q cover, dei:EntityCommonStockSharesOutstanding, accn 0001628280-26-071654 | as of 2026-11-03 |
| Stock options outstanding | 7.631M | 10-Q Q3-26 Note 6 (shares reserved table) | 2026-09-30 |
| Option weighted-average exercise price | Last disclosed: **$7.69** on 10.874M options (FY25 10-K, accn 0001628280-26-015637). Derived for 9/30/26: **~$8.20**. Derivation: 3.109M options exercised in 9M-26 for $19.98M (avg $6.43, from the 10-Q equity rollforward and cash-flow statement); ~0.13M forfeited; no options granted since Q3-25 (10-K). | 10-K Note; 10-Q; derived | 2025-12-31 / 2026-09-30 |
| RSUs outstanding | 3.595M (unvested table: 3.585M at $15.28 grant-date fair value) | 10-Q Q3-26 Notes 6-7 | 2026-09-30 |
| Warrants / converts / preferred | **None.** All warrants were exercised at the IPO; all preferred converted into 39.4M common shares. | 10-Q Q3-26 Note 6 | 2026-09-30 |
| **Fully diluted shares (treasury-stock method at P0)** | **68.15M** = 62.038 basic + 2.519 net option shares (7.631 x (1 - 8.20/12.24)) + 3.595 RSUs. Gross, with every option exercised: 73.26M, which brings in ~$62.6M of cash. | derived | 2026-12-09 |
| Diluted WASO (Q3-26) | 67.121M | XBRL us-gaap:WeightedAverageNumberOfDilutedSharesOutstanding | Q ended 2026-09-30 |
| Market cap | $759.3M basic / **$834.2M fully diluted** | P0 x shares | 2026-12-09 |
| Cash + ST investments | **$243.151M** (all cash and equivalents; no ST investments) | 10-Q balance sheet; XBRL CashAndCashEquivalentsAtCarryingValue | 2026-09-30 |
| Debt | **$0.** The term debt was repaid in Q3-25 ($30.96M repayment and $2.1M extinguishment loss). The balance sheet shows only $75.4M of current liabilities and no lease or non-current liabilities. There are no converts and no royalty or synthetic-royalty financing. The Stage-1 flag `DEBT_TAGS_ABSENT_ASSUMED_0` is **confirmed benign**. | 10-Q Q3-26 balance sheet and cash-flow statement (9M-25 column) | 2026-09-30 |
| Enterprise value | **$591.0M** (FD market cap minus cash); $516.2M on basic shares | derived | 2026-12-09 |
| TTM revenue | **$333.0M**, +43.3% YoY (prior TTM $232.3M). Q3-26: $91.3M, +34.2%. | XBRL RevenueFromContractWithCustomerExcludingAssessedTax (Q4-25 + Q1-Q3-26) | TTM to 2026-09-30 |
| FY26 guidance | Revenue $344-346M (+33% at midpoint); adj. EBITDA $32-34M. Raised from an **initial** guide of $312-322M and $7-15M (2026-03-05). | 8-K Ex-99.1, accn 0001628280-26-070989 and 0001628280-26-015153 | 2026-11-05 |
| Gross margin | **70.7% TTM** (64.3% prior TTM). Q3-26: 75.9% GAAP / 78% non-GAAP. Services gross margin in Q3-26 is **84.5%** (79.9% in Q3-25). Hardware runs at a **gross loss**: -$12.4M in 9M-26. | XBRL GrossProfit; 10-Q income statement | TTM / Q3-26 |
| Operating margin (GAAP) | **2.1% TTM** ($6.9M) vs -9.6% prior TTM. Q3-26: 5.3% ($4.8M). | XBRL OperatingIncomeLoss | TTM to 2026-09-30 |
| Net income | $14.0M TTM. About $7-8M of it is interest income (9M-26 interest income $5.6M). | XBRL NetIncomeLoss; 10-Q | TTM |
| Adj. EBITDA (company) | ~$32M TTM (9M-26 $24.1M + Q4-25 $8M) | Ex-99.1 Q3-26 and Q4-25 | TTM |
| FCF | **$22.5M TTM (6.8% margin)** = OCF $28.7M minus PP&E $0.5M minus capitalized software $5.7M. Note that 9M-26 company-defined FCF is only **$2.5M**; the TTM figure is carried by a seasonal Q4-25 ($20.0M). | XBRL NetCashProvidedByUsedInOperatingActivities, PaymentsToAcquirePropertyPlantAndEquipment, PaymentsToDevelopSoftware; Ex-99.1 | TTM / 9M-26 |
| SBC as % of revenue | **5.8% TTM** ($19.4M); 6.4% in Q3-26 and rising ($5.85M vs $3.54M in Q3-25). 3.43M RSUs were granted in 9M-26, equal to 5.5% of basic shares. | XBRL AllocatedShareBasedCompensationExpense; 10-Q Note 7 | TTM |
| 3-year share count CAGR | **Not meaningful.** The IPO converted 118.2M preferred into 39.4M common in Jun-2025. **Post-IPO basic share growth is +7.75% in 15 months (~6.1%/yr)**, from 57.575M (2025-08-05) to 62.038M (2026-11-03), driven mainly by option exercises. The plan has a 5%/yr evergreen plus a 1%/yr ESPP evergreen. | XBRL dei cover-page series (companyfacts); 10-Q Note 7 | 2025-08 to 2026-11 |
| Federal NOLs | $358.2M, with $15.8M of federal R&D credits | 10-K FY25 tax note | 2025-12-31 |
| Valuation | EV/TTM sales **1.77x**; EV/FY27 consensus sales ($412.5M) 1.43x; EV/TTM GAAP EBITDA ($13.1M) 45x; EV/FY26 guided adj. EBITDA ($33M) ~18x | derived; yfinance revenue_estimate | 2026-12-09 |
| Consensus | FY26 revenue $345.2M, FY27 **$412.5M (+19.5%)**; FY27 normalized EPS $0.69. Price targets: mean $26.5, median $25, low $19, high $35 (12 analysts, rating "buy"). | yfinance revenue_estimate / earnings_estimate / info | fetched 2026-12-09 |
| Short interest | 8.87M shares = 14.6% of float; 6.6 days to cover | yfinance info | fetched 2026-12-09 |
| Ownership | Institutions 95.7%, insiders 2.1%. Cigna Investments holds 3.44M shares (5.55%). | yfinance major/institutional holders (13F 2026-09-30); DEF 14A | 2026-09-30 |

---

## 2. SEC filing and unit-economics forensics

Sources:
- 10-Q Q3-26: accn 0001628280-26-071654, filed 2026-11-06.
- Q3-26 earnings release: 8-K Ex-99.1, accn 0001628280-26-070989, 2026-11-05.
- FY25 10-K: accn 0001628280-26-015637.
- DEF 14A: accn 0001628280-26-027923, 2026-04-28.
- Q3-26 call: Motley Fool auto-summary via webull.com, a secondary source.

**2.1 Customer concentration is the single most important fact.**

The 10-Q Note 2 concentration table:

| Partner | % of AR 9/30/26 | % of Q3-26 revenue | % of 9M-26 revenue |
|---|---|---|---|
| Partner A (Cigna affiliate) | 18% | 30% | 31% |
| Partner B (Cigna affiliate) | 42% | 33% | 33% |
| **Cigna affiliates combined** | **60%** | **63%** | **64%** |

- Related-party (Cigna) revenue was **$57.7M of $91.3M in Q3-26** ($53.7M services + $4.0M hardware). It was **$165.0M of $257.2M in 9M-26** (10-Q income-statement footnotes).
- Cigna affiliates paid Omada $145.0M in cash in 9M-26 (10-Q Note 8).
- The **top five health-plan/PBM partners account for 78% of revenue** in Q3-26 and 9M-26, up from 76% and 75% (10-Q MD&A).

**Contract terms (DEF 14A, "Commercial Arrangements with Cigna").**
- "The expiration date of the MSA will be **December 31, 2026** ... the expiration date for the Evernorth Deployments of our cardiometabolic programs is December 31, 2026, and the termination date for the Evernorth Deployments of Omada for MSK will be **March 8, 2027**."
- Evernorth "may also terminate any SOW **for convenience**."
- The Ancillary Services Agreement with Cigna Health Corp "continues year-to-year," and either party may terminate for convenience.
- Both agreements carry **most-favored-nation "pricing protection"**: if Omada prices lower for third parties, Omada must prospectively match that lower price for Cigna/Evernorth populations.
- **No amendment extending the MSA has been filed.** The FY25 10-K lists Amendment No. 3 (2025-10-29) as the latest. The Q1, Q2 and Q3-26 10-Q exhibit indexes contain no Evernorth amendment, and there was no 8-K Item 1.01 in the past 12 months (Stage-1 pack `k8_101_12m: []`). The Q3 call did not mention Cigna or Evernorth.
- **Renewal status as of 2026-12-09: UNVERIFIED.** Renewals of this kind are often papered late, so non-renewal is not implied. Still, the largest revenue relationship is up for renegotiation inside three weeks, under an MFN clause, while employer GLP-1 coverage is shrinking.

**2.2 Backlog / RPO.** Not disclosed. Omada uses the ASC 606 practical expedient, and "future performance obligations beyond one year were not material" (10-K FY25, revenue recognition note). Revenue is mostly monthly per-member billing in arrears, so there is **no backlog cushion**.

**2.3 Retention / NRR.**
- Net dollar retention is **not disclosed**.
- The 10-K cites a "three-year average customer retention rate of over 90%" and customer satisfaction above 90%.
- The Q3 call cited member retention of 58% (vs 43% in Q4-24) and average member tenure of ~2 years 4 months (+10% YoY). The tenure figure is also in Ex-99.1.

**2.4 Pricing is drifting down, not up.**
- 10-Q MD&A: Q3 services revenue rose $22.2M. That consisted of +$24.6M from members (average members +41%), offset by **-$2.9M "primarily attributable to lower average service fees per member"** and a shift of revenue allocation to hardware. In 9M-26 the offset was -$6.5M.
- TTM revenue per total member is $294, +5% YoY (Ex-99.1), helped by mix and tenure.
- Q3 call: performance guarantees have become "more and more prevalent." Competitors market **100% of fees at risk**.

**2.5 Incremental margins** (last 4 quarters vs prior 4; XBRL quarterly series):

| | Prior TTM (Q4-24 to Q3-25) | TTM (Q4-25 to Q3-26) | Delta | Incremental |
|---|---|---|---|---|
| Revenue | $232.3M | $333.0M | +$100.7M | - |
| Gross profit | $149.4M | $235.4M | +$86.0M | **85% incremental GM** |
| Operating income | -$22.4M | +$6.9M | +$29.2M | **29% incremental op. margin** |

Operating leverage is real. Non-GAAP opex fell to 64% of revenue in Q3-26 (65% in Q3-25). TTM non-GAAP cost of revenue per member fell to $81 from $94 (call).

**2.6 Working capital.**
- **DSO improved**: 48.6 days in Q3-26 vs 56.0 days in Q3-25 (AR $48.2M vs $41.4M on quarterly revenue x 92 days; it was 42.0 days at Q4-25). Cigna is 60% of AR.
- **Inventory** (finished-goods devices) rose to $4.9M from $3.1M YoY. That is ~51 days of hardware COGS vs ~28 days a year ago. The absolute amount is immaterial.
- **Deferred revenue fell 4.9% YoY** ($25.8M vs $27.2M) while revenue grew 34%; $19.2M of it is Cigna-related. This is a mild negative for forward visibility.
- 9M-26 OCF was only $7.3M because AR grew $15.9M and prepaids $6.6M.

**2.7 Q4 and 2027 set-up (deceleration).**
- FY26 guidance implies **Q4-26 revenue of $86.8-88.8M, +14.5% to +17.1% YoY**, below Q3's $91.3M. Implied Q4 adj. EBITDA is $7.9-9.9M (derived from guidance minus 9M actuals).
- Management guided total members down slightly in Q4 and gave **no 2027 guidance**. It declined to quantify 2027 covered lives (call summary).
- Revenue growth has run 58% → 42% → 43% → 34% → ~16% (Q4 implied).

**2.8 Insider activity.**
- The CEO, CFO, President (incoming CEO) and principal accounting officer made regular **exercise-and-sell** transactions at $20-25 from Jul-Oct 2026 (yfinance `insider_transactions`, SEC Form 4 feed). An example: the CFO sold 35,600 shares at $22.76-23.09 on 2026-07-07.
- There were **no open-market purchases** (Stage-1 pack: 0 buyers in 6 months).
- CEO transition: Sean Duffy becomes Executive Chair and Wei-Li Shao becomes CEO on 2027-01-01 (8-K 2026-08-06). The CFO also became principal accounting officer on 2026-12-07 (8-K 2026-11-23, accn 0001628280-26-075491).

---

## 3. The nonlinear 1-5 year catalyst

There is no single binary event comparable to an FDA approval. The upside instead has to come from a chain of trackable inflections. They are listed in date order, with an honest read on each.

| # | Catalyst | Date | Bull read | Honest read |
|---|---|---|---|---|
| 1 | **Evernorth MSA expiry / renewal** | 2026-12-31 (cardiometabolic SOWs); 2027-03-08 (MSK SOW). Source: DEF 14A. | A multi-year renewal with Evernorth formulary status intact would remove the biggest overhang on a stock priced at 1.8x sales. | Status is UNVERIFIED. MFN pricing protection plus Cigna's leverage (63% of revenue) make a price concession more likely than a price increase. Likely disclosure: the FY26 10-K (~early Mar 2027) or an 8-K. |
| 2 | **HCSC fully-insured expansion** | Go-live 2027-01-01, phased through 2027. Source: Q3 call (webull/Motley Fool summary; finviz whisper article). | ~1.5M covered lives in 3 more states. Programs are embedded at the benefit level, so there is no employer sales cycle. | Covered lives are not members. At low-single-digit enrollment of eligible lives, this is tens of thousands of members (UNVERIFIED conversion). |
| 3 | **FY27 guidance** | ~early Mar 2027 (FY25 results were released 2026-03-05) | Omada's initial FY26 guide ($312-322M) was beaten by ~7% after three raises. A cautious FY27 guide that is later beaten is a familiar re-rating pattern. | Consensus already sits at +19.5% ($412.5M, yfinance). Management flagged a delayed selling season and fewer employers covering GLP-1s. |
| 4 | **GLP-1 channel products** | FlexCare launched 2026-03 (cash-pay GLP-1 for non-covering employers); Lilly Employer Connect joined 2026-05. Sources: barchart / Omada IR releases. | Employers dropping GLP-1 coverage still need a lifestyle/companion program. Omada's GLP-1 Care Track showed 6% vs 3.3% weight loss at 12 weeks (call). | Business Group on Health (via SHRM): 14% of covering employers have dropped or plan to drop coverage. Mercer expects large-employer coverage to fall another ~5 pts in 2027. Management itself said coverage is "seemingly to decrease heading into 2027." The near-term effect is a net headwind. |
| 5 | **Medicare** | CMS ACCESS model, 2026-07 to 2036-06 (cms.gov) | A 10-year Original Medicare payment model for tech-enabled hypertension, diabetes and MSK care could open a large new payer. | **Omada did not apply for the first cohort** (Fierce Healthcare "deeper dive" and Boston Globe 2026-09-15, per search results). Executives said payment levels do not fit clinician-heavy models. Medicare Advantage is a stated "yet to place significant focus" channel (10-Q MD&A). Optionality only. |
| 6 | **Operating leverage** | Quarterly | Services GM is 84.5% and the CFO's long-term GM target is now 80% (call). Incremental op. margin is 29%. Adj. EBITDA margin could rise from ~10% (FY26) to 20%+ by FY28. | This is the most likely positive. It supports ~2x, not 5x. |
| 7 | **Strategic take-out** | Untimed | Cigna owns 5.55% and supplies 63% of revenue. Hinge Health is acquisitive (Cylinder, $105.8M, closed 2026-08-31, HNGE 10-Q). | Typical premiums of 30-80% imply $16-22, far from the $61.20 5x level. |

---

## 4. Moat and competitive reality

**Named direct competitors.** The 10-K FY25 "Competition" section lists, for cardiometabolic: Hello Heart, Lark, Livongo (Teladoc), Onduo, Vida and Virta. For MSK it lists Hinge Health and Sword Health. The three most relevant:

1. **Virta Health** (private). Virta says it passed **$160M annualized revenue with >80% YoY growth** (Business Wire, 2025-09-22). It covers >12M lives and has shifted toward obesity revenue (Sacra, secondary). Virta is Omada's closest head-to-head competitor in diabetes. An IPO was discussed for 2026; its status is UNVERIFIED.
2. **Teladoc / Livongo** (TDOC). Revenue is $2.47B, -3.4% YoY; EV/Sales 0.67x (yfinance 2026-12-09). It is the incumbent bundled vendor. It is shrinking, which helps Omada, but it shows what the market pays for chronic-care platforms that stop growing.
3. **Hinge Health** (HNGE). TTM revenue is $801M, +52% YoY, with 18.8% operating margin and **12.1x EV/Sales** (yfinance 2026-12-09). Its stock is ~3.2x its first-day close ($37.56 on 2025-05-22 to $119.87). Hinge competes head-on in MSK and is expanding into adjacent categories via M&A (Cylinder, GI care). It is both the comparable that makes the bull case conceivable and a platform competitor for the same employer and health-plan buyer.

Other pressure points:
- Noom and WeightWatchers are named ACCESS participants (TechTarget / Fierce).
- GLP-1 manufacturers now run direct employer channels. Omada participates in Lilly Employer Connect, so the manufacturers are partners as well as gatekeepers.

**Why a larger incumbent cannot simply crush Omada (the bull arguments, with evidence):**
- **Distribution.** Omada is integrated with the "3 largest PBMs" (~80% of 2025 prescription claims), runs a prescribing program live with Optum, and has CVS as a growing channel (Q3 call). Evernorth made Omada the preferred cardiometabolic provider on its Digital Health Formulary (Business Wire 2021-12-15; S-1).
- **Breadth.** Omada covers prevention/weight, diabetes, hypertension, cholesterol, MSK and the GLP-1 Care Track under one contract. That bundling matters as buyers consolidate vendors (MedCity News on the Hinge-Cylinder deal).
- **Scale and evidence.** More than 2M members have been served across 2,000+ customers (Ex-99.1). There are 1.134M current members (+36%). Peer-reviewed outcomes data exist, and the three-year customer retention rate is >90% (10-K).
- **Unit cost.** TTM non-GAAP cost of revenue per member is $81, down from $94 (call).

**Why the moat is weaker than the bull wants:**
- The distributor is also the counterparty. Cigna/Evernorth controls 63% of revenue, has MFN pricing protection, and can terminate SOWs for convenience.
- Programs are non-exclusive ("we generally enter into non-exclusive agreements with our channel partners," 10-K).
- Price per service member is falling, and fees-at-risk terms are spreading.
- **Supply chain**: devices are made in the Dominican Republic and China and are exposed to tariffs and "the war in Iran" shipping costs (10-Q MD&A). There is a **single exclusive supplier for CGMs** (10-K). Hardware is sold at a gross loss.

**Hiring and reviews.**
- 916 full-time employees at 2025-12-31 (10-K).
- Employee compensation rose 29% YoY in Q3-26 ($42.3M vs $32.8M, 10-Q segment note), slower than the 34% revenue growth.
- Glassdoor rates the company 4.3/5 on ~250 reviews, with ~26 open US roles. Some health-coach reviews complain about workload (Glassdoor, fetched via search 2026-12-09).
- Management said it will staff care teams up for the Q1-27 enrollment season (call).

---

## 5. Reverse-engineered math bridge

**Common inputs.**
- FY26E revenue: $345M (guide midpoint).
- Starting share count: 73.26M gross (every option exercised, adding $62.6M of cash) plus annual new-grant dilution of 4%/3%/2% for bear/base/bull. This is in line with $19-30M/yr of SBC at scenario prices plus the ESPP; the 2026 RSU grant was 5.5%.
- Net cash: $243.2M + $62.6M option proceeds + cumulative FCF. Interest is earned at 3.5% on net cash.
- Taxes: $358M of federal NOLs keep cash and GAAP tax low through ~FY29. The rate steps up toward 21-23% by FY31.
- Y3 = FY2029 (Dec-2029). Y5 = FY2031 (Dec-2031).
- Model file: scratchpad `/tmp/claude-0/s/834364320345/scratchpad/OMDA/model.py`.

**Exit-multiple anchors** (yfinance, 2026-12-09):

| Comparable | EV/Sales | Other |
|---|---|---|
| HNGE | 12.1x | 63x EBITDA; +52% growth; 19% op. margin |
| DOCS | 7.1x | 27% op. margin |
| LFST | 3.5x | |
| TALK | 3.2x | |
| PGNY | 1.9x | |
| HIMS | 1.5x | |
| TDOC | 0.67x | |
| WW | 0.58x | |
| OMDA (own history) | ~6.4x TTM at the 2025-10-28 high ($26.78 x 57.9M shares minus $198.6M cash, on $209.8M TTM revenue); ~4.3x at the Aug-2026 high; ~1.9x at the Feb-2026 low; **1.77x now** | derived |

| Line | **Bear** Y3 (FY29) | **Bear** Y5 (FY31) | **Base** Y3 | **Base** Y5 | **10x-Bull** Y3 | **10x-Bull** Y5 |
|---|---|---|---|---|---|---|
| Revenue growth path | FY27-31: +7/+5/+4/+4/+3% | | +19/+16/+14/+12/+11% (FY27 = consensus) | | +28/+30/+30/+28/+25% | |
| Revenue ($M) | 403 | 432 | 543 | 675 | 746 | 1,194 |
| GAAP operating margin | 4% | 6% | 10% | 15% | 16% | 26% |
| FCF margin | 5% | 6% | 13% | 16% | 16% | 22% |
| EBIT ($M) | 16 | 26 | 54 | 101 | 119 | 311 |
| + interest income | 12 | 13 | 14 | 19 | 15 | 25 |
| Tax rate (NOL-shielded) | 5% | 15% | 5% | 21% | 10% | 23% |
| Net income ($M) | 27 | 33 | 64 | 95 | 121 | 259 |
| FCF ($M, that year) | 20 | 26 | 71 | 108 | 119 | 263 |
| Diluted shares (M) | 82.4 | 89.1 | 80.1 | 84.9 | 77.7 | 80.9 |
| Exit multiple | 1.0x EV/S (TDOC/WW/GDRX zone; ~25x EBIT) | 1.0x EV/S (~17x EBIT) | 2.0x EV/S (= today's FD 1.8x; PGNY 1.9x; 20x EBIT) | 2.2x EV/S (14.7x EBIT, 22x P/E) | **7.0x EV/S** (DOCS 7.1x; OMDA's own 2025 peak ~6.4x; ~44x EBIT) | **7.5x EV/S** (~29x EBIT, ~38x P/E; still below HNGE's 12x today) |
| EV ($M) | 403 | 432 | 1,086 | 1,485 | 5,222 | 8,955 |
| + net cash at date ($M) | 356 | 403 | 457 | 650 | 544 | 988 |
| Equity value ($M) | 759 | 835 | 1,543 | 2,135 | 5,766 | 9,943 |
| **Implied price** | **$9.21** | **$9.37** | **$19.27** | **$25.13** | **$74.2** | **$122.9** |
| **Multiple of P0** | **0.75x** | **0.77x** | **1.57x** | **2.05x** | **6.1x** | **10.0x** |

**Bear stress test (not in the table).** Suppose Evernorth is not renewed and the Cigna book (~63% of revenue) runs off over 2027. Revenue would fall to roughly $130-160M and the company would return to losses. Equity would be worth roughly cash plus a small EV, about **$4-6/share (0.35-0.5x)**. Part of the bear weight below covers this tail.

**What MUST be true for 10x ($122.40 by 2031):**
1. Revenue compounds at **~28%/yr for five years** to ~$1.2B in FY2031. That is ~4M members at ~$300 each, against consensus FY27 growth of +19.5% and a Q4-26 run-rate of ~+16%.
2. The Cigna/Evernorth relationship renews with no MFN repricing. Its share must also fall below ~40% of revenue as HCSC, CVS, Optum and employers scale.
3. GAAP operating margin reaches **~26%**, versus 2.1% TTM and Hinge's 19% today. Services gross margin must hold above 84% and hardware losses must shrink.
4. The market pays **~7.5x EV/Sales (~29x EBIT)** in 2031. That is a Hinge-style premium multiple held for a business then growing ~25%.
5. Net dilution stays at or below ~2%/yr. This requires a higher share price, because otherwise RSU counts balloon.
6. At least one new payer pool opens at scale: Medicare (ACCESS/MA), or GLP-1 companion care becoming a standard PBM-bundled benefit.

**Minimum conditions for 5x ($61.20):**
- **Terminal case:** ~$890M FY2031 revenue (21% CAGR from $345M) at ~5x EV/Sales (~20x EBIT at a 25% margin), with ~$600-700M of net cash and ~82M shares.
- **Faster touch case:** FY2029 revenue of ~$700M still growing 25%+, priced at ~6.5x sales by 2029-30. That happens only if the Evernorth renewal is clean and FY27-28 re-accelerate above 25%.
- **Either way:** the market cap must reach **~$5.0B**, 6x today's $0.83B FD and ~3x the all-time-high market cap.

---

## 6. Probabilities

**Scenario weights.** Bear **0.40**, Base **0.57**, Bull **0.03** (sum 1.00).
- Only the 10x-Bull exceeds 5x: 6.1x at Y3 and 10.0x at Y5.
- Base peaks at ~2x and Bear is ~0.75x.
- This gives the consistency constraints P5_terminal ≤ P(bull) = 3%, and P5_touch ≈ P(bull) plus a small allowance for multiple-overshoot paths.
- The probability-weighted Y5 multiple is 0.40 x 0.77 + 0.57 x 2.05 + 0.03 x 10.0 ≈ **1.78x**. That sits at the top of the base-rate median range (1.1-1.8x), which is generous given the Cigna binary.

**P5_touch adjustment chain.**
1. Start at **6.0%**: the typical 5-year ≥5x touch rate for $150M-$5B starting caps (05_calibration/base_rates.json; range 2.8-7.9%).
2. **x0.8 = 4.8%**: survivorship-bias haircut. The base rate is survivors-only.
3. **x1.5 = 7.2%**: verified growth and profitability inflection at a depressed multiple:
   - TTM revenue +43% and services GM 84.5% (SEC).
   - Incremental op. margin 29%; GAAP-profitable in 3 of the last 4 quarters (XBRL).
   - Net cash is 29% of FD market cap, with no debt (10-Q).
   - EV/Sales 1.77x vs OMDA's own 1.9-6.4x range and HNGE's 12.1x (yfinance).
4. **x1.2 = 8.6%**: realized volatility is 64% annualized over 1 year and 81% over 30 days (yfinance daily, computed 2026-12-09). Cross-check: a GBM with σ = 0.64 and zero expected return gives ~9-10% for a 5x touch (computed). That overstates the odds for a company whose volatility should fall as it matures.
5. **x0.55 = 4.7%**: counterparty concentration and renewal risk:
   - 63% of revenue from Cigna affiliates; top-5 partners are 78% (10-Q).
   - The Evernorth MSA expires 2026-12-31, with no extension filed (DEF 14A, 10-Q exhibits).
   - MFN pricing protection and termination for convenience (DEF 14A).
   - Average service fees per member are already declining (10-Q MD&A).
6. **x0.8 = ~3.8%**: deceleration and target distance:
   - Q4-26 implied growth +14.5-17.1%; consensus FY27 +19.5% (Ex-99.1, yfinance).
   - Employer GLP-1 coverage is shrinking (BGH/SHRM, Mercer).
   - Omada opted out of ACCESS (Fierce/Boston Globe).
   - CEO change on 2027-01-01.
   - The 5x level of $61.20 is 2.3x the all-time-high close.

**P5_touch ≈ 4%.** This is consistent with P(bull) = 3% plus ~1% from partial-bull paths that overshoot on multiple (e.g. a 2025-style 6.4x EV/S on FY28-29 revenue of $600M+). A take-out at a normal premium ($16-22) does not reach 5x.

**P5_terminal ≈ 2%.**
- The base-rate terminal/touch ratio is ~0.3-0.7, and 4% x 0.5 = 2%.
- The result is ≤ P(bull) = 3%, as required. Some bull paths fade by 2031.

**P10_touch ≈ 0.8%.**
- The base-rate 10x/5x touch ratio is ~0.1-0.3.
- The 10x-Bull only reaches 10.0x at Y5, and only at 7.5x EV/S.
- So P10_touch must be below P(bull) and is probably about a quarter of it.

**CIO bar (P5_touch > 50%): FAILS by more than an order of magnitude.** OMDA is a credible 1.5-2.5x if Evernorth renews and margins scale. It is not a >50% 5-10x.

---

## 7. Variant perception

**What the bull says consensus misses:**
- **A conservative guider.** The initial FY26 guide was $312-322M revenue and $7-15M adj. EBITDA (8-K 2026-03-05). The current guide is $344-346M and $32-34M after three raises. Adj. EBITDA guidance more than quadrupled at the midpoint. If the FY27 guide (~Mar 2027) is ~15-18% and the company again delivers ~25%, consensus FY27 ($412.5M) moves up ~5%.
- **Gross-margin mix.** Services GM went from 79.9% to 84.5% YoY and cost per member from $94 to $81. The CFO's long-term GM target was raised to 80% (call). At 85% incremental GM, each $100M of revenue adds ~$30M of operating income at the current opex ratio.
- **Balance sheet.** Net cash plus option proceeds (~$306M) equals ~37% of FD market cap, and there is no financing risk.
- **Sell-side vs price gap.** The analyst target mean is $26.5 and even the low is $19 (12 analysts, "buy"; yfinance 2026-12-09). Target cuts after Q3 (JPMorgan $30→$25 on 2026-11-16; Barclays $24→$22 and Wells Fargo $22→$19 on 2026-11-06, per Benzinga/stockanalysis search results, secondary) left every target 55%+ above P0.
- **Short interest.** 14.6% of float (6.6 days to cover) could squeeze on a clean Evernorth renewal.

**What the price is saying, which the sell side may be under-modeling:**
- The Evernorth/Cigna renewal is a **pricing event** under an MFN clause, not just a renewal.
- GLP-1 coverage retrenchment hits the 2027 selling season. Management "declined to quantify 2027 covered lives" (call summary; finviz whisper piece).
- Q3 "beat consensus but missed the whisper": EPS $0.10 vs whisper $0.12. Q4 revenue will be below Q3 (finviz/Earnings Whisper 2026-11-05).
- Insiders sold steadily at $20-25 with no open-market buying.

**Net view.** The variant that would matter for 5x, sustained ~28% growth, has no verified support. Consensus growth (+19.5%) already looks optimistic against the ~16% Q4 run-rate. The real variant is binary and near-dated: a clean multi-year Evernorth renewal could re-rate the stock toward the $19-25 target band (1.5-2x). That is not 5x.

---

## 8. Data gaps and UNVERIFIED items

- **Evernorth MSA status after 2026-12-31: UNVERIFIED.** No amendment has been filed and no 8-K or press release was found (web search 2026-12-09). This is the largest single uncertainty.
- **Option WAEP at 2026-09-30:** not disclosed in the 10-Q. The $8.20 figure is derived from the FY25 10-K WAEP of $7.69 and the 9M-26 exercise proceeds. FD shares would be ~0.2M higher at $7.69.
- **Net dollar retention and RPO/backlog:** not disclosed. The share of revenue at risk under performance guarantees and fees-at-risk is also not disclosed.
- **Call details** (HCSC 1.5M covered lives, 58% retention, $81 cost per member, 80% GM target) come from a Motley Fool auto-generated summary (webull) and the finviz/Earnings Whisper article, not from an SEC filing or full transcript. HCSC's lives-to-member conversion is UNVERIFIED.
- **ACCESS opt-out** rests on Fierce Healthcare and Boston Globe reports surfaced via search. The Fierce page returned 403 to direct fetch, so the article text was not read in full.
- **Analyst count behind the revenue consensus:** UNVERIFIED (yfinance returned a 429/401 on the detail call). The 12-analyst figure applies to price targets.
- **Virta financials** come from a 2025 company press release and Sacra, which are secondary and dated. Hinge figures are yfinance-derived, not reconciled to its 10-Q.
- **Q4-25 adj. EBITDA** of "$8M" is rounded in the Ex-99.1 headline, so TTM adj. EBITDA (~$32M) is approximate.
- **Stage-1 flag `SHARE_DATA_SUSPECT`:** resolved. The diluted WASO jump comes from the June-2025 preferred conversion and IPO. A 3-year CAGR is not meaningful; post-IPO growth is ~6.1%/yr.

---

## 9. Sources

**SEC EDGAR (CIK 1611115):**
- 10-Q Q3-26, accn **0001628280-26-071654**, filed 2026-11-06: balance sheet, Notes 2 (concentration), 6 (equity), 7 (SBC/RSUs), 8 (Cigna related party), 9 (segment), 11 (EPS); MD&A.
- 8-K Item 2.02, Ex-99.1 Q3-26 results, accn **0001628280-26-070989**, 2026-11-05: https://www.sec.gov/Archives/edgar/data/1611115/000162828026070989/q3fy26pressrelease.htm
- 8-K Item 2.02, Ex-99.1 Q4/FY25 results and initial FY26 guide, accn **0001628280-26-015153**, 2026-03-05: https://www.sec.gov/Archives/edgar/data/1611115/000162828026015153/q42025pressrelease.htm
- 10-K FY25, accn **0001628280-26-015637**, filed 2026-03-06: competition, option table, NOLs, RPO practical expedient, exhibit list.
- DEF 14A, accn **0001628280-26-027923**, 2026-04-28: Cigna/Evernorth MSA terms and expiry dates; Cigna Ventures holding.
- 10-Q Q2-26, accn 0001628280-26-054840, and Q1-26, accn 0001628280-26-032875: exhibit indexes, Q2 cash.
- 8-K 2026-08-06 (CEO transition), accn 0001628280-26-054266. 8-K 2026-11-23 (PAO change), accn 0001628280-26-075491.
- XBRL companyfacts: https://data.sec.gov/api/xbrl/companyfacts/CIK0001611115.json (fetched 2026-12-09). Stage-1 pack: 01_screen/data/shortlist_enriched/OMDA.json.

**Market data:**
- IBKR `get_price_snapshot` conid 789886445, 2026-12-09 18:13:05 UTC.
- yfinance (fetched 2026-12-09): OMDA history, info, revenue/earnings estimates, insider transactions and holders; HNGE/TDOC/DOCS/TALK/HIMS/PGNY/LFST/WW/GDRX/EVH/PRVA/SDGR info.

**Web (accessed 2026-12-09):**
- https://finviz.com/news/418058/omada-health-beats-consensus-but-misses-the-whisper-as-third-guidance-raise-collides-with-slowing-growth-and-a-cloudier-2027
- https://www.webull.com/news/15878139511282688 (Q3-26 call, Motley Fool summary)
- https://www.fiercehealthcare.com/finance/omada-health-hikes-2026-outlook-after-strongest-quarter-ever-q3 (search snippet only; 403 on fetch)
- https://www.shrm.org/topics-tools/news/benefits-compensation/1-in-10-employers-likely-will-stop-glp-1-coverage-in-2027 ; https://www.shrm.org/topics-tools/news/benefits-compensation/growing-number-of-employers-dropping-glp-1-coverage ; https://www.mercer.com/en-us/insights/us-health-news/what-happens-after-an-employer-excludes-glp-1-coverage/
- https://www.fiercehealthcare.com/health-tech/deeper-dive-access-model-whos-participating-potential-headwinds-and-how-it-could-spur ; https://www.bostonglobe.com/2026/09/15/business/medicare-expand-pilot-technology-chronic-diseases/ ; https://cms.gov/priorities/innovation/innovation-models/access
- https://www.fiercehealthcare.com/digital-health/hinge-health-acquire-cylinder-health-105m-deal-expand-digestive-healthcare ; HNGE 10-Q https://www.sec.gov/Archives/edgar/data/0001673743/000162828026072251/hnge-20260930.htm
- https://secure.businesswire.com/news/home/20250922820925/en/Virta-Health-Surpasses-%24160M-in-Annualized-Revenue-as-a-Leader-in-Reversing-Metabolic-Disease
- https://www.businesswire.com/news/home/20211215005175/en (Evernorth Digital Health Formulary preferred status)
- https://www.barchart.com/story/news/1784297/omada-health-joins-lilly-employer-connect-expanding-its-access-pathways-for-glp-1-care-as-patients-seek-more-lifestyle-support ; https://www.barchart.com/story/news/593434/omada-health-announces-glp-1-flex-care-giving-employers-a-new-flexible-path-to-support-obesity-care
- https://stockanalysis.com/stocks/omda/ratings/ and Benzinga (price-target changes, secondary via search)
- https://www.glassdoor.com/Jobs/Omada-Health-Jobs-E816614.htm (employee rating and open roles)
- Calibration: 05_calibration/base_rates.json (Yahoo monthly, computed 2026-12-09).
