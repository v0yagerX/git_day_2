# Skeptic quick-screen: RH (RH, NYSE)

Date: 2026-12-09. Lens: quant_leftovers. Discovery P5_touch_quick 0.08.
**Verdict: REJECT. P5_touch_skeptic = 0.07.** No single fatal flaw. Rejected because the probability is far below the 0.15 bar: a 5x needs record EBITDA plus a premium multiple from a 4.7x-levered (6.4x incl. finance leases) balance sheet with $2.39B of term loans due Oct-2028.

## 1. Re-verified numbers (primary sources)

| Item | Verified value | Source |
|---|---|---|
| Price | **$90.50** last (bid 90.60 / ask 92.00); 13w/26w/52w low $87.66; 52w high $239.00; 30d hist. vol 61% | IBKR snapshot conid 258821404, 2026-12-09 22:46 UTC (REALTIME) |
| Path | Weekly close $196.15 (wk of 2026-08-10) -> $134 after Q2 print (09-10) -> $146.7 (10-30) -> $107.9 (11-20) -> $89.9 (12-09). -54% from Aug peak | IBKR weekly bars 1Y |
| 36m / 5y high | $457.26 (2024-12-13, intraday) / $615 (2021-12-10). Price is ~20% of the 36m high. 1y realised vol 63% | yfinance history 2026-12-09 |
| 5x target | **$452.50** = roughly the Dec-2024 high | computed |
| Shares | 18,933,159 basic (10-Q cover, 2026-09-04). Diluted WASO Q2 19.67M. Options outstanding **4,333,533 @ WAEP $200.79** (2,563,136 exercisable) | XBRL dei; us-gaap ShareBasedCompensation...OptionsOutstanding (10-Q Q2 FY26) |
| Market cap | **$1,713M** basic; ~$1.76B diluted at today's price | computed |
| TTM revenue | **$3,448.9M** (FY25 3,439.5 - H1 FY25 1,713.1 + H1 FY26 1,722.5), +3.3% YoY. Q1 FY26 -1.7%, Q2 FY26 +2.6% | XBRL companyfacts CIK0001528849 |
| Margins | TTM GM **44.3%**; TTM GAAP op margin **10.0%** ($344.3M); TTM net income $111.5M | XBRL |
| Adj. EBITDA | TTM **$540.4M** per company, **but this includes the $55.1M one-time IEEPA tariff refund booked in Q2**; normalized ~**$485M**. Q2 normalized adj. EBITDA margin 13.4% | 8-K EX-99.2 2026-09-10 (debt table T-14, highlights) |
| FY26 guide | Revenue +5.5-7.0% -> $3.63-3.68B; adj. EBITDA margin 15.0-16.2% -> **$544-596M** (includes ~$19M net tariff benefit). Implied H2 revenue growth **+10.4-13.4%** vs H1 +0.5%. Q3 +5-6% / 12.5-13.5%; Q4 +16.1-21.2% / 19.7-22.9% | EX-99.2 |
| SBC | TTM $44.3M (1.3% of revenue) | XBRL |
| FCF | TTM OCF $425.6M - capex $175.1M = **$250.5M**, but this includes $69.2M of tariff-refund cash, so ~$181M underlying. Gallery build-out is partly **lease-financed outside FCF**: ROU assets obtained for finance-lease liabilities $130.5M in H1 FY26 | XBRL |
| Interest | TTM net interest **$215.1M**; FY25 interest paid $217.1M. Normalized adj. EBITDA/interest ≈ 2.3x | XBRL |
| Debt / cash | Term Loan B $1,905.0M @ 6.35% + TLB-2 $481.3M @ 7.01% = **$2,386.6M**, both **mature 2028-10-20**. ABL $0 drawn; $334M availability, $274M effective (FCCR springs below 10%). ABL maturity is the earlier of 2030-07-31 and 91 days before TL maturity. Cash $125.5M. Net debt **$2,261.1M** | 10-Q Q2 FY26 Note (Debt); EX-99.2 |
| Leases | Finance-lease liabilities **$860.9M** (current $23.7M + non-current $837.2M; up $120.8M since Jan-26). Operating leases $862.7M | XBRL |
| Leverage | Net debt / normalized adj. EBITDA **4.7x**; incl. finance leases **6.4x**. EV (ex leases) $3.97B = 8.2x normalized; EV incl. finance leases $4.84B = **10.0x** normalized | computed |
| Book equity | +$120.3M (first positive after years of negative equity) | XBRL |
| 3-yr share CAGR | 18,400,192 (2023-09-01) -> 18,933,159 (2026-09-04) = **+0.96%/yr** | XBRL dei |
| Short interest | 4.45M shares = **47.5% of float** (15.5M float), as of 2026-11-13; prior month 5.45M | yfinance info (secondary) |
| History | FY2021 (pandemic peak): revenue $3,758.8M, GAAP op income $927.2M (24.7%), D&A $96.0M -> **EBITDA ≈ $1.02B (all-time high)**. FY23: $3,029M at 12.1%; FY24: $3,181M at 10.1%; FY25: $3,440M at 11.3% | XBRL annual |

