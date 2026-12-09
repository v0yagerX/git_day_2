# Lens: Stage-1 quantitative leftovers (re-triage of 28 untriaged survivors)

Run date 2026-12-09. Analyst role: discovery sub-agent. Scope: ATLC, EZPW, ENVA, NX, OLN, WHR, ALK, SLVM, APPS, ASTH, RH, WU, DXC, DNOW, RES, ADV, WGO, LOVE, JILL, HLIT, UCTT, SEDG, ABG, IESC, CLMT, COLL, LEGH, MXL. All 28 were checked.

## Bottom line

**No name in this set comes close to the CIO's bar of P5_touch > 50%.** The best honest estimates are **6-10%**, about 1-1.7x the roughly 6% outside-view base rate. All six names below are high-volatility optionality, not high-conviction 5x setups. None has contracted revenue, a hard-asset discount or an approved-product ramp that would justify a near-10x jump over the base rate. This lens is exhausted. Finding a >50% name will need other lenses, and that bar may simply not be reachable from public data.

| Rank | Ticker | Price (IBKR, 2026-12-09 UTC) | Mkt cap | P5_touch_quick | One-line thesis |
|---|---|---|---|---|---|
| 1 | APPS | $7.37 (18:11:53Z) | $0.90B | 0.10 | Revenue +27%, adjusted EBITDA +46%, FY27 guide raised; 15-25% upside path is clear, 5x needs ~2.3x EBITDA plus a re-rating |
| 2 | UCTT | $34.71 (18:14:29Z) | $1.66B | 0.09 | Record revenue (+49% YoY) at about 7x the Q4 non-GAAP EPS run-rate after a 76% fall from its June 2026 high; 5x is above the all-time high |
| 3 | RH | $90.94 (18:12:06Z) | $1.72B | 0.08 | Levered luxury-housing recovery; Q3 FY26 report due Dec 10, 2026; the 5x target ($455) is where it traded in Dec 2024-Feb 2025 |
| 4 | ADV | $27.37 (18:08:53Z) | $0.35B | 0.08 | Equity is about 19% of EV at 4.6x net leverage; restructuring savings; stock moved 12.2-47.5 within 52 weeks |
| 5 | ATLC | $76.25 (16:31:52Z) | $1.17B | 0.07 | Subprime card lender at about 6.4x the run-rate adjusted EPS, with a 30% adjusted ROE; needs sustained ROE plus a re-rating |
| 6 | SEDG | $19.46 (18:15:21Z) | $1.20B | 0.06 | Net-cash, beaten-down solar name with an AI-datacenter SST option; fundamentals weakening (Q4 guide down about 20% QoQ) |

## Method

1. **Data.** Live prices come from IBKR snapshots (REALTIME) and yfinance `info` (fetched 2026-12-09 ~18:00Z). Fundamentals come from SEC XBRL companyfacts (Stage-1 `data/enriched/{T}.json`, fetched 2026-12-09) and from SEC 8-K EX-99 earnings releases and 10-Qs I pulled today, cited per name. Share counts come from SEC `dei:EntityCommonStockSharesOutstanding`, 3-year basic CAGR, split-adjusted.
2. **Conditional outside view (new work for this lens).** I re-used `05_calibration/px_monthly.pkl`, which covers the same universe as `base_rates.json`. I built 28,639 (start month, ticker) observations: 19 semi-annual starts from 2012-06 to 2021-06, start cap $150M-$5B, at least 55 forward months. For each I recorded the forward 60-month touch ≥ 5x and conditioned on three things:
   - trailing 12-month monthly vol;
   - price / 60-month high;
   - price / 24-month low.

   Unconditional touch rate is 6.46%, consistent with `base_rates.json`. Touch rates rise sharply with vol: <45% vol gives 3%, while >80% vol gives 14-34%. They also rise with depth of drawdown. These samples contain survivors only, and survivorship bias is largest exactly in the high-vol, deep-drawdown cells, because bankruptcies and delistings are missing. I therefore haircut the conditional anchor by ×0.5-0.6 for distressed or high-vol cells and ×0.8 otherwise. Scripts are in `/tmp/claude-0/s/834364320345/scratchpad/search/ql/` (`cond2.py`, `anchor2.py`, `anchors2.csv`).
