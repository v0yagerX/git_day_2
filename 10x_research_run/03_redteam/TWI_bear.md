# TWI: Stage-3 Short-Seller Red-Team (Titan International, Inc.)

**Mandate:** destroy the bull thesis. I re-verified the bull dossier's numbers from primary sources (SEC EDGAR, IBKR, yfinance) and did not take them on trust.

## Header

| Field | Value |
|---|---|
| Ticker / CIK | TWI (NYSE), IBKR conid 13073; CIK 899751 |
| **P0** | **$4.54**, IBKR `get_price_snapshot` last (SMART, status REALTIME), ts 1796849996 = **2026-12-09 20:59:56 UTC**. Prior close $4.46. Bid/ask $4.00/$4.70 (wide, at the close). Cross-check: yfinance currentPrice $4.55 (2026-12-09), divergence 0.2%. |
| 5x / 10x price | **$22.70 / $45.40**, i.e. **$1.50B / $2.99B** market cap on 65.97M fully diluted shares (re-derived in §2) |
| Market context | IBKR misc_statistics (2026-12-09): 52w high $11.68, 52w low $4.10, **13w high $7.92** (-43% in one quarter). yfinance monthly: **-69%** from the 36-month high close of $14.88 (Jan-2024). |
| Bull summary under audit | P0 $4.525; Base 0.52 / Y5 $10.65 (2.35x); Bull 0.06 / Y5 $26.33 (5.82x); P5_touch 4.0% |
| **Red-team verdict** | **KILL** for the 5-10x mandate. Corrected Base Y5 = **1.2x P0** (range 1.2-1.6x). **P5_touch 2.8%, P5_terminal 0.9%, P10_touch 0.2%.** |

**Bottom line.** Titan is not a fraud. It is a structurally low-return, high-cost cyclical manufacturer. To touch 5x, it must exceed **every market-cap peak it has ever printed**, and it must do so after selling the unit that produces ~40% of its trough EBITDA:
- The prior peaks were **$1.32B** (May-2011: $31.42 high x 42.1M shares) and **$1.24B** (Jun-2022: $19.81 high x 62.7M shares). Sources: yfinance monthly highs; SEC dei:EntityCommonStockSharesOutstanding.
- Both peaks came when the business was larger: it had mining tires in 2011 and ITM in 2022.
- The bull dossier already concedes P5_touch ≈ 4%. My job is to show that even its *base* case is too generous:
  - It overstates margin and net cash.
  - It understates dilution.
  - It double-counts part of the ITM proceeds.

---

## 1. Accounting & quality of earnings

Pulled from: 10-Q Q3-26 (accn 0000899751-26-000083, filed 2026-10-29); Q3-26 Ex-99.1 (accn 0000899751-26-000084); 10-K FY25 (accn 0000899751-26-000007); SEC XBRL companyfacts CIK0000899751 (fetched 2026-12-09); Q3-26 call transcript (company IR PDF).

### 1a. The headline numbers are flattered by one-offs. Underlying continuing-ops earnings are near zero.

| Continuing ops, 9M-26 ($M) | Reported | One-off adjustment | Underlying |
|---|---|---|---|
| GAAP operating income | -12.8 | +27.4 restructuring/impairment (Jackson TN), **-8.8 IEEPA tariff refunds booked as a COGS reduction** | **+5.8 (0.5% margin)** |
| Adjusted EBITDA (company) | 63.2 | -8.8 tariff refunds (*not* adjusted out by the company) | **54.4 (5.0%)** |
| GAAP EBITDA (company reconciliation) | 34.7 | n/a | 34.7 (3.2%) |
| Net loss from continuing ops | -37.8 | n/a | n/a |

Q3-26 alone:
- GAAP operating income was -$0.97M; adding back $1.44M restructuring and removing the $3.5M tariff refund gives **-$3.0M underlying**.
- Adjusted EBITDA was $16.4M, or $12.9M ex-refunds (3.8%).
- Sources: 10-Q income statement and Note 1 "IEEPA Tariff Refunds"; Ex-99.1 EBITDA reconciliation.

Q4-26 guide, continuing ops (derived from the CFO on the Q3-26 call):
- Consolidated guide: revenue $410-430M, adjusted EBITDA breakeven to $7M.
- ITM's share: $115-120M of revenue and "around $10 million" of EBITDA.
- So continuing ops are guided to **adjusted EBITDA of -$10M to -$3M on $290-315M of sales**.
- FY26 continuing adjusted EBITDA is therefore **$51-61M (3.7-4.4%)**: $91-101M consolidated less ITM's ~$40M.
- Stripping out the $8.8M of 9M refunds, it is **$42-52M (3.0-3.7%)**. A further ~$6M of net refunds is expected in Q4 ("we intend to reinvest the proceeds"). Whether that $6M is inside the guide is UNVERIFIED.

The bull's base case applies a **7.5-8.0% EBITDA margin** to this business. That is roughly double the real run-rate.

### 1b. "One-off" charges recur

SEC XBRL records impairment and restructuring charges in most down-cycles:
- 2014: $23.2M asset impairment plus $36.6M goodwill impairment.
- 2017: $9.9M.
- 2020: $20.8M.
- 2026: $27.4M (Jackson TN; $23.5M of it is ROU/PP&E impairment).

That averages **~$8M/yr over 2012-2026**. Adjusted EBITDA excludes all of it, so a multiple applied to "adjusted" EBITDA overstates value.

### 1c. Working capital: receivables are clean; inventory and payables are not

| Company-reported cash-conversion metrics, continuing (10-Q MD&A) | Sep-30-2025 | Dec-31-2025 | Sep-30-2026 |
|---|---|---|---|
| DSO | 55 | 51 | 52 |
| **DIO** | **101** | 117 | **111** |
| **DPO** | **56** | 62 | **60** |
| Cash conversion cycle | 100 | 106 | 103 |