## 2. Filings check

- **Going concern / substantial doubt:** none in the Q2 FY26 10-Q or the FY25 10-K (text search). The 10-Q says there are no material changes to the 10-K risk factors.
- **Shelf / ATM / converts / warrants:** no S-3, 424B or ATM since the 2013 IPO follow-ons. Only S-8s. No converts are outstanding (earlier converts are retired). No warrants.
- **Covenants:** the term loan has no maintenance covenant. The ABL FCCR of 1.0x applies only if availability falls below the greater of $40M and 10%; the company is in compliance. Restricted payments are limited by leverage tests, so a **debt-funded buyback (the 2017-2023 lever) is largely unavailable** at 4.7x. $201M remains authorized, and nothing was bought in Q2.
- **Refinancing wall:** the entire $2.39B of term loans is due **2028-10-20**. It becomes current on the FY2027 balance sheet (Jan-2028), so it needs refinancing during 2027. At 4.7x, the refinancing is likely at a wider spread than today's SOFR+250/+325.
- **Customer concentration:** not applicable (luxury home retail). The exposure is to the high-end housing turnover cycle; the CEO's letter calls this "the worst housing market in four decades".
- **Key-person risk:** the 10-K risk factor names Chairman/CEO Gary Friedman.
- **Insiders:**
  - Friedman holds 4,926,337 beneficially (23.88%): 3,226,337 shares plus 1,700,000 options.
  - He **sold 125,000 shares on Jul 6-8 2026 at ~$165** "to fund improvements to personal residences and repayment of personal line of credit borrowings" (13D/A No. 11, 2026-07-09).
  - He then **pledged 1,703,984 shares to Morgan Stanley Private Bank on 2026-12-04** for a new line of credit maturing 2027-12-04 (13D/A No. 12, 2026-12-07). That is about 53% of his directly held shares. At $90.50 the collateral is about $154M, and a default allows foreclosure and sale. This points to recurring founder liquidity needs and adds downside reflexivity.
  - Other insider activity in 2026: President Chaya exercised and sold ~25k shares in March at $128-139; director DeMilio made small sales. The **only open-market buy** was director Alberini, ~11.4k shares (~$1.8M) at $158-161 on 2026-07-01. There has been no insider buying since the collapse.

## 3. Catalyst check

| Catalyst | Status |
|---|---|
| Q3 FY26 results (quarter ended 2026-10-31) | **Thu 2026-12-10 after the close.** Confirmed by a Business Wire item, "RH to Report Third Quarter Fiscal 2026 Financial Results on December 10, 2026" (search result), and AAII (consensus EPS $0.67, revenue $932.4M; secondary). The URL discovery cited (businesswire ...20251204087295) is the **prior-year** notice (FY2025 Q3, results 2025-12-11). This is a routine print. The stock is down ~40% since the Q2 print, and AAII counts 3 downgrades and 0 upgrades in the last month, so the market expects a cut to the steep H2 ramp |
| Q4 FY26 guide (+16.1-21.2% revenue, 19.7-22.9% margin) | This is guidance, not a contract. It depends on RH Estates circulation (November) and a backlog release. There is a history of misses: Q1 FY26 revenue was -1.7%, and a 2026 headline reads "RH shares crater on missed Q4 results" (Seeking Alpha, secondary) |
| Capex step-down | Adjusted capex $240-260M (2026) -> $175-200M (2027); gallery opening costs $48M -> $18M (EX-99.2). Real, but company-guided and modest relative to $2.4B of debt plus $0.86B of finance leases |
| Term-loan refinancing (2027) | A negative-skew event, not a positive catalyst |

