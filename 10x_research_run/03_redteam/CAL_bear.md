# CAL: Stage-3 Short-Seller Red-Team (Caleres, Inc.)

**Mandate:** destroy the bull thesis. I re-verified the bull dossier (`02_dossiers/CAL_bull.md`) against primary sources: SEC EDGAR XBRL companyfacts, the Q3 FY26 10-Q, the FY25 10-K, the Q3 FY26 and Q4 FY25 8-K Ex-99.1 releases, the 2026 DEF 14A, IBKR, yfinance, and the project's own calibration panel. I did not take any bull figure on trust. Fiscal-year convention: FY26 is the year ending ~2027-01-30, and Q3 FY26 is the quarter ended 2026-10-31.

## Header

| Field | Value |
|---|---|
| Ticker / CIK | CAL (NYSE), IBKR conid 194318432; CIK 14707 |
| **P0** | **$8.90**: IBKR `get_price_snapshot` last (SMART, REALTIME), ts 1796849998 = **2026-12-09 20:59:58 UTC**. Prior close $8.74; bid/ask $8.71/$8.98 (wide at the close). Cross-check: yfinance daily close $8.89 (2026-12-09). |
| 5x / 10x price | **$44.50 / $89.00**. Since 2005, the unadjusted yfinance history shows a highest intraday print of **$44.51 (2024-08-23)** and a highest close of **$43.97**. **5x P0 is therefore the all-time high to the cent, and 10x is 2.0x the all-time high.** |
| Market cap at P0 | $307.2M on basic shares (34,512,958 on the 10-Q cover, 2026-11-27); $315.4M on 35.44M fully diluted shares (re-derived in §2) |
| EV | $536.9M excluding leases ($307.2M + $266.4M ABL - $36.7M cash, 10-Q 2026-10-31). **$1,162.0M including $625.1M of operating-lease liabilities.** |
| Market context | IBKR misc_statistics (2026-12-09): 52-week high $15.01, low $8.61. yfinance monthly: -78% from the 36-month high monthly close ($40.41). Short interest 3.71M shares = 11.1% of float (yfinance, as of 2026-11-13). |
| Bull summary under audit | P0 $8.86; Base 0.55 / Y5 $20.87 (2.36x); Bull 0.05 / Y5 $59.38 (6.70x); P5_touch 4% |
| **Red-team verdict** | **KILL** for the 5-10x mandate. Corrected Base Y5 = **1.48x P0**. **P5_touch 2.5%, P5_terminal 1.0%, P10_touch 0.1%.** |

**Bottom line.** Caleres is not a fraud, and the bull dossier is unusually honest: it already answers NO on 5-10x. My job is to show that even its *base case* (2.36x) is too generous, and that its 4% P5_touch still leans the wrong way. Five points carry the argument:
1. The "recovery" in FY26 is mostly a one-off tariff refund plus a tariff-rate holiday.
2. Famous Footwear, about half of sales, is close to zero operating profit and still deteriorating.
3. The cheap EV/sales optic disappears once the $625M of leases is counted.
4. Share issuance at $9 is a real dilution leak.
5. The 5x target is the all-time high. It was printed when the company earned roughly **3x today's adjusted EBIT**.

---

## 1. Accounting & quality of earnings

### 1a. GAAP FY26 is a tariff-refund year. Underlying earnings are close to the FY25 trough.

| TTM to 2026-10-31 ($M) | Value | Source |
|---|---|---|
| Revenue | 2,849.3 (+5.5% YoY) | XBRL `RevenueFromContractWithCustomerIncludingAssessedTax`, quarterly series |
| Revenue growth excluding Stuart Weitzman (SW; ~$143M non-comparable: $86.4M H1 FY26 per 10-Q Note 3, plus $56.4M Q4 FY25 per bull/8-K) | **≈ +0.2%** | derived |
| GAAP operating income | 98.3 (3.45%) | XBRL `OperatingIncomeLoss`: Q4 FY25 = FY25 $6.372M - 9M FY25 $32.844M = **-$26.5M**; plus 9M FY26 $124.771M |
| Less: IEEPA tariff refund booked in COGS (all in Brand Portfolio) | -55.6 | 10-Q Note 17 and segment footnote (2): "$55.6 million of cost reductions related to tariff refunds" |
| **GAAP operating income ex-refund** | **42.7 (1.50%)** | derived |
| Adjusted operating income (company non-GAAP) | 62.8 (2.20%) | 8-K Ex-99.1 Sched. 5: 9M FY26 $74.375M (acc. 0000014707-26-000172) + Q4 FY25 **-$11.622M** (acc. 0000014707-26-000039). I verified both against the filings. |
| Q4 FY26 guide | Sales down LSD, GM flat, adjusted EPS -$0.05 to +$0.06 | 8-K 2026-12-03 |
| FY26E adjusted operating income | ≈ $76-81M (≈2.7-2.8%) | derived: 9M $74.4M + Q4 guide converted at ~32.9M shares, 26% tax, ~$4M Q4 interest |

- **The "recovery" is narrow.** On a TTM basis, ex-refund GAAP operating margin is **1.5%**, against 1.5% in the prior TTM (Stage-1 `op_margin_ttm_prior` = 1.51%). Excluding the refund, **TTM operating income growth is ~zero**, while revenue grew $147M through the acquisition.
- **What the guide implies.** The FY26 guide (GAAP EPS $2.47-2.57, including **$1.23/share** of refund) implies an adjusted margin around 2.75%. That is half of FY24's 5.8% adjusted margin ($157.0M; Q4 FY25 8-K Sched. 5).
- **Not just a lag.** The Q4 FY26 guide (adjusted EPS around zero, sales down LSD) came two weeks after management reaffirmed $1.50-1.65 on 2026-11-19 (8-K acc. 0001104659-26-130237). The exit rate into FY27 is weak; the trough is not simply in the past.

### 1b. The margin gain is tariff-sourced, so it is policy-dependent