- **AR: no stuffing.** Net continuing AR fell from $207.1M (Sep-25) to $187.4M (Sep-26), -9.5%, against Q3 sales down -6.2% (10-Q Note 3). The allowance is $4.57M (2.4% of gross AR). I concede this point to the bull.
- **Inventory build relative to falling sales.** DIO rose 10 days YoY, which management attributes to "higher material costs" (10-Q MD&A). Of $327.2M of continuing inventory, **$207.6M (63%) is finished goods** (10-Q Note 4). If the 2027 recovery is another "false start" (the CEO's own phrase on the Q3-26 call), that is lower-of-cost-or-NRV write-down exposure.
- **Payables stretched 4 days YoY.** On ~$1.15B of annual continuing COGS that is worth roughly **$12-13M of OCF**.
- **9M-26 continuing OCF of $19.3M is mostly working capital.**
  - Management attributes it "primarily [to] favorable changes in working capital".
  - It includes **+$15.9M from other current liabilities**, i.e. accruals including restructuring.
  - The year before, 9M-25 OCF was $1.8M.
  - Continuing FCF for 9M-26 is still **-$6.0M** (Ex-99.1).

### 1d. The balance sheet is re-levering organically, not de-levering

Continuing net debt, company-defined (Ex-99.1 net debt table):
- $363.6M at 2025-09-30.
- $376.0M at 2025-12-31.
- **$393.4M at 2026-09-30, +$29.8M YoY.**

The deleveraging story rests entirely on the ITM sale.

Long-run cash generation is weak. From SEC XBRL consolidated OCF less capex:
- Cumulative FCF over **2010-2025 is $359M**, about $22M/yr. That is **~1.4% of cumulative revenue**.
- FY25 consolidated FCF was **-$24.6M** on $87.9M of EBITDA (OpInc + D&A).
- Cash taxes run ~$20M/yr even in loss years: 2024 $20.4M and 2025 $20.5M paid (XBRL IncomeTaxesPaidNet). 9M-26 is $12.0M paid against a continuing pre-tax loss of $35.3M.

### 1e. Tax and the deferred-tax CAM

- FY25 tax expense was **$49.9M** on a pre-tax loss, an effective rate of **-441.6%**. It was driven by new valuation allowances in the US and Luxembourg (10-K FY25 MD&A). That is a formal signal of three-year cumulative domestic losses.
- The auditor's **only critical audit matter** is DTA realizability: gross DTA of $236.9M less a $161.4M valuation allowance (10-K, BDO report).
- In 9M-26 the company still booked a **$7.7M deferred tax benefit**, and net DTAs rose from $9.1M to $17.7M while losing money.
- The structural consequence is that foreign profits pay cash tax while US losses are trapped. The bull's minimum-$12M cash-tax assumption is reasonable; its base-case FCF conversion is not (see §5).

### 1f. Capitalized costs

- No capitalized-software tag in XBRL.
- Contract liabilities are small: $9.5M per the bull, not material.
- Other long-term assets rose $8.9M in 9M-26 (to $71.2M). This mostly reflects equity-method JV stakes (Rodaros $4M in Q4-25; equity-method carrying value $15.3M at YE25, 10-K).
- No red flag here.

### 1g. Related parties and governance: a pattern, not a one-off

1. **ITM sale to an OEP-linked buyer.** USCO S.p.A. is partly owned by One Equity Partners affiliates, whose chairman **Richard Cashin is a Titan director**. Cashin abstained from the vote (8-K 2026-09-25, accn 0000899751-26-000069).
   - Titan booked a **$38.5M pre-tax loss** on the sale (10-Q Note 2).
   - The price is about 5.2-5.8x ITM's FY26E adjusted EBITDA of ~$40M.
   - ITM's 9M-26 adjusted EBITDA margin was **8.8%** ($30.5M on $346.8M; Ex-99.1, 10-Q Note 2), versus **5.8%** for what Titan keeps.
   - **Titan is selling its higher-margin unit at a below-market multiple to a buyer linked to a director.**
   - Cashin separately sold **276,348 shares at $10.31-10.34** on 2025-07-01 (SEC Form 4 via yfinance).
2. **Debt-funded buyback from a director's funds.**
   - On 2024-10-18 Titan bought **8,005,000 shares at $7.20 ($57.6M)** from the MHR Funds, affiliated with director Mark Rachesky.
   - **$45M of it was borrowed on the revolver** (8-K accn 0000899751-24-000086).
   - At P0 that block is worth $36.3M, a ~$21M mark-to-market loss.
   - It is part of why the revolver carries $133M today.
3. **Aggregate buybacks have not shrunk the share count.**
   - Buybacks since 2022: 2022 $25.0M; 2023 $32.6M; 2024 $16.4M open-market plus the $57.6M MHR deal. **Total ~$131.6M**, at an average price far above $4.54 (XBRL PaymentsForRepurchaseOfCommonStock; 10-K FY25 financing section).
   - The share count still **rose** from 62.66M (Apr-2022) to 64.61M (Oct-2026), because the 2024 Carlstar deal was paid partly in stock: $168.7M of stock plus $143.6M of cash (XBRL).
4. **CEO deferred compensation.** In Oct-2026, after the guidance cut, the CEO received **$2.3M of deferred compensation**, funded with ~332,370 shares placed in a rabbi trust (8-K accn 0000899751-26-000075).
5. **Founder/chairman letter in the ITM sale release.** The release headlines "up to approximately $285 million in total cash value". **$38M of that was dividends received "in recent years"**, i.e. not new cash (8-K Ex-99.1, 2026-09-25). The same letter talks up a "Golden Age of manufacturing", "80 million wheels each year are imported... $8 Billion" and a defense push. These are promotional framings with no disclosed backlog.

### 1h. Auditor, controls, going concern

- **Auditor change:** Grant Thornton was dismissed on 2024-03-14 and replaced by BDO (8-K Item 4.01, accn 0000899751-24-000036). The 8-K states no disagreements and no reportable events. I treat this as **benign**, but note the timing (two weeks after the Carlstar close).
- No "material weakness" or "going concern" language in the Q3-26 10-Q (text search: 0 hits).
- **Going-concern timing risk is real but conditional.**
  - The 7.00% notes mature **2028-04-30** (8-K accn 0000899751-21-000037).
  - The revolver springs to **~2028-01-30** (10-Q Note 9: "91 days prior").
  - If the notes are not refinanced by mid-2027, the ASC 205-40 look-forward window in the Q1/Q2-27 10-Qs captures a ~$400M maturity against ~$50-60M of continuing EBITDA.

**Verdict on accounting:** no evidence of fraud and no revenue-recognition games. Quality of earnings is **low**:
- One-off tariff refunds inflate FY26.
- Payables stretch and accruals drive cash flow.
- Inventory days are rising.
- "Adjusted" EBITDA excludes charges that recur every down-cycle.
- There is a repeated related-party pattern in capital allocation.

---

## 2. Dilution & capital-structure traps

### 2a. Fully diluted share count, re-derived

| Component | Shares | Source |
|---|---|---|
| Basic outstanding | 64,606,569 | 10-Q cover (dei), as of 2026-10-23 |
| Unvested RSUs (no strike) | 1,032,955 | 10-K FY25 stock-comp note, at 2025-12-31. 2026 grants: 215,000 executive (2026-03-10) + 136,000 director (2026-06-23), Form 4s via yfinance. Net of 2026 vestings the Sep-26 balance is ~0.95-1.05M (UNVERIFIED). |
| Options | 229,200 @ $10.55 WAEP, 1.53 yrs left. **0 under TSM at P0.** | 10-K FY25 |
| Rabbi-trust shares (CEO) | 332,370 (conservatively counted) | 8-K 2026-10-16 |
| Converts / warrants / preferred | **None** | 10-Q Note 9 debt table lists only notes, revolver, Titan Europe facilities and Brazil working-capital loans |
| **Fully diluted (TSM)** | **65.97M**, matching the bull | derived |

### 2b. Shelf / ATM / overhang

- **No ATM and no company primary shelf** in the last 24 months.
- The only shelf is a **resale** S-3 (No. 333-282964; 424B3 filed 2024-12-26, accn 0001193125-24-284361). It registers **11,921,766 shares for AIP** (the Carlstar sellers).
- AIP sold **3,041,288 shares at $8.95** on 2026-03-04 and still holds **8,880,478 shares**: 13.9% per its SC 13D/A (accn 0001193125-26-097269), and 13.5% of fully diluted shares.
- **These shares are registered and can be dumped into any rally.** A PE seller that exited a third of its stake at $8.95 is a natural seller on any move toward the $9-10 consensus target. That caps the path to $22.70.
- **No insider open-market purchase since 2025-08-14** (3,500 shares at $8.56), even with the stock at $4.10-4.60. Before that, the now-CFO sold 25,000 shares at $9.24 (2025-06-20). Source: SEC Form 4 via yfinance.

### 2c. Debt stack and refinancing cliff (10-Q Q3-26 Note 9)

| Instrument | Principal | Terms | Maturity |
|---|---|---|---|
| 7.00% senior secured notes | $400.0M | Secured on US plant real estate. Callable since 2024-04-30 "at a premium decreasing ratably to zero". | **2028-04-30** |
| BofA ABL revolver ($225M) | $133.0M drawn; borrowing base $195.8M; LCs $6.4M; **availability $56.4M**; 5.89% | Springing FCCR ≥1.0x if availability < max($17M, 10% of line cap) | 2029-02-28 **or 91 days before the notes, i.e. ~2028-01-30** |
| Titan Europe facilities | $13.1M | 0.8-3.5% | <1 to 5 yrs |
| Brazil working-capital loans | $21.4M (**up from $10.2M at YE25**) | 5.0-6.9% | 1-2 yrs |
| **Total** | **$567.5M** | Maturities: Q4-26 $8.4M; 2027 $25.3M; **2028 $533.4M** | |

Other claims and traps:
- Operating leases of $107.6M.
- Rodaros 80% buy-in commitment of **$10-20M in 2029** (10-K FY25).
- NCI of $7.2M (Voltyre-Prom, Russia).
- **$155.3M of the $172.8M cash (90%) is held abroad** (10-Q Liquidity Outlook). That leaves only ~$17.5M onshore against a US revolver and US notes.
- The ITM proceeds go to the selling entities: Titan ITM Holding S.p.A. and Titan Europe Limited.

**ITM proceeds are overstated in the bull's pro-forma.** The bull adds $241M ($207M price + ~$23M expected closing adjustments + $11M pre-close dividend) and gets ~$154M of pro-forma net debt. Three problems:
1. **The $11M dividend is double-counted.**
   - ITM's disposal-group balance sheet in 10-Q Note 2 has **no cash line**: $351.3M of assets made up of AR, inventory, prepaid, PP&E, ROU, intangibles, DTAs and other assets, less the $38.5M allowance.
   - ITM's cash therefore sits inside the consolidated $172.8M.
   - This is consistent with the CFO's "net debt inclusive of ITM $406M" equalling continuing $393.4M plus ITM's own $12.5M of debt, with no ITM cash term.
   - A pre-close dividend moves money from one Titan pocket to another. It is not new cash against 9/30 net debt.
   - Part of the "~$23M" adjustment (for cash and working capital) may be the same thing again.
2. **The bull ignores Q4-26 cash burn.** Continuing adjusted EBITDA is guided negative. The October note coupon is ~$14M. Q4 capex is $10-15M (FY guide $35-40M less $25.2M spent through 9M). Q4 working capital is seasonally positive.
3. **The bull ignores transaction fees and FX.** The 10-Q says the price is "approximately $211 million... based upon current exchange rates", versus $207M in the 8-K.

Corrected pro-forma net debt at the January 2027 close: **~$170-185M**, using **$175M**, versus the bull's $154M (UNVERIFIED: exact ITM cash balance not disclosed).

**Refinancing math:**
- Post-close gross debt is ~$335-435M depending on how much cash is used to retire notes.
- Against FY26E continuing adjusted EBITDA of $51-61M (incl. refunds), that is **5.5-8.5x gross leverage at the trough**, refinanced in a 2027 window when FY27 consensus EPS is still negative.
- A 2027 high-yield refinancing at ~9-10% versus 7% costs ~$6-10M/yr of extra interest. That is 10-20% of current continuing EBITDA.

**Steelman I cannot kill:** the notes' fair value was $399.3M (99.8% of par) at 2026-09-30 (10-Q fair-value note). The bond market is **not** pricing distress. Default is a tail, not the base case. The bear case is "no equity compounding", not "bankruptcy".

### 2d. Dilution run-rate, honestly computed

- SBC was $3.05M in 9M-26 (~$4.1M/yr). The 401(k) stock match was $1.27M in 9M (~$1.7M/yr; 167,155 treasury shares issued in 9M-26 per the 10-Q equity statement).
- That is ~$5.8M/yr of stock-settled comp. At P0 it costs **~1.3M shares/yr = ~2.0%/yr**.
- The bull uses 1.0%/yr in the base case, which only holds if the share price roughly doubles quickly.
- Equity-funded M&A is this management's revealed preference:
  - Carlstar 2024 was paid with $168.7M of stock.
  - Shares went from 42.1M (2011) to 64.6M (2026), **+2.9%/yr CAGR** (SEC dei cover-page history).
  - Management explicitly plans "accretive acquisitions" with ITM proceeds (8-K and Q3-26 call).

---

## 3. Competitive & margin-compression risk

**Named competitors** (10-K FY25 Item 1, "Competition"):
- Off-highway tires: Alliance Tire Company (Yokohama), Balkrishna Industries (BKT), Bridgestone/Firestone, Michelin, Mitas, Pirelli.
- Wheels: Accuride, Gianetti, Moveero, Jantsa, Kenda, Maxion, OTR, Pronar, Rimex, Trelleborg, Topy, Wanda, Wheels India.
- The 10-K says some competitors are "larger and have greater financial and marketing resources". It also says competitors "have reduced prices in particular product categories, which has prompted Titan to reduce prices as well", and that OEMs "may develop in-house tire and wheel capabilities".

**Titan is the high-cost producer** (yfinance info, fetched 2026-12-09):

| Company | Gross margin | Operating margin | EBITDA margin | EV/EBITDA |
|---|---|---|---|---|
| BKT (BALKRISIND.NS) | 48.2% | 16.9% | 23.4% | 16.9x |
| Yokohama (5101.T; owns ATG / Alliance) | 38.9% | 16.3% | 22.4% | 5.7x |
| Bridgestone (5108.T) | 39.5% | 13.3% | 21.0% | 5.6x |
| **TWI** | **12.7%** | **0.8%** | **4.5%** | 9.6x |

The peers' *EBITDA* margins are 4-5x Titan's. Titan's gross margin is below their operating margin. In a commodity off-highway tire market, low-cost Indian and Japanese-owned producers set price. Titan's own decades of AD/CVD petitions against Indian OTR tires (orders in force since 2017) are evidence that it cannot win on cost.

**The tariff tailwind is reversing.**
- The 10-K (Feb-2026) sold Titan as "uniquely advantaged... amid the evolving global tariff situation".
- The US Supreme Court then struck down the IEEPA tariffs 6-3 in February 2026. They were replaced by a temporary 10% Section 122 duty, effective 2026-02-24 for 150 days unless extended. Its status after ~July 2026 is UNVERIFIED (Covington, WilmerHale, Norton Rose Fulbright summaries).
- Titan's $8.8M of 9M-26 refunds plus ~$6M in Q4 are a **one-time** reversal of tariffs it paid.
- The flip side is that the general tariff wall against imported off-highway tires and wheels is lower than in 2025. Only the narrower AD/CVD orders on Indian OTR tires remain.

**Peak-cycle margins are not the norm.** Consolidated EBITDA margin (OpInc + D&A over revenue, SEC XBRL, *including* ITM and prior portfolios):

| Year | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EBITDA margin | 7.8% | 11.9% | 12.6% | 8.5% | -0.5% | 3.0% | 3.0% | 3.2% | 6.2% | 1.8% | 1.5% | 7.5% | **11.5%** | 10.5% | 5.1% | 4.8% |

- The 16-year **median is ~5.7%**.
- Margins exceeded 10% in only 4 of 16 years, all at commodity or restocking peaks: 2011-12 (mining and ag supercycle) and 2022-23 (post-COVID restocking pull-forward).
- Margins were **≤5.1% in 8 of the last 12 years.**
- Revenue was **$1,821M in 2012 and $1,828M in 2025**: zero nominal growth in 13 years, *despite* the Carlstar acquisition.
- The bull's Base case (8.0%) sits at the 70th percentile of history. Its Bull case (11.5-12% on a continuing business without ITM) has only been reached at supercycle peaks by a larger portfolio.

**Segment evidence of compression, Q3-26 vs Q3-25** (10-Q segment note):
- **Ag:** sales -11.7% to $156.9M; gross margin **7.6% vs 13.2%**; segment loss of -$4.0M. That is a 55% decremental. The CFO: "our price lags the material cost" (Q3-26 call).
- **EMC:** gross margin 7.1%.
- **Consumer**, the Carlstar profit engine: gross margin 27.6% headline, but **24.7% ex the $3.5M tariff refund**. Sales -3.3%.
- **The Jackson TN closure is in Consumer, not Ag:** $27.2M of the $27.4M restructuring charge sits in the Consumer segment. Its savings, if any (no target disclosed), do not offset Ag decrementals. The bull's catalyst table attributes them to "Ag gross margin in 2027".
- Corporate/unallocated costs were $23.4M in 9M-26 (~$31M/yr). Part of that becomes stranded after ITM leaves; the TSA only partly offsets it.

**Customer concentration and pull-forward.**
- Top-10 customers were 33% of 2025 sales and Deere 10% (10-K FY25).
- Deere's FY27 outlook, issued 2026-11 (secondary: agnavigator.com, zacks.com, finimize.com; primary not fetched): US/Canada large ag **+5-15%**, small ag flat, **Europe flat to -5%**, **South America flat to +5%**. Deere says early order books are "running up double digits".
- That helps the NA OEM book. But:
  - Titan's Ag segment includes Brazil, which management says will "start off the year difficult", and Europe.
  - The 2021-22 surge that produced the 11.5% margin was a channel-restocking pull-forward, and it reversed within 24 months (2022 to 2024 margin halved).
  - A 2027-28 restock is a bump, not a re-rating.

**Brand-licence cliff.** Titan's ag tires are sold under the **Goodyear Farm Tire** licence. The farm/ATV agreement **expires at the end of 2029**, with annual renewal options after that (10-K FY25; royalty expense $11.1M in FY25). Inside the 5-year window, a renewal at a higher royalty or a non-renewal would hit Ag pricing power directly.

**Russia.** Voltyre-Prom (64.3% owned) is 4% of sales and 7% of assets (10-K). That is sanction, expropriation and repatriation tail risk, on top of foreign cash concentration.

---

## 4. Pre-mortem (written December 2031): "TWI closed at $1.13, down 75% from $4.54"

1. **Q1-2027: the deleveraging was smaller than advertised.**
   - ITM closed late, after Italian foreign-investment ("Golden Power") and antitrust reviews (closing conditions in 8-K 2026-09-25).
   - Net cash received was ~$215M, not the "$285M total cash value" headline:
     - $38M of the headline was historical dividends;
     - the $11M pre-close dividend was already in consolidated cash;
     - FX and fees took the rest.
   - After Q4-26's negative continuing EBITDA and the October coupon, pro-forma net debt was **~$185M, not ~$154M**.
2. **Feb-2027: the new "continuing mid-cycle" framework disappointed.**
   - Management replaced the old $250M framework (which included ITM) with ~$170M "mid-cycle adjusted EBITDA".
   - FY27 guidance was ~$65-75M.
   - The stock rallied 40% on the first Deere order data. AIP sold its remaining 8.9M registered shares into that rally.
3. **2027: refinancing at a punitive coupon.**
   - With FY27 EPS negative and gross leverage ~6x, the 2028 notes were refinanced in mid-2027 with $325M of new 5-year secured notes at ~10.5%. Cash interest rose ~$10M/yr.
   - ITM cash sitting abroad was used to pay down the US revolver. Brazil working-capital loans were rolled at higher rates.
4. **2027-28: the "recovery" was a restocking blip.**
   - NA large ag rose as Deere guided, but Brazil and Europe did not. Indian and Chinese off-highway imports regained share once the general tariff wall came down.
   - Ag gross margin peaked at ~12% in 2028.
   - Continuing EBITDA peaked at ~$100M (6.5%) in 2028, about 40% of what the 5x thesis required. FCF was roughly breakeven because of interest, ~$15M cash taxes on foreign profits, capex and "one-off" restructuring.
5. **2028-29: capital allocation repeated history.**
   - Promising "accretive M&A", management bought a European/Asian wheel maker for ~$150M, paid half in stock at ~$5.50 (~14M new shares) and half on the revolver.
   - The Rodaros buy-in took another ~$18M in 2029.
   - The Goodyear farm-tire licence was renewed at the end of 2029 only at a higher royalty.
6. **2030-31: the cycle rolled over again.**
   - Ag demand fell back. Continuing EBITDA returned to ~$65M (4.4%), in line with the ≤5% margins of 8 of the prior 12 years.
   - A Voltyre-Prom deconsolidation/write-off added a non-cash loss and stranded ~$20M of cash.
   - Net debt rose back to ~$290M. Shares outstanding were ~82M after M&A stock and ~2%/yr comp issuance.
   - At 6x, EV was ~$390M and equity ~$95M, or **~$1.15/share**.
7. **The root cause.** Investors capitalized a cyclical restock as a structural margin recovery in a high-cost producer that:
   - had sold its best-margin unit to a director-linked buyer;
   - had a 16-year median EBITDA margin of 5.7% and cumulative FCF of ~1.4% of sales;
   - spent most of each upcycle's cash on buybacks at high prices and on stock-funded M&A.

---

## 5. Bull math audit

The bull bridge's arithmetic is internally consistent: $816M EV - $71M net debt - $7M NCI = $738M; $738M / 69.3M = $10.65. The problems are in the inputs.

| # | Bull assumption | Problem (cited) | Correction |
|---|---|---|---|
| 1 | Pro-forma net debt ~$154M (before Q4 and fees); base path reaches $71M by FY31 | Counts the $11M pre-close ITM dividend as new cash although ITM's cash is inside the consolidated $172.8M (10-Q Note 2 has no cash line). Ignores the negative Q4-26 continuing EBITDA, ~$14M October coupon, Q4 capex and fees. | **~$175M at close** (range $170-185M) |
| 2 | Base EBITDA margin 7.5% (FY29) / 8.0% (FY31) | FY26E continuing is 3.7-4.4% incl. refunds and **3.0-3.7% ex-refunds**. The 16-yr consolidated median is 5.7%, and that history *includes* the higher-margin ITM (8.8% vs 5.8% continuing in 9M-26). | **6.5% at FY31** (still a recovery assumption) |
| 3 | Base revenue $1.70B FY31 (4.1% CAGR from ~$1.39B) | Consolidated revenue was flat over 2012-2025 ($1,821M to $1,828M) despite M&A. Continuing 9M-26 +0.9%. FY27 consensus revenue is *down* (yfinance: $1.62B vs $1.72B, mixed ITM bases). | **$1.60B** (2.8% CAGR) |
| 4 | Ag recovery "to 2023 levels (~$980M) adds $80-85M of gross profit" | The 2023 Ag figure is consolidated. Per 10-Q Note 2, ITM "historically... was included within our three reportable segments", so the 2023 Ag base includes some ITM revenue (magnitude UNVERIFIED). The Q3-26 decremental was 55%, not 29%. | Treat $80M as an upper bound |
| 5 | Base FCF $27M (FY29) / $44M (FY31) | TWI's 2010-2025 cumulative FCF was 1.4% of sales. FY25 FCF was -$24.6M on $87.9M EBITDA. Cash taxes ran ~$20M/yr in loss years. "One-off" charges average ~$8M/yr. | FY27-29 FCF **negative** at $69-92M EBITDA; FY31 ~$7M |
| 6 | Dilution 1.0%/yr (base) | At P0, ~$5.8M/yr of stock comp plus 401(k) stock = ~2.0%/yr. Shares grew +2.9%/yr over 2011-26. Equity-funded M&A precedent (Carlstar). | **1.5%/yr**, giving 71.1M FY31 shares |
| 7 | Bull exit 7.0x / 6.5x on peak EBITDA | TWI's own year-end multiple at the 2022 peak was 5.1x (the bull's own table). Peers Yokohama and Bridgestone trade at 5.6-5.7x on 21-22% EBITDA margins. | **5.5x** on peak (7.0x as sensitivity) |
| 8 | Bull margin 12.0% / 11.5% on $2.0-2.1B continuing revenue | Never demonstrated by continuing ops. The 2022 consolidated peak of 11.5% included ITM on $2.17B. A 2031 continuing revenue of $2.1B would exceed the continuing-ops peak. | 10.0-10.5% on $1.9-1.95B |
| 9 | Bull Jackson TN savings in "Ag gross margin" | The charge sits in the **Consumer** segment (10-Q segment note) | No Ag offset |
| 10 | Scenario weights 0.42 / 0.52 / 0.06; bull = 0.40 x 0.35 x 0.45 | P(strong up-cycle peaking by 2030) = 0.40 is generous after two management "false starts". FY27 EPS revisions are still falling: -$0.135 now vs -$0.015 seven days ago and +$0.29 thirty days ago (yfinance eps_trend, 2026-12-09). | **0.40 / 0.55 / 0.05** |