None of these is a forcing event that re-prices the equity 5x.

## 4. 5x math with conservative inputs

- **Target equity:** $452.50 x 18.93M basic gives $8.57B. At $452.50 the 4.33M options (WAEP $200.79) are in the money, adding ~2.41M net shares under the treasury method. **FD ~21.4M, so required equity is ~$9.66B.** Discovery used 19.7M shares ($8.96B).
- **Claims in ~2030:**
  - Net debt: verified underlying FCF is ~$180M/yr, less a higher post-refinancing coupon. Paying down to $1.5-1.8B by 2030 is plausible only with no buybacks.
  - Finance leases: they keep growing ($741M -> $861M in 6 months), so I hold them at ~$0.9-0.95B. Adj. EBITDA adds back finance-lease amortization and interest, so these leases belong in EV. **Discovery omitted them.**
- **Required adj. EBITDA:**
  - ~$1.0B at 12x and ~$1.2B at 10x, versus normalized TTM ~$485M and FY26E $544-596M. That is **~1.8-2.2x current EBITDA, equal to or above the all-time pandemic peak (≈$1.02B in FY2021)**, plus a re-rating from 8-10x to 10-12x.
  - Discovery's $875M at 12x is understated by ~$130-330M because it left out the leases and the option dilution.
- **Revenue needed:** $4.6-5.5B at a 22% adj. margin, or 5-9%/yr growth for 5 years. The prior revenue peak was $3.76B, and RH's long-run growth over FY2017-FY2025 was ~4%/yr including the boom.
- **Scenarios** (FY2030 adj. EBITDA x multiple - (net debt + finance leases ~$2.6B), / 21M shares):
  - Bear: $500M x 8x - $2.9B: equity ~$1.1B, **~$52 (0.6x)**
  - Base: $650M x 9x - $2.7B: **~$150 (1.7x)**
  - Bull (housing recovery plus Estates): $850M x 11x - $2.5B: **~$326 (3.6x)**
  - 5x case: ~$1.0B x 12x - $2.4B: **~$452**
- **Sentiment-path caveat:** a *touch* can come from sentiment before fundamentals.
  - In Dec-2024 the stock hit $457 on FY24 EBITDA of only ~$453M (GAAP op $322.6M + D&A $130.2M). That was roughly 25x trailing EV/EBITDA on a housing-recovery narrative.
  - With 47.5% of float short, the path is not purely fundamental. This is the main reason P5 is not below the base rate.

## 5. P5_touch adjustment chain

1. **Unconditional anchor** (cap $150M-$5B, 60 months): 2.8-7.9% across 7 start dates; I use ~6%.
2. **Conditional cells**, computed now from `05_calibration/cond_obs.pkl`. All are survivor-only:

   | Cell | n | Tickers | P5_touch |
   |---|---|---|---|
   | Cap $1-3B, ≥70% below 36m high | 790 | 215 | 14.1% (13.5% ex-2020 starts) |
   | ...and vol12 45-80% | 344 | 138 | 9.9% |
   | ...and price ≥$50 | 86 | 24 | 12.8% |
   | Cap $0.7-5B, ≥70% below, price ≥$15, vol 45-80% | 227 | 91 | 7.9% |

   The centre is ~11%. `survivorship_check.json` shows a null model reproduces more than half of the drawdown-cell hit rates, so I haircut by x0.6. **Anchor ~6.5%.**
3. **x1.30 name-specific reflexivity:**
   - RH's own history: 29% of month-start dates in 2015-2020 touched ≥5x within 60 months. Examples: $25.08 (2017-02) -> $164 (2018), and $80.43 (2020-03) -> $744.56 (2021-08) (yfinance).
   - The market paid ~25x trailing EBITDA at the Dec-2024 high.
   - Short interest is 47.5% of float.
4. **x1.05 operating leverage:** capex and opening costs step down, international drag falls from 340 to 150 bps (company guidance), and Estates is priced 45% above the existing assortment.
5. **x0.80 balance sheet:**
   - 4.7x normalized leverage, 6.4x with finance leases.
   - All $2.39B of term loans are due 2028-10-20, so they must be refinanced in 2027.
   - Finance leases are growing.
   - Normalized EBITDA/interest is ~2.3x.
   - The buyback lever behind the 2017-2021 run (share count roughly halved) is mostly unavailable.