- **Q3 FY26 gross margin.** 44.5% vs 41.8%. The MD&A attributes the increase to "**lower ongoing tariffs** and the continuation of our tariff mitigation efforts for our Brand Portfolio segment, **partially offset by lower product margins on certain key brands and higher promotional activity at our Famous Footwear segment**." In addition, Q3 FY25 carried a $7.7M SW inventory step-up (10-Q MD&A).
- **How much is tariffs.** The bull cites the CFO's call comment that "about half" of Brand Portfolio's +510 bp adjusted gross-margin gain came from the lower tariff environment.
- **The tariff regime has not settled.** IEEPA tariffs were struck down in Feb-2026. A temporary 10% Section 122 tariff followed, then new Section 301 rates on 2026-07-24. **On 2026-11-25, USTR proposed new Section 301 tariffs on 14 countries that "may become effective in 2027"** (10-Q, "Known Trends").
- **Vietnam is on the list.** Secondary legal and trade sources (BDO, Flexport, STR, Feedstuffs; accessed 2026-12-09) report a **Vietnam proposal of up to 35% (20% alternative under a reciprocal deal)**, with textiles, apparel and footwear cited, and **18% for Cambodia**. Comments are due Jan-5 and hearings start Jan-25. I could not retrieve the primary Federal Register notice, so the exact rates are **UNVERIFIED**.
- **Exposure.** Caleres' own 2025 sourcing was **Vietnam $284.7M + Cambodia $45.3M = $330.0M of $451.0M (73%)** (10-K FY25, Item 1 sourcing table).
- **Sensitivity.** Every +10 pts of tariff on that base is **≈$33M of gross annual cost before mitigation**, which is **~53% of TTM adjusted EBIT ($62.8M)**. This is an approximation: it assumes dutiable value ≈ the 10-K sourcing dollars.

### 1c. "Non-recurring" charges recur every year

- **Restructuring and other special charges** (XBRL `RestructuringCharges`): FY21 $13.5M, FY22 $2.9M, FY23 $6.1M, FY24 $7.2M, **FY25 $20.9M**, 9M FY26 $5.2M net.
- **The 9M FY26 net figure is flattered.** It nets a **$3.9M gain on selling an HQ parcel** (10-Q Note 6). Gross 9M FY26 charges are ≈$9M: $5.8M for store closures and severance, $1.4M for HQ relocation, plus SW integration costs.
- **GAAP-to-adjusted gap.** FY25 was $36.6M (GAAP $6.4M vs adjusted $43.0M). The six-year average of restructuring alone is ~$9M/yr.
- **Implication.** Any bridge that capitalizes "adjusted" EBIT should deduct ~$6-9M/yr of recurring special charges. The bull's base-case "operating margin" never states which basis it uses.

### 1d. Working capital: clean receivables, but credit and markdown signals are worsening

| Item | Q3 FY26 (2026-10-31) | Q3 FY25 (2025-11-01) | Read |
|---|---|---|---|
| AR (XBRL `AccountsReceivableNetCurrent`) | $186.8M | $180.8M | +3.3% vs sales +0.3%. DSO 21.5 vs 20.8 days: a small drift, not a red flag. |
| Allowance for credit losses | **$9.2M** | $13.7M | **$8.1M written off** in 9M FY26 (balances "previously reserved"; 10-Q Note 4). The DEF 14A (2026-04-16) attributes FY25's hit to "**bad debt expense related to select wholesale customers**". |
| Credit-loss expense, 9M | **-$0.165M** (net release) | +$4.666M | **~$4.8M YoY tailwind** to 9M FY26 operating income from lower bad-debt expense. Part of the "recovery" is the non-repeat of FY25 customer failures. |
| Customer allowances & discounts (liability) | **$22.4M** | $18.0M | **+24% YoY** vs Brand Portfolio sales +3%: rising markdown and chargeback support to wholesale accounts (10-Q Note 4 contract balances). |
| Inventory (XBRL `InventoryNet`) | $676.1M | $678.2M | Flat, but DIO 140 vs 134 days. Q2 FY26 peaked at **$754.2M (+8.8% YoY)**. 9M cash-flow inventory use was -$65.7M vs -$27.7M. |
| LIFO reserve | $16.6M | $14.0M | Rising. Minor. |
| Markdown reserve (critical audit matter) | $33.2M on $594.5M finished goods at 2026-01-31 | — | EY's CAM is "Inventory Markdown Reserves" (10-K FY25, p.44). Famous is "right-sizing our lifestyle athletic inventory" (8-K 2026-12-03), which is markdown risk in Q4/Q1. |

**Cash conversion ex-refund deteriorated.**
- 9M FY26 OCF was $75.4M, including the **$57.4M** refund. Excluding it, OCF is **~$18.0M**, vs **$40.5M** in 9M FY25 (10-Q MD&A liquidity table).
- TTM FCF ex-refund: OCF $138.2M - $57.4M - capex $48.1M - software $3.6M = **~$29M (1.0% of sales)**.
- FY25, the cleanest recent year, was $35.3M.
- The ABL fell $88.6M YoY "funded in part by cash received from tariff refunds" (10-Q MD&A). **Without the refund, organic deleveraging over the last 12 months was ~$31M.**

### 1e. EBITDA optics vs GAAP, and SBC

- **Stage-1 EV/EBITDA of 3.6x is wrong.** It used GAAP TTM EBITDA of $146.5M, which includes the $55.6M refund and excludes leases.
- **Correct ex-refund figures.** TTM adjusted EBITDA is $62.8M + D&A $64.7M (XBRL `Depreciation` $48.2M + `AmortizationOfIntangibleAssets` $11.6M + `CapitalizedComputerSoftwareAmortization1` $4.8M) = **$127.5M**. EBITDAR is **$303.3M** (TTM operating lease cost $175.8M, XBRL `OperatingLeaseCost`). Lease-adjusted net debt is **$854.8M = 2.8x EBITDAR**.
- **Lease-inclusive EV/sales.** EV/sales including leases is **0.41x, not 0.19x**. yfinance shows EV $1,148.8M and EV/EBITDA 9.2x (2026-12-09), against DBI at 11.1x and GCO at 10.5x. **On a lease-inclusive basis CAL is cheap, not anomalously cheap.**
- **SBC.** $13.2M TTM (XBRL `ShareBasedCompensation`). That is 0.46% of revenue, but **4.3% of today's market cap per year**. See §2.

### 1f. Capitalized costs, M&A history, auditor, governance