**Corrected bridge** (scratch model; continuing ops; $M):

| Line | Corr. Bear FY31 | **Corr. Base FY31** | Corr. Bull FY31 |
|---|---|---|---|
| Revenue | 1,460 | **1,600** | 1,950 |
| EBITDA margin | 5.0% | **6.5%** | 10.0% (peak FY30 10.5%) |
| EBITDA | 73 | **104** | 195 (FY30 205) |
| Cumulative FCF FY27-31 | -139 | **-37** | +227 |
| Net debt FY31 (start $175-180M, incl. Rodaros $15M) | 335 | **227** | -37 (net cash) |
| Shares | 72.8M (2%/yr) | **71.1M (1.5%/yr)** | 67.6M |
| Exit multiple | 6.0x | **6.0x** (bull's own) | 5.5x |
| Equity value | 96 | **390** | 1,102 |
| **Price / multiple of P0** | **$1.32 / 0.29x** | **$5.49 / 1.21x** | **$16.30 / 3.59x** |

Sensitivities:
- Base at 7.0x: $6.95, **1.53x**.
- Base using the bull's $154M starting net debt: 1.27x.
- Bull revenue with a 6.5% margin: 1.60x.
- Corrected Bull at 7.0x: $20.62, **4.54x** at FY31. At the FY30 peak ($205M x 7.0x, ~$45M net debt): ~$20.5, **~4.5x**.

**Even the corrected Bull case does not reach 5x unless the peak multiple is ≥7.8x or peak EBITDA is ≥$230M.** $230M is effectively the 2022 consolidated all-time peak of $248.5M, earned without ITM.

**Corrected Base-case Y5 multiple of P0: 1.2x** (range 1.2-1.6x), versus the bull's 2.35x. Probability-weighted Y5 value is 0.40 x 0.29 + 0.55 x 1.21 + 0.05 x 3.59 ≈ **0.96x**: a fairly priced cyclical, not an asymmetric one.

---

## 6. Verdict: **KILL**

1. **5x requires the impossible to become ordinary.**
   - $22.70 is a $1.50B fully diluted market cap, 13-21% above every prior cycle-peak market cap ($1.32B in 2011, $1.24B in 2022).
   - Those peaks came with a larger portfolio, before the ITM sale removed ~40% of FY26 EBITDA.
   - It needs ~$230M+ of continuing EBITDA at ≥7x. That is 4x the FY26E continuing run-rate and roughly double my corrected base.
2. **The base case is a ~1.2-1.6x outcome**, consistent with the base-rate median 5-year terminal multiple of 1.1-1.8x. Nothing name-specific pushes it above that.
3. **Quality and governance flags compound the problem:**
   - FY26 earnings are flattered by refunds.
   - "One-offs" recur.
   - Payables are stretched.
   - There are three related-party capital-allocation events in 26 months.
   - The 13.5% registered overhang will sell into strength.
   - Insiders are not buying at the lows.
4. **What I could NOT break:**
   - No fraud signals, clean DSO, and no ATM, convertibles or warrants.
   - Bonds near par.
   - ITM proceeds materially de-risk the 2028 maturity.
   - Deere's FY27 NA large-ag guide (+5-15%) is a genuine tailwind.

   These make TWI a plausible 1.5-2x trough trade for a different mandate. They do **not** make it a 5-10x candidate.

**For the CIO bar (P5_touch > 50%), TWI fails by more than an order of magnitude.** Watchlist status is not warranted either: no realistic KPI path converts this into a >50% 5x probability.

---

## 7. Three falsifiable kill criteria (next 2-4 quarters)

1. **Deleveraging fails.**
   - KPI: company-defined continuing net debt (Ex-99.1 net debt table) at **2027-03-31 > $200M**, OR ITM not closed by 2027-03-31, OR net cash received at close < $200M.
   - The bull's thesis needs ~$154-165M.
   - Window: Q1-27 10-Q (~late Apr-2027).
2. **No earnings recovery despite Deere's +5-15% guide.**
   - KPI: **H1-2027 continuing adjusted EBITDA excluding tariff refunds < $42M**. The H1-26 comparable is $46.8M reported less $5.3M of refunds = $41.5M.
   - OR the FY27 initial guide midpoint for continuing adjusted EBITDA is < $75M.
   - OR Ag segment gross margin is below 10% in both Q1-27 and Q2-27 (9M-26: 10.3%; Q3-26: 7.6%).
   - Window: FY27 guide (~late Feb-2027) and the Q1/Q2-27 reports (by ~early Aug-2027).
3. **Refinancing is expensive or dilutive.**
   - KPI: by the Q2-27 10-Q, the $400M 7.00% notes due 2028-04-30 are not refinanced or extended, OR they are refinanced at a cash coupon **≥ 9.5%**, OR with any equity-linked component (convertible, warrants, or an equity raise > 5% of shares outstanding), OR any substantial-doubt / going-concern language appears.
   - Window: by ~Aug-2027.

---

## 8. Adjusted probabilities

**Outside-view anchor** (`05_calibration/base_rates.json`, 7 windows 2011-2021, survivors only, so biased upward):
- TWI's fully diluted cap of $299.5M puts it in the **$150M-$1B** bucket:
  - mean P(touch ≥5x) = **8.4%** (range 3.7-11.3%);
  - P(terminal ≥5x) = **4.5%**;
  - P(touch ≥10x) = **2.0%**.
- The broader $150M-$5B bucket averages 6.0% for touch ≥5x.
- `survivorship_check.json` shows selection on the outcome nearly triples hit rates in extreme cells (null model, selected 30.5% vs unselected 11.1%). The broad buckets are inflated less, so I apply ×0.7.
- TWI's -69% drawdown from its 36-month high puts it **outside** the ">80% drawdown" cell that drives the in-sample 55% artifact in `conditional_rates.json`.

**TWI's own history** (yfinance monthly since 1993; my computation):
- Across all monthly starts, P(touch 5x in 60 months) = 15.3%.
- For starts in the **-60% to -80% drawdown bucket** (n = 86 monthly starts): 23% touched 5x and 10.5% touched 10x. **But the hits come from only two independent episodes**: 2002-03 (ahead of the 2004-08 commodity supercycle) and 2019-20 (COVID stimulus plus the 2021-22 ag restock). Both started from market caps of roughly $60-250M.
- At the -40% to -60% bucket the rate drops to 8%.
- I use this only as a modest uplift.

**P5_touch chain:**
1. Base rate, $150M-$1B bucket: **8.4%**.
2. ×0.7 survivorship haircut: **5.9%**.
3. ×1.4 for verified cyclical-trough features:
   - -69% from the 36-month high and -43% in 13 weeks (IBKR);
   - beta 1.49 (yfinance);
   - own-history 5x episodes from similar drawdowns;
   - Deere FY27 NA large-ag +5-15% with early orders up double digits.
   - Result: **8.3%**.
4. ×0.4 because 5x needs a **$1.50B market cap, above every prior peak ($1.24-1.32B)**, on a smaller business after the ITM sale, plus ≥$230M of continuing EBITDA (≈ the 2022 consolidated all-time peak of $248.5M, without ITM). Result: **3.3%**.
5. ×0.85 for verified near-term negatives:
   - continuing Q4-26 adjusted EBITDA guided negative;
   - FY27 consensus EPS -$0.135 and still being cut;
   - FY26 flattered by $8.8M+ of tariff refunds;
   - continuing net debt +$29.8M YoY;
   - 8.88M AIP registered overhang;
   - no insider buying.
   - Result: **2.8%**.
6. Takeover at ≥5x P0: +0. No bidder is known; a trough-cycle takeout would carry a 30-60% premium.

**P5_touch = 2.8%** (bull: 4.0%).

**P5_terminal chain:**
1. Base rate: **4.5%**.
2. ×0.7 survivorship: 3.1%.
3. ×1.2 cyclical trough (own-history terminal ≥5x was 14% in the drawdown bucket, but from two episodes): 3.8%.
4. ×0.4 market-cap ceiling: 1.5%.
5. ×0.85 near-term negatives: 1.3%.
6. ×0.7 because a fixed-date December-2031 price falls late-cycle for a 2027-28 recovery, and TWI peaks mean-revert hard: -66% from the 2022 high to the 2024 close; 2011 high $31.42 to 2015 low $3.48 (-89%). Result: **0.9%**.

**P5_terminal = 0.9%** (bull: 2.0%).

**P10_touch chain:**
1. Base rate: **2.0%**.
2. ×0.7 survivorship: 1.4%.
3. ×1.4 cyclical: 2.0%.
4. ×0.1 because it needs a $2.99B cap (2.3x any prior peak) and ~$400M+ of continuing EBITDA (1.6x the consolidated all-time peak). TWI's own 10x episodes all started below ~$250M of cap and in >80% drawdowns. Result: 0.20%.
5. ×0.85 near-term negatives: **~0.2%**.

**P10_touch = 0.2%** (bull: 0.4%).

**Consistency checks:**
- P10_touch (0.2%) ≤ P5_touch (2.8%), and P5_touch ≥ P5_terminal (0.9%).
- In my corrected scenarios only the Bull (p = 0.05) can reach 5x, and only in its upper tail:
  - Corrected Bull Y5 is 3.6-4.5x, so P5_terminal 0.9% ≈ 18% of bull paths.
  - P5_touch 2.8% ≈ 0.05 x ~45% (peak-year overshoot at ≥7.8x or EBITDA ≥$230M), plus ~0.5% for fat-tail paths outside the modelled bull (supercycle or accretive M&A).
- **CIO bar (P5_touch > 50%): NOT MET**, by ~18x.

---

## Sources (all fetched 2026-12-09)

**Market data**
- IBKR `get_price_snapshot`, conid 13073 (last, bid_ask, prior_close, top_status, misc_statistics), ts 2026-12-09 20:59:56 UTC.
- yfinance 1.8: TWI monthly history (adjusted and unadjusted) since 1993, splits, info (beta, short %, targets), earnings/revenue estimates and eps_trend, insider_transactions (SEC Form 4 feed).
- Peer info from yfinance: BALKRISIND.NS, 5101.T, 5108.T.

**SEC EDGAR** (via `common.sec_text` / `sec_json`)
- 10-Q Q3-26, accn 0000899751-26-000083: https://www.sec.gov/Archives/edgar/data/899751/000089975126000083/twi-20260930.htm. Income statement, balance sheet, cash flow, Notes 1-4, 9, 14 and 19, MD&A cash-conversion table, Liquidity Outlook.
- Q3-26 Ex-99.1, accn 0000899751-26-000084: https://www.sec.gov/Archives/edgar/data/899751/000089975126000084/q326earningsreleaseex99.htm. Adjusted EBITDA reconciliation, net debt and FCF tables.
- 10-K FY25, accn 0000899751-26-000007: https://www.sec.gov/Archives/edgar/data/899751/000089975126000007/twi-20251231.htm. Competition, customers, Goodyear licence, Russia, auditor reports and CAM, tax, stock comp, Rodaros.
- 8-K ITM sale, accn 0000899751-26-000069 (2026-09-25), and Ex-99.1.
- 8-K CEO deferred comp / rabbi trust, accn 0000899751-26-000075 (2026-10-16).
- 8-K board appointment, accn 0000899751-26-000091 (2026-12-01).
- 8-K recast for discontinued ops, accn 0000899751-26-000088 (2026-11-13).
- 8-K MHR repurchase, accn 0000899751-24-000086 (2024-10-21).
- 8-K auditor change (Item 4.01), accn 0000899751-24-000036 (2024-03-19).
- 8-K 7.00% notes issuance, accn 0000899751-21-000037 (2021-04-22): maturity 2028-04-30 and redemption terms.
- 424B3 resale prospectus (AIP, 11,921,766 shares), accn 0001193125-24-284361.
- SC 13D/A (AIP 8,880,478 shares), accn 0001193125-26-097269.
- XBRL companyfacts CIK0000899751 (annual revenue, operating income, D&A, OCF, capex, SBC, cash taxes, impairments, buybacks, acquisition stock; dei shares outstanding history).
- Submissions JSON CIK0000899751.

**Transcript and web**
- Q3-26 earnings call transcript (company IR): https://s22.q4cdn.com/694576905/files/content_files/Q3-26-Transcript-_edited_-Final.pdf
- Deere FY27 outlook (secondary):
  - https://www.agnavigator.com/Article/2026/11/25/john-deeres-fy26-results-sales-slip-amid-weak-farm-economics-brazil-headwinds/
  - https://zacks.com/stock/news/3036595/de-q4-earnings-call-points-to-a-gradual-farm-equipment-recovery
  - https://finimize.com/content/deeres-2027-outlook-landed-short-of-wall-streets-bar
- IEEPA ruling and Section 122:
  - https://www.cov.com/news-and-insights/insights/2026/02/ieepa-tariffs-terminated-replacement-section-122-tariffs-take-effect
  - https://www.wilmerhale.com/en/sitecore/content/whlaunch/home/research/news-publications/20260220-supreme-court-strikes-down-ieepa-tariffs-what-now
  - https://www.nortonrosefulbright.com/en-us/knowledge/publications/20f2de87/potential-refunds-us-supreme-court-overturns-ieepa-tariffs
- Web search for a 2026 rating action or notes refinancing found none (2026-12-09).

**Calibration and pipeline inputs**
- `05_calibration/base_rates.json`, `survivorship_check.json`, `conditional_rates.json`
- `02_dossiers/TWI_bull.md`
- `01_screen/shortlist.json` (TWI), `01_screen/data/shortlist_enriched/TWI.json`, `TWI_press_release_scan.json`, `01_screen/data/triage/web_notes.json`, `01_screen/screen_report.md` §4-5

**UNVERIFIED items** (excluded from the math or flagged):
- ITM's cash balance inside the consolidated $172.8M.
- The exact closing adjustments.
- Whether the ~$6M Q4 refund is in the guide.
- The Sep-26 unvested RSU count.
- The ITM share of 2023 Ag sales.
- Section 122 status after July 2026.
- Deere's primary release wording.
- Rating-agency views.