3. **Name-specific adjustments.** These are multiplicative on the haircut anchor, driven by valuation, growth evidence, balance sheet, and how many independent things must go right for the 5x math.

Conditional anchors from `anchors2.csv`. p_vdr = vol × drawdown × rebound cell; p_vdrc = same cell restricted to the name's cap bucket. Both are pre-haircut and survivor-biased upward.

| T | 12m vol | px/5y-hi | px/24m-lo | p_vdr (n) | p_vdrc (n) |
|---|---|---|---|---|---|
| APPS | 1.34 | 0.12 | 4.36 | 15.1% (93) | 21.7% (46) |
| UCTT | 1.23 | 0.24 | 1.85 | 14.9% (134) | 3.3% (30) |
| RH | 0.55 | 0.17 | 1.00 | 24.1% (145) | 7.1% (28) |
| ADV | 1.14 | 0.14 | 2.09 | 27.2% (81) | 36.5% (52) |
| ATLC | 0.60 | 0.72 | 1.55 | 7.6% (905) | 5.7% (229) |
| SEDG | 0.99 | 0.05 | 1.58 | 28.5% (158) | 18.5% (27) |

---

## 1. APPS — Digital Turbine (NASDAQ). P5_touch_quick = 0.10

**Snapshot**
- **Price:** $7.37, IBKR last, 2026-12-09T18:11:53Z (yfinance $7.36).
- **Market cap:** ~$0.90B on 121.9M basic shares (SEC dei, 2026-11-04). Diluted WASO for Q2 FY27 is 129.2M.
- **Revenue:** TTM $638.6M (SEC XBRL, to 2026-09-30), TTM YoY +21.6%. Q2 FY27 revenue was $178.7M, +27% YoY: On Device Solutions +20%, App Growth Platform +42% (8-K EX-99.1, 2026-11-09).
- **Margins:** TTM gross margin 56.0% (SEC-derived; yfinance shows 47.6%, a definitional difference). TTM operating margin 11.5%.
- **Q2 FY27 profit:** adjusted EBITDA $39.8M (+46%); GAAP net income $10.3M.
- **Balance sheet:**
  - Cash $51.4M.
  - Debt $353.6M carrying; the Financing Agreement has $385.5M principal and matures 2029-08-29 (10-Q, 2026-11-09).
  - Net leverage 2.3x per the CEO.
- **3-year share CAGR:** +6.4%/yr basic (SEC dei, 101.3M → 121.9M), or +8.7% on diluted WASO. Sources are ATM issuance, lender warrants and SBC.

**Valuation:** EV ≈ $1.20B, about 8.0x the FY27 adjusted-EBITDA guide midpoint of $150M.

**Catalyst:** On 2026-11-09 the company raised FY27 (Mar-2027) revenue guidance to $670-690M and held adjusted EBITDA at $145-155M. The next report is fiscal Q3, around early Feb 2027 (date UNVERIFIED).

**5x math (target $36.85):**
- Assume ~135M diluted shares in 2031, giving market cap ≈ $5.0B.
- With net debt of about $0.1B, EV ≈ $5.1B.
- At 15x EV/EBITDA this needs about $340M of adjusted EBITDA, 2.3x the FY27 guide.
- One route is revenue of about $1.25B (about 16% CAGR from $680M over 4 years) at a 27% EBITDA margin (FY27 guide margin is about 22%).

**Plausibility of the inputs:**
- *Revenue:* plausible for 2 years, uncertain after that. Prior peak revenue was $747.6M in FY22 (SEC annual).
- *Margin:* plausible given the operating leverage seen this year.
- *15x multiple:* needs a good tape for ad-tech.
- *Joint fundamental path:* about 10-15%, before volatility-driven touch chances.

**Adjustment chain:** base rate 6% → conditional anchor (vol 1.34, −88% from 5-year high, 4.4x off the 24-month low) ~18% → survivorship haircut ×0.6 = 11% → fundamentals mixed (+ growth and raised guide; − dilution history, new CFO from Nov 2, CBO resigned Sep 23, ad-tech competition, about 33x current EBITDA needed at 5x) ×0.9 → **~10%**.

**Red flags:**
- Share count +6-9%/yr.
- Interim CFO for months; CBO departed.
- Lender warrants with a resale shelf (424B7, 2026-10-01).
- Stock already rebounded 6x from its 2024 low.

---