- **Capitalized software.** $3.6M TTM, immaterial. There are no contract assets or deferred customer-acquisition costs of note. **Not a flag.**
- **M&A track record.** Goodwill is carried net of **$415.7M of accumulated impairments**, and intangibles net of **$106.2M** (10-K FY25, goodwill/intangibles note). Indefinite-lived trade names show $92.0M of accumulated impairment on a $107.4M cost basis (10-Q).
- **Stuart Weitzman.** Bought 2025-08-04 for **$109.2M** with revolver money (10-Q Note 3). It lost **-$23.3M** (adjusted operating) in FY25, including -$12.1M in Q4 FY25 alone (Q4 FY25 8-K Sched. 5), and **-$4.5M adjusted in H1 FY26**. The acquisition consumed ~$109M of debt capacity and has so far produced losses. Its $12.8M trademark and ~$11M of goodwill are the next impairment candidates if it does not reach breakeven.
- **Auditor and controls.** Ernst & Young LLP (St. Louis) gave a clean opinion and effective ICFR at 2026-01-31 (10-K, signed 2026-04-02). No 8-K Item 4.01/4.02 in 12 months (Stage-1 pack). No going-concern or material-weakness language in the 10-K or 10-Q.
- **Management churn: a governance flag.** 8-K Item 5.02 filings (EDGAR submissions, read 2026-12-09):
  - Famous division president resigned (2025-04-04).
  - Chief Accounting Officer retired (2025-06-13), replaced by an outside hire (2025-09-15).
  - **CFO departed** (2026-01-22). The new CAO was promoted to CFO (2026-05-20).
  - Famous president Brian Costello is retiring, with David Law taking over in Q1 FY27 (2026-11-19). **That makes three Famous leaders in ~2 years and three people in the CFO/CAO seats in ~12 months.**
- **Related parties.** None disclosed in the 10-Q. The 10-K defers to the proxy, which describes the policy. Any specific transactions are **UNVERIFIED (not material on what I read)**.

---

## 2. Dilution & capital-structure traps

### 2a. Fully diluted share count, re-derived

| Component | Shares (M) | Source |
|---|---|---|
| Cover shares outstanding (includes ~1.78M unvested participating restricted shares; basic WASO is 32.73M) | 34.513 | 10-Q cover 2026-11-27 (XBRL dei) |
| PSUs (upper bound: 306,056 outstanding at FY25 end + 539,656 granted in 2026) | 0.846 | bull, from 10-K Item 12 / 10-Q Note 13 (vesting/forfeiture of the 2023 award UNVERIFIED) |
| Director RSUs (cash or stock) | 0.081 | 10-Q Note 13 |
| **TSM fully diluted at P0** | **35.44** | derived (agrees with bull) |
| Stock-price-incentive awards (vest at $19/$22/$25 average closes, 2026-28) | +0.469 | 10-Q Note 13. Out of the money at P0, but they **dilute in exactly the paths where the bull needs every share to count**. |
| Options / warrants / converts / preferreds | **0** | 10-Q contains no "convertible", "warrant" or "preferred stock" text (keyword scan); 10-K Item 12 |

### 2b. The real dilution leak: SBC paid in shares at $9

- **Equity issuance.** Net issuance from equity plans was **912,946 shares in 9M FY26** (XBRL `...SharesIssuedInPeriod`), against **250,000 repurchased** ($3.1M; XBRL `PaymentsForRepurchaseOfCommonStock`).
- **Net result.** Cover shares rose **+1.82% YoY** (33,895,562 at 2025-11-28 → 34,512,958 at 2026-11-27). The bull's "3-year share CAGR -1.0%" is backward-looking: it was produced by the **$65.0M FY24 buyback**, which happened at $30-40 prices.
- **The 2026 plan reserve (DEF 14A 2026-04-16):**
  - 1,456,490 shares were subject to awards or available at 2026-03-31.
  - The plan adds **1,400,000 new shares**, lifting fully diluted overhang to **~9.86%**.
  - The company says the reserve will last "**approximately one to two years**".
  - The 2023-25 burn rate was 2.52%, when the stock traded at $20-40.
- **At $9, the same dollar grant value means 2-4x the shares.** $13.2M of annual SBC at $9-12 equals **1.1-1.5M shares a year (3-4% gross dilution)**. Merely standing still would take **$12-15M a year of buybacks**, which is **40-50% of TTM ex-refund FCF (~$29M)**.
- **Another authorization is coming.** Expect a new share request by the 2027 or 2028 proxy.

### 2c. Shelf, ATM, converts, royalties

- **Shelf / ATM.** EDGAR submissions (since 2024-06) show **no S-3, 424B or ATM**. The only registration is an **S-8 (2026-05-28)** for the 2026 plan.
- **Other instruments.** No converts, warrants, preferreds, or royalty or synthetic-royalty financings (10-Q Note 11).
- **This is the bull's strongest structural point, and I concede it.** Equity-raise dilution is not the risk. The risk is SBC dilution at low prices plus lease leverage.

### 2d. Debt, covenants and the lease wall

| Obligation | Amount | Terms / risk | Source |
|---|---|---|---|
| ABL revolver | **$266.4M** drawn + $7.6M LCs; **$329.0M** availability | $700M facility subject to a **borrowing base**; SOFR + spread; **matures 2030-06-27, inside the 5-year window**. **Springing FCCR ≥1.25x** if excess availability falls below the greater of 10% of the Loan Cap and **$56.0M** for 3 consecutive business days, plus cash-dominion triggers. | 10-Q Note 11; 10-K FY25 Note 12 |
| Operating leases | **$625.1M** ($123.3M current) | **Up $19.0M YoY (+3.1%) while the Famous fleet shrank 823 → 798 stores and 5.4 → 5.2M sq ft.** The liability rose $35.8M QoQ in Q3. Renewals and new leases (including the HQ relocation) are offsetting closures. | XBRL `OperatingLeaseLiabilityCurrent/Noncurrent`; 10-Q MD&A store counts |
| Undiscounted lease commitments | $693.5M ($192.0M due within 1 year) | Cash rent is ~$175M a year of fixed cost against a business earning ~$43-63M of EBIT | 10-K FY25 contractual obligations |
| Purchase obligations | $597.5M ($578.1M within 1 year) | Inventory commitments that must clear through a weakening channel | 10-K FY25 |