6. **x0.90 execution and credibility:** H2 needs +10-13% after H1's +0.5%. The stock is down 54% from its August high with downgrades into the print. The housing market is described as the worst in four decades.
7. **x0.95 founder liquidity:** a 1.70M-share pledge (Dec-2026) after July sales to repay personal credit lines. This adds margin-call risk on the downside and key-person dependence.

Result: 6.5% x 1.30 x 1.05 x 0.80 x 0.90 x 0.95 ≈ **6.1%**.

Cross-check with a driftless GBM touch probability (σ 0.50-0.62, 5 years): **6-10%**.

**Final P5_touch = 0.07.** That is well below 0.15, so the verdict is reject. P10 is about 1.5%.

## 6. Discrepancies vs discovery

1. The price is $90.50 (IBKR, 22:46 UTC), not $90.94. The 5x target is $452.50.
2. TTM adj. EBITDA of $540.4M includes the **$55.1M one-time tariff refund**. Normalized ~$485M gives net debt/EBITDA **4.7x, not 4.2x**, and EV/EBITDA 8.2x ex-leases or **10.0x incl. finance leases, not 7.4x**.
3. Finance leases total **$860.9M**, not $837M (that is the non-current part only), and they grew $121M in H1. They belong in EV because adj. EBITDA adds back their cost.
4. The 5x math omits option dilution (~21.4M FD at target, not 19.7M) and the leases. The required EBITDA is **~$1.0B at 12x / ~$1.2B at 10x, not $875M**. That is at or above the all-time FY2021 peak (≈$1.02B), not "below its proven peak".
5. Not flagged by discovery: the **2028-10-20 maturity of all $2.39B of term loans** (refinancing in 2027) and the springing ABL maturity.
6. The catalyst URL cited is the FY2025 (prior-year) notice. The FY2026 Q3 date of Dec 10 is confirmed separately.
7. Context left out on the pledge: Friedman **sold 125k shares in Jul-2026 at ~$165** to repay personal credit lines and fund residences. The Dec-2026 pledge covers about 53% of his directly held shares.
8. Not mentioned, and it supports the bull case: **47.5% of float short** (2026-11-13). This is the main argument for a reflexive squeeze toward the 2024 highs.
9. TTM FCF of $250.5M includes $69.2M of tariff-refund cash. Lease-financed gallery spend ($130.5M of new finance-lease ROU in H1) sits outside FCF.

## Sources
- IBKR get_price_snapshot and weekly get_price_history, conid 258821404, 2026-12-09
- SEC XBRL companyfacts CIK0001528849 (pulled 2026-12-09); dei EntityCommonStockSharesOutstanding
- 10-Q Q2 FY26: https://www.sec.gov/Archives/edgar/data/1528849/000110465926106764/rh-20260801x10q.htm (balance sheet, debt note, EPS note, Part II Items 1A/2/5)
- 8-K EX-99.2 Q2 FY26 shareholder letter: https://www.sec.gov/Archives/edgar/data/1528849/000110465926106743/rh-20260910xex99d2.htm
- 10-K FY25: https://www.sec.gov/Archives/edgar/data/1528849/000110465926037992/rh-20260131x10k.htm (risk factors; no going-concern language)
- SC 13D/A No. 12, 0001104659-26-134954 (2026-12-07, Morgan Stanley pledge); SC 13D/A No. 11, 0001104659-26-082033 (2026-07-09, 125k-share sale)
- Form 144s (2026: Friedman 07-06/07/08; Chaya 03-17; DeMilio) and Form 4 XML (Alberini purchase 0001173871-26-000006)
- SEC submissions index (no S-3/424B/ATM since 2013)
- yfinance RH history and info (2026-12-09): 36m/5y highs, realised vol, short interest
- `05_calibration/cond_obs.pkl`, `survivorship_check.json`, `base_rates.json`
- Web (secondary): Business Wire item "RH to Report Third Quarter Fiscal 2026 Financial Results on December 10, 2026" (via search); aaii.com (Nov-25-2026: 3 downgrades/0 upgrades, consensus EPS $0.67, revenue $932.4M); seekingalpha.com/news/4570920 (Q4 miss headline)