## 2. UCTT — Ultra Clean Holdings (NASDAQ). P5_touch_quick = 0.09

**Snapshot**
- **Price:** $34.71, IBKR last, 2026-12-09T18:14:29Z.
- **Market cap:** ~$1.66B on 47.96M shares (SEC dei, 2026-10-21).
- **Revenue:** TTM $2,444.3M (SEC, to 2026-09-25), TTM YoY +15.8%. Q3 revenue was a record $759.0M, +49% YoY.
- **Margins:** TTM gross margin 16.1%, TTM GAAP operating margin 4.3%. Q3 non-GAAP operating margin 9.0%; Q3 non-GAAP EPS $1.15 (8-K 2026-10-27).
- **Balance sheet:**
  - At 9/25: cash $270.9M; debt $650M ($600M converts at an $84.75 conversion price, plus a $50M revolver).
  - After quarter-end the ATM raised $169.1M net and the revolver was repaid (10-Q Note 15). Pro forma: about $390M cash against $600M of converts.
- **3-year share CAGR:** +2.3%/yr basic; the ATM has $193M of capacity left.
- **Customers:** Lam 38.8% and AMAT 22.3% of Q3 revenue (10-Q).

**Catalyst:** The Q4-26 guide is revenue $800-860M and non-GAAP EPS $1.11-1.35 (2026-10-27). The Q4 report is around late Feb 2027 (date UNVERIFIED). The guide midpoint annualizes to about $4.9 of EPS, so the stock trades at about 7x the run-rate. The stock was $142.59 on 2026-06-30, 4.1x today's price. The recent fall tracks the AI/semis sell-off (SMH −24% in 3 months per yfinance) rather than a company-specific event (StockStory 2026-11-25).

**5x math (target $173.6):**
- At that price the converts are in the money: about 48M + 7.1M = ~55M fully diluted shares, so equity ≈ $9.5B and EV ≈ $9.1B.
- At 25x P/E this needs about $6.9 of non-GAAP EPS, +40% vs the Q4-26 run-rate. For example, revenue of about $4.4B at a ~10% non-GAAP operating margin.
- At 20x it needs about $8.7 of EPS, e.g. about $5B of revenue at 11%.

**Plausibility of the inputs:**
- *Revenue:* an AI-driven WFE up-cycle could get there by 2028-29.
- *Margins:* 10-11% non-GAAP would be at or above history. The best GAAP operating margin in SEC annual data was 8.8% in 2021.
- *Multiple:* 20-25x only happens near cycle peaks, though the market paid about 50x run-rate EPS in June 2026.

**Adjustment chain:** base rate 6% → conditional anchor (vol 1.23, px/5-year-high 0.24) blended ~9% → survivorship ×0.6 = 5.4% → cheap on the record run-rate, a demonstrated 4x swing within 6 months, and real AI demand (+) against above-all-time-high target, convert and ATM dilution, 61% two-customer concentration and cyclical-peak risk (−), net ×1.6 → **~9%**.

**Red flags:**
- ATM dilution: about 2.6M shares sold Aug-Oct 2026.
- Negative TTM operating cash flow (−$108.6M) from inventory build.
- Chief Accounting Officer changed (8-K 2026-11-10; internal successor).
- Highly cyclical business.

---

## 3. RH (NYSE). P5_touch_quick = 0.08

**Snapshot**
- **Price:** $90.94, IBKR last, 2026-12-09T18:12:06Z.
- **Market cap:** ~$1.72B on 18.93M shares (SEC dei, 2026-09-04); diluted WASO 19.67M.
- **Revenue:** TTM $3,448.9M (SEC, to 2026-08-01), YoY +3.3%. Q2 FY26 revenue $922.2M, +2.6%.
- **Margins:** TTM gross margin 44.3%, TTM operating margin 10.0%.
- **Balance sheet:**
  - Cash $125.5M.
  - Total debt $2,386.6M: TLB $1,905M at 6.35% and TLB-2 $481M at 7.01%.
  - Net debt $2,261M; TTM adjusted EBITDA $540.4M; net debt / EBITDA 4.2x.
  - Plus $837M of non-current finance-lease liabilities.
  - All per the Q2 FY26 shareholder letter, 8-K EX-99.2, 2026-09-10.
- **3-year share CAGR:** +0.95%/yr basic (SEC dei); the big buyback came before this window.