- **The cliff is not the 2030 ABL maturity.** At today's availability the ABL is very likely refinanceable.
- **The real trap is a borrowing-base squeeze.** Shrinking Famous inventory (store closures, "right-sizing" athletic) shrinks the collateral base. At the same time, lease costs are sticky and Q4 earnings are seasonally negative (Q4 FY25 adjusted operating loss -$11.6M; Q4 FY26 adjusted EPS guided to ≈0).
- **Even so, FCCR is not near-term binding.** Excess availability is ~6x the $56M floor. **Ruin risk is low over 2027-28. The risk is a slow bleed, not a blow-up.** That matters for the probabilities: it cuts both the left tail and the convexity.

---

## 3. Competitive & margin-compression risk

**Famous Footwear (Q3 FY26 sales $405.1M, -3.3%; ~50% of TTM segment sales) is a structurally squeezed middleman.**

| Evidence | Value | Source |
|---|---|---|
| Famous GAAP operating margin trend | 7.7% (FY23) → **5.6% (FY24, $87.1M)** → **3.1% (FY25, $47.2M)** → **0.9% (9M FY26, $9.9M)** | 10-K FY25 segment note (FY24/FY25); 10-Q segment table |
| Q3 FY26 Famous adjusted operating earnings | **$9.8M vs $20.9M (-53%)**; gross margin 40.3% (-130 bp) on "higher promotional activity" | 8-K Sched. 5; 10-Q MD&A |
| Comps | -2.6% Q3, **-3.7% 9M**, "driven by a **decline in consumer traffic**"; athletic down HSD, fashion up MSD | 10-Q MD&A; 8-K 2026-12-03 |
| Fleet | 798 stores (opened 10, closed 33 in 9M FY26); ~50 closures targeted for the year | 10-Q; Fox Business (bull-cited) |
| Supplier concentration | **Nike, Skechers, adidas ≈ 24% of consolidated sales** (2023-2025), with no long-term contracts | 10-K FY25 Item 1A / Note 8 |
| Top supplier in decline | **Nike: revenue -4.3%, share price $35.25, 52-week change -48%** | yfinance `info`, 2026-12-09 |
| Channel peers | **Designer Brands (DSW):** $3.95, market cap $202M, revenue -1.2%, operating margin 2.3%, 52-week -48%. **Genesco:** revenue -3.0%, operating margin 1.6%. **Shoe Station Group (ex-Shoe Carnival):** Q3 2026 comps -3.7%, gross margin -570 bp (FashionUnited 2026-11-25, bull-cited; not independently re-verified). | yfinance 2026-12-09; web |

- **The athletic brands are fighting for share themselves.** When they go DTC and pull wholesale allocation, Famous loses the hottest product first (the "lifestyle athletic" mix problem management describes).
- **What is left is promotion.** Famous falls back on promotional cadence (gross margin -130 bp). That is the margin-compression mechanism.
- **The bull's strongest point does not survive leases.** The bull argues that BP adjusted EBIT ($125.7M) less half of corporate is worth more than today's EV, so "Famous is valued below zero". But Famous carries **the majority of the $625M lease liability** (exact split UNVERIFIED) and ~$175M a year of rent. At a 1% operating margin, the equity value of a store chain net of its lease and severance obligations **can rationally be negative**. Separating it would require funding the exit, not unlocking value.

**Brand Portfolio (Q3 FY26 $395.1M, +3.0%): margins at peak, propped by tariffs.**
- **Margin history.** 9M FY26 adjusted operating margin was **10.7%** ($117.0M / $1,091.9M; 8-K Sched. 5), against FY23 11.4%, FY24 10.5% adjusted, and FY25 4.1% adjusted (IEEPA tariffs and SW losses).
- **BP is back near its pre-tariff peak, during a tariff holiday.** That is peak-cycle, not trough, margin. About half the Q3 gross-margin gain is tariff-driven.
- **The Vietnam/Cambodia exposure in §1b threatens ~$33M per 10 pts of tariff**, before price increases into an already promotional channel.
- **Wholesale counterparties are weakening.** Customer allowances and discounts are +24% YoY (§1d). FY25 bad debt on "select wholesale customers" forced an $8.1M write-off.
- **Named competitors:**
  - Steve Madden (SHOO): yfinance revenue +15.7%, operating margin 6.6%. It competes head-on with Sam Edelman in women's fashion.
  - Wolverine (WWW): revenue +7.5%, operating margin 9.5%. Comfort and casual.
  - Skechers: comfort. It went private, so there is no current data (UNVERIFIED).
  - Vionic and Naturalizer compete in a crowded "comfort" category.
  - BP licensed products (Dr. Scholl's and others) carry **minimum-royalty** obligations and renewal risk (10-K risk factors).

**Corporate cost creep.**
- Adjusted Eliminations & Other ran **-$59.2M (FY24) and -$59.1M (FY25)**, then **-$80.4M TTM**. 9M FY26 was -$57.1M vs -$35.7M a year earlier (8-K Sched. 5).
- Q3 S&A was 40.7% of sales (+130 bp), "**primarily reflecting higher marketing and incentive compensation**" (8-K 2026-12-03).
- Part of the TTM gain is being spent on bonuses accrued in a refund-inflated year.

**Pull-forward and timing.** The Q2 FY26 inventory build (+8.8%) and "softening demand trends in the last few weeks" (8-K 2026-12-03) point to channel destocking into Q4/Q1, not latent demand.

---

## 4. Pre-mortem (written December 2031): "CAL closed at $2.20, down 75% from $8.90"

1. **2027: the tariff holiday ended.** The Section 301 "excess capacity" tariffs proposed on 2026-11-25 were finalized in mid-2027. Vietnam landed in the 20-35% range and Cambodia near 18%. Caleres sources ~73% of directly sourced product from those two countries. Brand Portfolio gross margin gave back the ~250 bp of tariff relief within three quarters. Wholesale accounts, themselves shrinking, refused full price increases, and customer allowances kept rising. BP adjusted margin fell from 10.7% to ~7%.
2. **The Famous review produced closures, not a sale.** The "external partner" review (announced Q3 FY26) concluded in 2027 with "accelerated fleet optimization": ~150 closures over three years, each with lease-exit and severance charges labelled "non-recurring" every quarter. No buyer would take ~$500M of lease obligations attached to a 1%-margin chain. The third Famous president in two years left in 2029.
3. **The athletic brands did not come back to the mall.** Nike's turnaround prioritized its own DTC and a short list of athletic specialists. Famous' athletic comps stayed negative, traffic kept falling, and promotions kept gross margin below 40%. Famous operating income hovered between -$10M and +$10M for four years.
4. **Cash flow stalled and the dividend went.** Ex-refund FCF stayed at $15-30M. The board kept the $0.28 dividend until 2028, then cut it to defend borrowing-base availability. As the stock sat at $4-6, SBC was paid in 1.5M+ shares a year, with no money left for buybacks. The share count rose from 34.5M to ~41M.
5. **Stuart Weitzman never broke even.** The $12.8M trademark and ~$11M of goodwill were impaired in FY28, adding to the $415.7M / $106.2M impairment history.
6. **2030 refinancing.** The ABL was extended in 2030 on tighter terms and a lower advance rate on a shrunken inventory base. Lease liabilities were still ~$500M.
7. **Endpoint.** FY31 adjusted EBIT was ~$35-45M (1.4% margin) and net debt ~$180M. The market would pay 6-7x EBIT for no growth, giving equity of ~$80M ÷ 41M shares ≈ **$2/share**.

**Why the bull missed it:**
- It treated a **record-low valuation as a margin of safety** when it was pricing a structural decline.
- It took **FY26 BP margins at face value** when they were a tariff-policy artifact.
- It assumed that **"the long-run median margin of ~4%"** still applied, after the business that generated those margins (Famous at 5-8%) had permanently lost its athletic allocation.

---

## 5. Bull math audit

| # | Bull assumption | Problem | Correction |
|---|---|---|---|
| 1 | **P0 $8.86 → 5x = $44.30** | Today's IBKR close-tick is $8.90, so 5x = **$44.50**, which is the all-time intraday high ($44.51). The stock has never *closed* above $43.97 (yfinance). | Use $44.50 / $89.00. |
| 2 | **Base operating margin 4.0% by FY31** ("long-run ~4% median", GAAP FY2012-25) | That median was produced when Famous earned 5-8% (7.7% in FY23). Famous is now 0.9% GAAP / 1.2% adjusted TTM, and Q3 adjusted earnings were -53%. Reaching 4% on $2.99B requires EBIT of **$119.6M, nearly 2x TTM adjusted ($62.8M) and ~2.8x TTM ex-refund GAAP ($42.7M)**, while the FY26 exit rate is ~zero (Q4 adjusted EPS guide -$0.05 to +$0.06). Even sell-side FY27 consensus ($1.99, already down from $2.27 ninety days earlier; yfinance eps_trend, bull-cited, n = 2 analysts) implies only ~$103M EBIT (3.6%). The basis (GAAP vs adjusted) is unspecified; recurring special charges run ~$6-9M a year. | **3.25%** on a GAAP-equivalent basis. Build-up: Famous 2.0% on ~$1.28B ($26M); BP 9.0% on ~$1.69B ($152M, giving back about half the tariff relief); corporate -$78M; recurring specials -$6M → **~$94M**. |
| 3 | **Base revenue $2,990M (+1%/yr)** | TTM organic growth ex-SW ≈ +0.2%. Famous is shrinking (fleet -3% YoY, comps -3.7% 9M, ~50 closures in FY26). | **$2,900M** (+0.4%/yr): Famous -2.5%/yr, BP +3%/yr. |
| 4 | **Base exit multiple 6.5x EV(ex-lease)/EBIT; Bull 8.0x** | My recomputation of CAL's EV(ex-lease)/TTM GAAP EBIT at each quarter-end from Jul-2022 to May-2025 (normal-earnings quarters) gives **4.6x-7.5x, median ≈6.0x**. Inputs: yfinance quarter-end closes × XBRL diluted WASO + XBRL revolver - cash ÷ XBRL TTM operating income. **The 2024 peak quarter-ends printed 7.5x (May-2024) and 7.2x (Aug-2024).** 8.0x was reached only intra-quarter at the August-2024 spike. The bull case applies a **record multiple to record margins**, which double-counts the cycle. | Base **6.0x**; Bull **≤7.5x**. |
| 5 | **Base FCF $63-73M/yr; net debt down to $42M by FY31** | Clean FY25 FCF was $35.3M. TTM ex-refund is ~$29M, and 9M FY26 ex-refund OCF was $18.0M vs $40.5M. The base assumes FCF roughly doubles almost immediately. | FCF ramps $35 → $60M (cumulative ~$249M); dividends ~$50M; buybacks ~$60M just to offset issuance → **net debt ~$90M**. |
| 6 | **Base dilution: "+1.0M sh/yr SBC, $15M/yr buybacks at $11-19 (net ≈0)"** | Directionally fair, but cover shares rose **+1.8% in the last 12 months even with buybacks**. The 2026 plan reserve is expected to last only 1-2 years (1.4M new shares; ~9.9% overhang). At $9-12 the gross issuance is 1.1-1.5M shares a year. | Fully diluted ~36.0M at Y5 even with $12M/yr of buybacks. |
| 7 | **Bull case: revenue $3.35B, 7.0% margin, 8.0x, ~18% net share retirement, all by FY31** | This is a **quadruple record**. $3.35B is 13% above the all-time revenue high ($2,968M, FY22; XBRL). 7.0% ≈ the stimulus-era peak (7.4% FY21). 8.0x is above every quarter-end print. $300M of buybacks at rising prices requires FCF of 4-5x the current run-rate. A 5% probability for four correlated records is generous: the history of CAL itself shows **one** 5x touch, from the COVID low ($7.59 adjusted, 2020-06 start, cond_obs panel). That was a stimulus V-shape, not a structural recovery. | **P(bull) 3%**. At ≤7.5x the bull case is ~6.6x at Y5, and it touches 5x only late (FY30-31). |
| 8 | **Probability chain: anchor 7% × 1.5 for "trough valuation / convexity"** | The ×1.5 relies on the 2020 rebound, which was a macro event, not a CAL-specific one. **The bull never consulted the conditioned base rate, and that rate cuts against it in a specific way (see §8):** CAL-like drawdown cohorts do touch 5x more often (~21% observed), but **0 of the 4 apparel/footwear retailers in that cohort did**, and every footwear/apparel peer hit from a deep drawdown outside 2020 was a **growth** story (BOOT, CROX, SFIX). | See §8. |
| 9 | **SOTP: "Famous valued below zero" is the mispricing** | It ignores the majority of the **$625M lease liability** and ~$175M of annual rent attached to Famous stores. At a ~1% margin, a store chain's equity can be worth less than zero. | Treat the SOTP as a bear-protective floor argument only, worth ~1.5-2x at best and not a path to 5x. |
| 10 | **"EV/TTM adj. EBIT 8.5x" presented as cheap** | 8.5x on depressed EBIT is **above** CAL's own normal-period median (~6.0x). On a lease-inclusive basis (EV/EBITDAR 3.8x; lease-adjusted leverage 2.8x) it is ordinary for a declining store chain. | — |

**Corrected bridge** (script: `/tmp/claude-0/s/834364320345/scratchpad/CAL/bear_bridge.py`; output `bear_bridge_out.json`). Starting net debt is $229.7M (2026-10-31, a seasonal high comparable with the Dec-2031 date); starting fully diluted shares are 35.44M.

| Scenario | Prob. | Rev FY31 ($M) | EBIT margin | EBIT ($M) | Exit EV/EBIT | Net debt ($M) | FD shares (M) | Price | **x P0** |
|---|---|---|---|---|---|---|---|---|---|
| Bear | 0.40 | 2,650 | 1.5% | 40 | 6.5x | ~160 (dividend cut after 2 yrs) | 42.4 | ~$2.3 | **~0.26x** |
| **Base (corrected)** | **0.57** | **2,900** | **3.25%** | **94** | **6.0x** | **90** | **36.0** | **$13.21** | **1.48x** |
| Base sensitivity: bull margin and revenue at 6.0x | — | 2,990 | 4.0% | 120 | 6.0x | 90 | 36.0 | $17.43 | 1.96x |
| Bull (bull's operating inputs, multiple capped at 7.5x) | 0.03 | 3,350 | 7.0% | 235 | 7.5x | 77 | 28.4 | $59.12 | 6.64x |

- **Corrected Base-case Year-5 multiple: 1.48x P0** (bull: 2.36x). Cumulative dividends add ~$1.40/share, or ~1.65x on a total-return basis.
- **Probability-weighted Y5:** 0.40×0.26 + 0.57×1.48 + 0.03×6.64 ≈ **1.15x**. That is at the low end of the base-rate median terminal multiple (1.1-1.8x).
- **What 5x actually requires.** At $44.50 with 35.4M shares, $100M of net debt and a 7.5x multiple, the market cap of $1.58B needs **EBIT ≈ $223M (7.7% margin on $2.9B)**. At 8.0x it needs ≈$209M.
- **Compared with history.** That is above every fiscal year in the XBRL series: FY22 $214.3M was the high, and the peak trailing-twelve-month figure was $259.8M in Jul-2022, in the stimulus boom.
- **10x requires $350-410M of EBIT (12-14% margin).** Caleres has never come close.

---

## 6. Verdict: **KILL**

**Justification:**
- **The mandate bar is P5_touch > 50%. My estimate is 2.5%,** a miss by a factor of 20. The bull's own 4% also fails by more than 10x.
- **The corrected base case is ~1.5x in five years.** Even the bull's own base (2.36x) is a value-stock outcome, not a 5-10x one.
- **There is no identifiable mechanism for 5x.** Every path needs an all-time-high margin, an all-time-high multiple, and record revenue, all at once.
- **Near-term evidence points the other way:**
  - Guidance was cut two weeks after being reaffirmed.
  - The Q4 adjusted-EPS guide is about zero.
  - Famous adjusted EBIT fell 53% in Q3.
  - Vietnam, ~63% of directly sourced dollars, is named in a 2027 Section 301 proposal.
  - The top supplier, Nike, is down 48% over 52 weeks.
- **Why not Watchlist Only?** A watchlist slot implies a plausible trigger that could move P5_touch into double digits. None exists:
  - The Famous review was not framed as a sale on the call (bull's transcript reading).
  - A separation would have to carry the leases.
  - A take-private at ≥$44.50 would mean a ~5x premium to today's market.
- **What CAL could be.** A deep-value 1.5-2x trade for a different mandate, with BP-SOTP support and no equity-raise risk. **For a 5-10x program it is a Kill.**

---

## 7. Three falsifiable kill criteria (next 2-4 quarters)

These are written so that the *bull's own recovery thesis* (the base case at ~2x, and a fortiori any 5x path) is proven dead if they trigger.

1. **Famous Footwear is not bottoming.** Kill if Famous comparable sales are **≤ -2.0% in both Q4 FY26 (reported ~Mar-2027) and Q1 FY27 (~Jun-2027)**, **or** Famous FY26 adjusted operating earnings come in **below $15.0M** (9M FY26 was $14.5M, so this means Q4 FY26 ≤ ~$0.5M). Source: 8-K Ex-99.1 Schedule 5.
2. **Brand Portfolio's tariff-driven margin reverses.** Kill if BP adjusted gross margin is **< 45.0% in Q1 or Q2 FY27** (vs 47.4% in Q3 FY26 and 42.3% adjusted in Q3 FY25), **or** BP adjusted operating margin for H1 FY27 is **< 8.5%**, **or** USTR finalizes a Section 301 rate of **≥ 20% on Vietnam** with no offsetting price increase announced by the company within one quarter.
3. **No organic deleveraging or cash conversion.** Kill if ABL borrowings at Q3 FY27 (2027-10-30) are **≥ $266.4M** (zero deleveraging over 12 months without a refund), **or** FY26 FCF (OCF - capex - capitalized software) excluding the $57.4M refund is **< $15M**, **or** the initial FY27 adjusted-EPS guide (~Mar-2027) has a midpoint **< $1.50** (vs consensus $1.99). Each one means the base case's FCF ramp ($35M → $60M) and margin path (3.25%+) are unreachable.

(Supplementary tripwire: cover share count up **> 2.5% YoY** at Q3 FY27 confirms the SBC-at-low-prices dilution leak.)

---

## 8. Adjusted probabilities

### Evidence I computed for the anchor (not in the bull dossier)

I used the project's own calibration panel (`05_calibration/cond_obs.pkl` and `px_monthly.pkl`; Yahoo monthly adjusted closes; 32 rolling start dates 2013-12 to 2021-09; surviving listed names only). I matched CAL's features at P0: cap ~$307M, **-78% vs 36-month high monthly close ($40.41)**, price $5-15, trailing 12-month volatility **38%**. Script: `/tmp/claude-0/s/834364320345/scratchpad/CAL/null_cal.py`.

| Cohort | n obs / unique | P(touch ≥5x, 60m) | P(≥10x) | P(term ≥5x) | Survivorship-null-adjusted P5 |
|---|---|---|---|---|---|
| All starts, cap $300M-1B | 15,991 / 1,268 | 9.0% | 2.3% | 4.6% | — |
| Cap $300M-1B & dd 60-80% & $5-15 & vol 27-53% (**CAL-like**) | 205 / 103 | **21.0%** | 6.3% | 8.3% | **14.9-20.4%** (GBM null with the same selection rule; selection inflation 1.03-1.41x) |
| Same, excluding 2020 crash starts | 184 | 20.7% | 6.5% | 8.7% | — |
| **Apparel/footwear retail tickers inside the CAL-like cohort** (ANF, BKE, FOSL, LE) | — | **0 hits** | — | — | — |
| 32 surviving apparel/footwear peers, all starts | 706 / 32 | 6.9% | 2.5% | 4.5% | — |
| Same peers, drawdown >50%, excluding 2020 starts | 78 | 14.1%, **all hits from BOOT, CROX, SFIX (growth stories)** | — | — | — |
| CAL's own history | 31 starts | Hit only from the 2020-06 COVID low (5.32x), on adjusted prices | — | — | — |

**How to read it.**
- **What the cohort does show.** Deep-drawdown, low-priced small caps touch 5x more often than the unconditional base rate. That is the honest counterpoint to my bear case, and I include it.
- **What the hits actually were.** Biotech, semis, solar, coal, growth consumer (ELF, FRPT) and one levered retail turnaround (UPBD). **No specialty footwear or apparel retailer in that cohort produced a hit.** CAL has ~0% organic growth and 38% volatility.
- **Survivorship bias remains.** The panel excludes failed retailers, so the bias is still upward.

### P5_touch (definition: ≥ $44.50 at any time 2026-12-09 → 2031-12-09, or a deal at ≥ $44.50)

| Step | Factor | Running | Evidence |
|---|---|---|---|
| Anchor | — | **6.0%** | base_rates.json, typical $150M-$5B touch5 (2.8-7.9%) |
| Drawdown / low-price cohort | ×2.75 | 16.5% | CAL-like cohort 21.0% observed, 14.9-20.4% after the survivorship null (table above) |
| Business type: no-growth specialty footwear retail / wholesale | ×0.30 | 5.0% | 0/4 apparel retailers in the cohort hit; peer deep-drawdown hits ex-2020 were all growth stories; CAL TTM organic revenue growth ≈ +0.2% |
| Target = all-time high, set at ~3x today's adjusted EBIT | ×0.60 | 3.0% | 5x needs EBIT ≈ $209-223M vs TTM adjusted $62.8M, above any fiscal-year EBIT on record (FY22 $214.3M) |
| Negative momentum / tariff and supplier shock | ×0.80 | 2.4% | Guide cut 2026-12-03 after reaffirmation 2026-11-19; Q4 adjusted EPS -$0.05 to +$0.06; Famous Q3 adjusted -53%; Section 301 proposal (Vietnam up to 35%, secondary sources); Nike -48% over 52 weeks |
| Clean capital structure (no ATM/converts/warrants; ABL to 2030; $329M availability) | ×1.05 | **2.5%** | 10-Q Note 11; EDGAR filing list |
| **Scenario cross-check** | | | P(bull) 3% × P(touch \| bull) ~70% = 2.1%, plus non-fundamental tails (a deal at ≥5x today's price is not credible; macro or squeeze spike ~0.3%) ≈ **2.4%** ✓ |

**P5_touch = 2.5%** (bull: 4%).

### P5_terminal (price on 2031-12-09 ≥ 5x, dividends reinvested)

| Step | Factor | Running | Evidence |
|---|---|---|---|
| Anchor | — | 3.0% | base_rates terminal5 0.9-5.9% |
| Drawdown cohort | ×2.0 | 6.0% | CAL-like cohort terminal5 8.3% vs 4.6% for the cap bucket (~1.8x) |
| Business type | ×0.30 | 1.8% | as above |
| Record-EBIT requirement | ×0.60 | 1.08% | as above |
| Momentum / tariffs | ×0.80 | 0.86% | as above |
| Dividend reinvestment lowers the price hurdle (~3.2% yield ≈ +15% over 5 years) | ×1.15 | **≈1.0%** | IBKR dividend_yield 3.2% (2026-12-09) |
| **Scenario cross-check** | | | P(bull) 3% × P(still ≥5x incl. dividends at Dec-2031 \| bull) ~35% ≈ 1.05% ✓ ≤ P(bull) |

**P5_terminal = 1.0%** (bull: 2%).

### P10_touch (≥ $89.00)

| Step | Factor | Running | Evidence |
|---|---|---|---|
| Anchor | — | 1.5% | base_rates touch10 0.5-2.4% |
| Drawdown cohort | ×2.7 | 4.0% | CAL-like cohort 6.3% vs 2.3% for the cap bucket |
| Business type | ×0.30 | 1.2% | as above |
| $89 = 2.0x the all-time high; needs $350-410M EBIT (12-14% margin, never achieved); the bull's own bull case peaks at 6.6-7.1x | ×0.10 | 0.12% | §5 |
| Momentum / tariffs | ×0.80 | **0.1%** | as above |

**P10_touch = 0.1%** (bull: 0.2%).

**Consistency checks:**
- P10_touch (0.1%) ≤ P5_touch (2.5%) ✓.
- P5_touch (2.5%) ≥ P5_terminal (1.0%) ✓.
- P5_terminal (1.0%) ≤ P(bull) (3%) ✓.
- Only the bull scenario reaches 5x at Y5 ✓.

---

## Data gaps & UNVERIFIED items
1. **Section 301 rates.** The Vietnam (up to 35% / 20% alternative) and Cambodia (18%) proposals come from secondary sources (BDO, Flexport, STR, Feedstuffs); the primary Federal Register text was not retrieved. Current effective rates on CAL's sourcing after the 2026-07-24 Section 301 action are also UNVERIFIED.
2. **Lease split.** The Famous vs BP share of the $625.1M lease liability is not disclosed in what I read.
3. **PSU count.** Outstanding PSUs at 2026-10-31 use the upper bound of 845,712 (bull figure); vesting or forfeiture of the 2023 award is UNVERIFIED.
4. **Customer allowances.** The customer-allowance liability increase (+24%) could partly reflect timing of wholesale shipments. The causal "markdown support" reading is an inference.
5. **Historical multiples.** EV/EBIT history uses quarter-end closes × weighted diluted shares, with the revolver as the only debt (leases excluded). Pre-2022 quarters are unusable because a different debt tag was used, and were not computed.
6. **Peer data.** Shoe Station Group's Q3 2026 data is bull-cited (FashionUnited), not re-verified. Skechers' private-company data is unavailable.
7. **Calibration panel.** It is survivor-only, uses monthly closes on dividend-adjusted prices, and has overlapping windows. All three cohort rates are upper bounds.
8. **Insider Form 4s.** I did not open the September and November 2026 Form 4s, so their content is UNVERIFIED. Stage-1 reports no open-market buys in 6 months.

## Sources (all fetched 2026-12-09 unless noted)

**SEC EDGAR (CIK 0000014707):**
- XBRL companyfacts https://data.sec.gov/api/xbrl/companyfacts/CIK0000014707.json and submissions https://data.sec.gov/submissions/CIK0000014707.json. Tags used: Revenue, GrossProfit, OperatingIncomeLoss, NetIncomeLoss, RestructuringCharges, ShareBasedCompensation, NetCashProvidedByUsedInOperatingActivities, PaymentsToAcquirePropertyPlantAndEquipment, PaymentsForSoftware, PaymentsForRepurchaseOfCommonStock, AccountsReceivableNetCurrent, InventoryNet, InventoryLIFOReserve, AllowanceForDoubtfulAccountsReceivable, LinesOfCreditCurrent, CashAndCashEquivalentsAtCarryingValue, OperatingLeaseLiabilityCurrent/Noncurrent, OperatingLeaseCost, Depreciation, AmortizationOfIntangibleAssets, CapitalizedComputerSoftwareAmortization1, WeightedAverageNumberOfDilutedSharesOutstanding, dei:EntityCommonStockSharesOutstanding.
- 10-Q Q3 FY26, acc. 0000014707-26-000178 (filed 2026-12-08): https://www.sec.gov/Archives/edgar/data/14707/000001470726000178/cal-20261031x10q.htm. Notes used: Note 3 (SW), Note 4 (contract balances, credit losses), Note 6 (restructuring), Note 11 (ABL), Note 17 (IEEPA); segment tables; MD&A.
- 10-K FY25, acc. 0000014707-26-000053 (filed 2026-04-02): https://www.sec.gov/Archives/edgar/data/14707/000001470726000053/cal-20260131x10k.htm. Used for: sourcing table, backlog, supplier concentration, ABL covenant, contractual obligations, accumulated impairments, EY report and CAM, segment tables FY24/FY25.
- 8-K Ex-99.1 Q3 FY26, acc. 0000014707-26-000172 (2026-12-03): https://www.sec.gov/Archives/edgar/data/14707/000001470726000172/cal-ex99d1.htm. Schedules 4, 5 and 8, plus the outlook.
- 8-K Ex-99.1 Q4 FY25, acc. 0000014707-26-000039 (2026-03-19): https://www.sec.gov/Archives/edgar/data/14707/000001470726000039/cal-20260319xex99d1.htm. Schedule 5: Q4 FY25 adjusted operating loss -$11.6M; FY25 adjusted $43.0M; FY24 adjusted $157.0M; SW -$23.3M.
- DEF 14A, acc. 0001193125-26-158809 (2026-04-16). Used for the 2026 Plan reserve, burn rate, overhang, and the FY25 bad-debt commentary.
- 8-K Item 5.02 filings, accessions as listed: 0000014707-25-000020 (2025-04-04), 0000014707-25-000039 (2025-06-13), 0000014707-25-000065 (2025-09-15), 0000014707-26-000006 (2026-01-22), 0000014707-26-000062 (2026-05-20), 0001104659-26-130237 (2026-11-19).

**Market data:**
- IBKR `get_price_snapshot` conid 194318432, 2026-12-09 20:59:58 UTC: last $8.90, prior close $8.74, 52-week $8.61-$15.01, yield 3.2%.
- yfinance 1.8 (2026-12-09):
  - CAL daily history: all-time intraday high $44.51 and close high $43.97 on 2024-08-23.
  - CAL info: short interest 3.705M = 11.07% of float as of 2026-11-13; 2 analysts, mean target $15.50.
  - Peer info: DBI, GCO, SHOO, WWW, BOOT, NKE.
  - Quarter-end closes used for the historical EV/EBIT computation.
- Calibration: `/home/user/git_day_2/10x_research_run/05_calibration/base_rates.json`, `conditional_rates.json`, `survivorship_check.json`, `cond_obs.pkl`, `px_monthly.pkl`. My cohort and null-model computations are in `/tmp/claude-0/s/834364320345/scratchpad/CAL/null_cal.py` and `null_cal_out.json`.

**Web (accessed 2026-12-09):**
- Section 301 proposal: https://www.bdo.com/insights/tax/ustr-proposes-new-section-301-tariffs-on-imports-from-14-economies ; https://www.flexport.com/blog/ustr-proposes-section-301-tariffs-on-14-economies/ ; https://www.strtrade.com/trade-news-resources/str-trade-report/november/section-301-tariffs-of-15-to-40-percent-proposed-on-14-trading-partners ; https://www.feedstuffs.com/policy/ustr-proposes-new-section-301-tariffs-on-14-countries ; https://www.wiley.law/alert-USTR-Announces-Affirmative-Section-301-Determinations-and-Proposes-New-Tariffs-on-14-Trading-Partners-to-Address-Structural-Excess-Capacity
- Caleres context: https://www.foxbusiness.com/retail/famous-footwear-parent-close-50-stores-year-end-sneaker-demand-slumps ; https://fashionunited.com/news/business/caleres-cuts-q3-profit-forecast-and-announces-famous-footwear-leadership-shift/2026112075872 ; https://finviz.com/news/429862/caleres-lands-in-line-but-a-guidance-cut-and-famous-footwears-slide-overshadow-brand-portfolio-margin-gains
- Bull-cited and not re-verified: Shoe Station Group Q3 2026 (FashionUnited 2026-11-25); Q3 FY26 call transcript (Motley Fool via Webull, 2026-12-03).