**Valuation:** EV/TTM adjusted EBITDA ≈ 7.4x, excluding leases.

**Catalyst:** **Q3 FY26 results on Thu 2026-12-10 after the close** (RH release via Business Wire).
- Guidance: Q3 revenue +5-6% with adjusted EBITDA margin 12.5-13.5%; Q4 revenue +16.1-21.2% (RH Estates +8 pts) with adjusted EBITDA margin 19.7-22.9%; FY26 adjusted EBITDA margin 15.0-16.2%.
- Capex falls from $240-260M (2026) to $175-200M (2027), which supports FCF and deleveraging.

**5x math (target $454.7):**
- 19.7M diluted shares → market cap $8.96B.
- With net debt cut to about $1.5B by 2029, EV ≈ $10.5B.
- At 12x this needs about $875M of adjusted EBITDA, e.g. revenue about $4.6B (~6%/yr growth) at a 19% margin.

**Plausibility of the inputs:**
- *Margin:* RH earned a 24.7% GAAP operating margin on $3.76B of revenue in FY2021 (SEC annual), so 19% EBITDA is below its proven peak.
- *Revenue:* $4.6B would be a new high.
- *Precedent:* the target price itself last traded in Dec 2024-Feb 2025 (yfinance history: Q4-24 range 312-446, Q1-25 range 217-455).

**Adjustment chain:** base rate 6% → conditional anchor (vol 0.55, −85% from 5-year high, at its 24-month low) blended ~12-16% → survivorship ×0.6 = ~8% → founder-led operating leverage and a proven ability to re-rate (+) against 4.2x leverage plus leases, repeated guidance misses, oil and tariff cost shocks, a housing slump, and **a founder pledge of 1.70M shares for a Morgan Stanley credit line on 2026-12-04** (SC 13D/A Amendment 12, 2026-12-07; Friedman holds 23.88%), net ×1.0 → **~8%**.

---

## 4. ADV — Advantage Solutions (NASDAQ). P5_touch_quick = 0.08

**Snapshot**
- **Price:** $27.37, IBKR last, 2026-12-09T18:08:53Z.
- **Market cap:** ~$0.35B on 12.77M shares (SEC dei, 2026-10-30; after the 1-for-25 reverse split on 2026-03-26).
- **Revenue:** TTM $3,604.9M (SEC), YoY +2.9%. Q3 revenue $913.7M, −0.1%:
  - Branded Services −20.0%
  - Experiential +14.3%
  - Retailer Services +1.0%
- **Margins:** TTM gross margin 13.1% (SEC-derived). TTM GAAP operating margin −4.1%. LTM adjusted EBITDA $316.6M (8.8%); Q3 adjusted EBITDA $85.4M, −14.2%.
- **Balance sheet:** cash $131.3M; gross debt $1,578.6M; net debt $1,447.3M; net leverage 4.6x (8-K EX-99.1, 2026-11-04). Maturities were extended to 2030 at about +150bp.
- **3-year share CAGR:** −0.7%/yr, split-adjusted.

**Valuation:** EV/LTM adjusted EBITDA ≈ 5.7x; equity is about 19% of EV.

**Catalyst:**
- 2026-11-04: restructuring for about $25M of annualized net savings (charges mostly Q4-26) and reaffirmed FY26 guidance:
  - adjusted EBITDA flat to down mid-single digits;
  - unlevered FCF $250-275M;
  - net FCF about 25% of EBITDA;
  - net interest about $155M.
- Q4/FY results around late Feb-Mar 2027 (UNVERIFIED).

**5x math (target $136.9):**
- Market cap $1.75B.
- Net debt about $1.1B by 2031, assuming about $70-80M/yr of net FCF to paydown → EV ≈ $2.85B.
- At 7.5x this needs about $380M of adjusted EBITDA, +20% vs LTM. At 6.5x it needs about $440M.

**Plausibility of the inputs:**
- EBITDA has been falling (9M-26 −6.2%) and Branded Services is shrinking.
- The math needs EBITDA growth, deleveraging and a re-rating together.
- The touch case rests mostly on volatility: the 52-week range of $12.2-47.5 is a 3.9x swing, and the stock hit about $40 on 2026-11-04.

**Adjustment chain:** base rate 6% → conditional anchor (vol 1.14, −86% from 5-year high, 2.1x off the low) blended ~32% → heavier survivorship haircut ×0.5 for a levered micro-cap = 16% → declining core EBITDA, GAAP losses, a 47.6% sponsor holder (Karman Topco / CVC and Leonard Green, SC 13D/A 2026-11-23) that caps take-private upside, and higher interest cost, ×0.5 → **~8%**.

---

## 5. ATLC — Atlanticus Holdings (NASDAQ), lender metrics. P5_touch_quick = 0.07

**Snapshot**
- **Price:** $76.25, IBKR last, 2026-12-09T16:31:52Z (yfinance $76.19 at 17:46Z).
- **Market cap:** ~$1.17B on 15.35M basic shares (SEC dei, 2026-11-03); about $1.47B on 19.22M diluted (Series B preferred is convertible).

**Lender metrics** (Q3-26 release, 2026-11-05, q4cdn PDF)
- **Earnings:** Q3 GAAP diluted EPS $4.87, including $1.87 of one-time gains from the CAR auto sale and the Mercury word-mark sale. **Adjusted diluted EPS $3.00** → about $12 run-rate → **P/E ≈ 6.4x**.
- **Book value:** total equity attributable $811.9M. Less the Series B liquidation preference of $90.4M, that is about $721M, or $47/basic share → **P/B ≈ 1.6x**. Intangibles are only $22.6M, so P/TBV ≈ 1.65x.
- **ROE:** adjusted 30.1% (GAAP 49.2%).
- **Loan growth:** managed receivables $7.13B, +8.0% YoY, slower now that Mercury is in the base. Purchase volume +48.5%; accounts 6.7M, +18%.
- **Charge-offs:** combined principal net charge-offs $303.5M in Q3, about 17% annualized of average managed receivables (computed). Fair-value-to-receivables ratio is stable at 96.8%.
- **Funding:**
  - Notes payable $5.75B (mostly VIE facilities).
  - Senior notes $699M, including $400M of 9.75% notes due 2030.
  - Interest expense +57%.
  - $1B universal shelf filed 2026-11-10 (S-3).
- **Revenue:** TTM $2,963.5M (SEC), +87.9% YoY (Mercury acquisition). The 9M-26 pre-tax margin on continuing operations is 10.2%; gross and operating margin are not meaningful for a fair-value lender.
- **3-year share CAGR:** +1.7%/yr basic (+0.5% diluted WASO).

**Catalyst:** Continued Mercury repricing ("meaningful additions to revenue... certain changes will take several quarters"). Q4 results around early Mar 2027 (UNVERIFIED).

**5x math (target $381):** diluted market cap $7.3B.
- **P/E route:** at 10x this needs about $730M of common net income, 3.2x the Q3 adjusted run-rate of about $228M, i.e. about 26%/yr for 5 years.
- **Book route:** at 2.5x P/B it needs about $2.9B of common equity, which a 30% ROE with full retention roughly reaches by 2031.

**Plausibility:** this needs (a) ROE to stay at 30% through a full credit cycle, (b) the balance sheet to grow about 25%/yr while receivables are currently +8%, and (c) a re-rating from 1.6x to about 2.5x book. Each is plausible on its own; all three together are not likely.

**Adjustment chain:** base rate 6% → conditional anchor (vol 0.60, −32% from high) blended ~6.7% → survivorship ×0.8 = 5.3% → very low P/E and high ROE (+) against subprime credit-cycle exposure in a war and tariff macro, rising funding costs and a shelf that allows equity issuance (−), net ×1.3 → **~7%**.

---

## 6. SEDG — SolarEdge Technologies (NASDAQ). P5_touch_quick = 0.06

Israel-domiciled, US-listed; not excluded.

**Snapshot**
- **Price:** $19.46, IBKR last, 2026-12-09T18:15:21Z.
- **Market cap:** ~$1.20B on 61.91M shares (SEC dei, 2026-11-02).
- **Revenue:** TTM $1,318.2M (SEC), TTM YoY +26.1% (easy 2025 comparison). Q3-26 revenue $326.1M, −4.1% YoY.
- **Margins:** TTM gross margin 26.3% and TTM GAAP operating margin −9.2% (SEC). Q3 non-GAAP operating income $23.9M, including a $36.0M IEEPA tariff benefit.
- **Balance sheet:** cash $555.1M (including restricted, $597.8M); convertible notes $332.7M net → net cash about $222M.
- **3-year share CAGR:** +2.9%/yr basic.

**Catalyst:**
- The Q4-26 guide (2026-11-04) is revenue $245-275M with non-GAAP gross margin 17-21% and opex $87-91M, which implies a non-GAAP operating loss again. A cost-reduction program is underway.
- Optionality from solid-state transformer (SST) power gear for AI data centers (company release).
- Q4 results around Feb 2027 (UNVERIFIED).

**5x math (target $97.3):**
- Market cap about $6.0B, about $5.8B EV.
- That needs roughly $2.4B of revenue at a 15% non-GAAP operating margin and 16x EBIT. Revenue was $3.11B in 2022 and $2.98B in 2023 (SEC annual), so it is not unprecedented.
- But today's run-rate is about $1.0-1.3B and losing share. The SST option is unquantifiable.

**Adjustment chain:** base rate 6% → conditional anchor (vol 0.99, −95% from 5-year high) blended ~23% → survivorship ×0.5 = 12% → shrinking Q4 revenue, renewed losses, US residential and FEOC policy uncertainty, and Chinese competition, partly offset by net cash and the stock hitting $79 in Q2-26 (4x today), net ×0.5 → **~6%**.

---

## Checked and rejected (22)

Lenders, using lender metrics as the lens instructs:

- **ENVA** (P5 ~5%)
  - Price $167.0; market cap $4.09B.
  - Q3-26 adjusted EPS $4.48 (+33%); revenue $1.009B (+26%).
  - Receivables $5.9B (+30%); NCO ratio 8.1% (vs 8.5%).
  - Equity $1.569B and goodwill $279M → P/B ≈ 2.6x, P/TBV ≈ 3.2x; ROE about 27%.
  - The Grasshopper bank deal was withdrawn on 2026-09-14, losing the deposit-funding catalyst.
  - 5x means about $20B of market cap, needing about 31%/yr EPS growth for 5 more years plus a re-rating.
  - Source: 8-K EX-99.1, 2026-10-22.
- **EZPW** (P5 ~3%)
  - FY26 (Sep) diluted EPS $2.07 → P/E about 12x; P/B 1.28x; ROE about 15%.
  - Pawn loans outstanding $402.8M (+31%); revenue $1.69B (+33%).
  - 5x means $7.6B of market cap, needing about 35%/yr EPS growth and a re-rating. Pawn is collateralized and steady, but not 5x-shaped.
  - Source: 8-K EX-99.1, 2026-11-12.

Other rejections:

| Ticker | Reason (5x target vs evidence) |
|---|---|
| WHR | P5 ~4%. Dividend suspended and 2026 adjusted EPS guide halved to $3-3.5 in May 2026. TTM FCF −$92M; net debt about $5.75B (SEC). Shares +16% (56.5M → 65.7M) after the 2026 equity raise. The $115 target needs about $1.9B of EBITDA at 7x vs about $810M TTM. Revenue $14.6B, −8.8% in the latest quarter. |
| COLL | P5 ~5%. EV about $1.7B, roughly 3.7x the 2026 adjusted EBITDA guide of $445-470M. Debt: term notes $842.5M and converts $239.0M. The pain portfolio ($138M per quarter) is eroding. 5x (about $3.8-4.8B of equity) needs about 10x EBITDA on a declining opioid-heavy base. |
| LOVE | P5 ~5%. H1-FY27 adjusted EBITDA −$11.8M, comps −1.9%, revenue flat. Net cash and no debt is a positive, but there is no growth engine. |
| MXL | P5 ~4%. Already 4.3x off its 24-month low. 5x is a $19.5B market cap vs $661M TTM revenue. |
| IESC | P5 ~2%. Market cap $7.3B → $36.7B at 5x; already +415% over 3 years. |
| CLMT | P5 ~3%. Negative book equity, $2.36B debt, TTM operating margin −1.7% (yfinance). 5x is a $13B market cap. |
| OLN | P5 ~3%. Trough chlor-alkali. The $81 target is above the 10-year high of $59.8. Debt $3.4B. |
| ALK | P5 ~2%. 5x is a $19.6B market cap; operating margin −0.8%. |
| DNOW | P5 ~1%. Revenue doubled through the merger (share CAGR +19%). Operating margin 1.6%. 5x is a $12.4B market cap. |
| HLIT | P5 ~2%. Harmonic, communication equipment. 5x is a $5.7B market cap, about 11x sales; the 10-year high is $18.4 vs a $53 target. |
| JILL | P5 ~3%. Revenue flat. The $72 target is above the 10-year high of $57. |
| ASTH | P5 ~2%. The $146 target is above the all-time high of $119. |
| DXC | P5 ~2%. Revenue −4%/yr; 5x is an $11.7B market cap. |
| WU | P5 <1%. The $31 target is far above the 10-year high of $17.2. Revenue is declining. |
| RES | P5 ~1%. The $28.5 target is above the 10-year high of $23. |
| WGO | P5 ~1%. Latest-quarter revenue −17%. The $141 target is above the all-time high of $76. |
| SLVM | P5 ~1%. The $184 target is above the high of $88.5. Low vol (0.25). |
| NX | P5 ~1%. The $90 target is above the all-time high of $37. |
| ABG | P5 <1%. The $1,005 target is a $18B market cap; revenue −8%. |
| LEGH | P5 ~1%. Near its all-time high; the 5x market cap of $3.4B vs $209M revenue. |

## Sources (all accessed 2026-12-09)

**Prices**
- IBKR `get_price_snapshot` (conids 180352934, 28476367, 258821404, 868497441, 118028144, 188625650; REALTIME).
- yfinance `Ticker.info` and 10-year daily history for all 28 tickers.

**SEC XBRL companyfacts** (data.sec.gov) for CIKs 317788, 1275014, 1528849, 1776661, 1464343, 1419612, 1529864, 876523, 106640, 1267565, 1701758: dei shares, diluted WASO, annual revenue and operating income. Stage-1 `01_screen/data/enriched/{T}.json` (SEC XBRL, fetched 2026-12-09) for TTM figures.

**SEC filings**
- APPS: 8-K EX-99.1 (2026-11-09), 10-Q (2026-11-09), 8-Ks 2026-09-23 and 2026-11-05, 424B7 (2026-10-01).
- UCTT: 8-K EX-99.1 (2026-10-27), 10-Q (2026-10-28), 8-K ATM (2026-08-14), 8-K 2026-11-10.
- RH: 8-K EX-99.2 shareholder letter (2026-09-10), SC 13D/A (2026-12-07).
- ADV: 8-K EX-99.1 (2026-11-04), SC 13D/A (2026-11-23), 8-K 2026-10-05.
- ATLC: 10-Q (2026-11-05), S-3 (2026-11-10), 8-Ks 2026-09-17 and 2026-10-06, 25-NSE (2026-11-27; covers the matured 6.125% 2026 notes only).
- SEDG: 8-K EX-99.1 (2026-11-04).
- ENVA: 8-K EX-99.1 (2026-10-22).
- EZPW: 8-K EX-99.1 (2026-11-12).
- COLL: 8-K EX-99.1 (2026-11-05).
- LOVE: 8-K EX-99.1 (2026-09-10).
- WHR: 8-K EX-99.1 (2026-10-26).

**Web**
- ATLC Q3-26 release PDF: https://s205.q4cdn.com/818704762/files/doc_news/Atlanticus-Reports-Third-Quarter-2026-Financial-Results-2026.pdf
- RH Q3 FY26 date: https://www.businesswire.com/news/home/20251204087295/en/ (search result citing RH release, Dec 10 2026)
- WHR May-2026 guidance cut and dividend suspension: https://www.bnnbloomberg.ca/business/2026/05/07/whirlpool-shares-hit-14-year-low-after-slashing-annual-targets-suspending-dividend/
- UCTT sell-off context: https://stockstory.org/us/stocks/nasdaq/uctt/news/why-up-down/why-ultra-clean-holdings-shares-are-sliding-today
- ENVA Grasshopper withdrawal: https://finviz.com/news/407085/enova-tops-consensus-but-misses-the-whisper-as-accelerating-lending-growth-meets-the-loss-of-its-bank-catalyst
- SEDG Q4 guide: https://www.pv-tech.org/solaredge-q3-2026-revenue-down/

**Calibration:** `05_calibration/px_monthly.pkl` and `base_rates.json`. Conditional analysis in `/tmp/claude-0/s/834364320345/scratchpad/search/ql/cond2.py` and `anchors2.csv`.
