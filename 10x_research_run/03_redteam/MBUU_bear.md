# MBUU (Malibu Boats, Inc.): Stage-3 Short-Seller Red-Team

**Bottom line.** The bull dossier already concedes "NO" on 5-10x (P5_touch 4%). This red-team finds the bull is still too generous in four places:
- **The Base case.** Corrected Y5 multiple is **1.70x P0**, not 2.64x.
- **The share count.** The bull's 16% buyback shrink is contradicted by zero Q1T buybacks, a newly effective **$300M shelf with ATM language**, and an $84.2M earnout the company may settle in shares.
- **The "share gain" narrative.** MasterCraft's wake segment grew sales **+40.5%** in the same quarter Malibu's fell **-9.1%**.
- **The calibration anchors.** The bull leans on the GFC trough and the COVID boom.

| Field | Value |
|---|---|
| **P0** | **$20.66**: IBKR `get_price_snapshot` conid 143541502 (SMART), `last` = 20.66, ts 1796849991 = **2026-12-09 20:59:51 UTC**, status REALTIME, bid/ask 20.12/22.00 (wide, at the close). yfinance cross-check `currentPrice` $20.64 (2026-12-09). The bull used $20.19 at 18:56 UTC, so all of its multiples are overstated by 2.3%. |
| 5x / 10x price | **$103.30** / **$206.60**. All-time high is $93.00 intraday (Mar-2021); max monthly close $83.66 (Jul-2021) (yfinance monthly, unadjusted, fetched 2026-12-09). |
| 52-week range (IBKR) | $18.41 to $34.97; 52-week-ago open $29.24; 13-week high $26.45 |
| FD equity value at 5x / 10x | $2.13B / $4.25B on 20.59M FD shares. The COVID-peak cap was ~$1.95B (21.01M FY21 diluted WASO x $93). |
| Verdict | **KILL** (for the 5-10x mandate) |
| Adjusted P5_touch / P5_terminal / P10_touch | **0.027 / 0.009 / 0.002** |
| Corrected Base Y5 multiple of P0 | **1.70x** (bull: 2.64x at its P0; 2.58x at the correct P0) |

---

## 1. Accounting & Quality of Earnings

All numbers below are pulled by me from SEC XBRL companyfacts (CIK 1590976, fetched 2026-12-09), the Q1T 10-Q (acc. 0001590976-26-000078, period 2026-09-30), the FY26 10-K (acc. 0001590976-26-000037), and the 8-K Ex-99.1 releases (acc. 0001590976-26-000075 Q1T; -26-000042 FY26; -25-000076 FY25; -23-000064 FY23).

### 1a. The "operating-income recovery" is mostly a one-off credit

- Q1T GAAP operating income was $13.15M (XBRL `OperatingIncomeLoss`, 3M to 2026-09-30) and pre-tax income was $8.315M (10-Q).
- Both include a **$15.0M reduction of G&A** from Starr insurance proceeds received in July 2023 that are "no longer subject to a reservation of rights" (Ex-99.1 Q1T, footnote 3 to the adj. EBITDA reconciliation). The cash-flow statement shows it as "Other items, net" of **-$14.2M**, so it is non-cash.
- **Ex-credit, Q1T pre-tax income was -$6.7M.** Reported GAAP EPS of $0.30 is an artifact.
- Stage-1's headline ("operating income recovered from -$3.5M to +$13.2M") is therefore invalid as evidence of an operating turn.

### 1b. Adjusted EBITDA vs GAAP: a persistent, widening gap

| Period | GAAP EBITDA (NI + tax + interest + D&A) | Adj. EBITDA | Gap | Main add-backs | Source |
|---|---|---|---|---|---|
| FY24 (Jun-24) | -$23.0M | $82.2M (9.9%) | $105.2M | $88.4M impairment (Maverick Boat Group: goodwill $49.2M + trade names $39.2M); $8.7M ERP abandonment; prof. fees $3.1M; SBC $4.9M | Ex-99.1 FY25 (acc. -25-000076) |
| FY25 (Jun-25) | $60.7M | $74.8M (9.3%) | $14.0M (+23%) | Tommy's settlement $3.5M; "non-recurring" prof. fees $5.0M; SBC $5.9M | same |
| FY26 (Jun-26) | $50.0M | $73.9M (8.1%) | **$24.0M (+48%)** | Saxdor integration $14.8M; step-up inventory $3.1M; prof. fees $4.0M; SBC $5.6M; earnout -$2.4M; TRA -$1.0M | Ex-99.1 FY26 (acc. -26-000042) |
| TTM to Sep-26 | $64.1M; **$49.1M ex the $15.0M credit** (op. inc. $17.09M + dep. $33.22M + amort. $13.80M, XBRL) | $76.5M (7.9%) | **$27.4M (+56%)** vs ex-credit GAAP | as above, plus Q1T integration $2.8M | XBRL; Ex-99.1s |

- **"Professional fees" are not non-recurring.** They are added back every year: $3.1M FY24, $5.0M FY25, $4.0M FY26 (Batchelder/insurer litigation, Tommy's Boats, Borisch). Litigation is a running cost of this business, so adj. EBITDA overstates recurring cash earnings by ~$4-5M/yr.
- **SBC** ($5.4M TTM, 0.55% of sales, XBRL `ShareBasedCompensation`) is small but is also added back.
- **Valuation on clean numbers.** Core EV/TTM adj. EBITDA is 7.3x. EV/TTM GAAP EBITDA ex-credit is **11.4x** core and **12.8x** including the TRA and earnout. The stock is not optically cheap on GAAP numbers.

### 1c. Working capital: inventory build, finished goods and payables stretch

| Metric | Sep-26 | Sep-25 | Change | Comment |
|---|---|---|---|---|
| AR (XBRL `AccountsReceivableNetCurrent`) | $48.1M | $34.5M | **+39.2%** vs revenue +29.9% | DSO 17.3 days vs 16.2 (Jun-26: 10.3 vs 10.2). Mild, Saxdor-driven, and low-risk under floor-plan terms. **Not a red flag.** |
| Inventory (`InventoryNet`) | $212.4M | $145.0M | **+46.4%** | DIO 90.1 days vs 79.3 (on quarterly COGS). Saxdor added the step. |
| Finished goods (`InventoryFinishedGoodsNetOfReserves`) | **$44.7M** | $18.8M | **+138%** | FG was $6.8M at Jun-22 and had already tripled to $21.1M by Dec-24, *before* Saxdor and while quarterly sales fell from $339M to $200M. Built-but-unshipped boats are rising structurally. |
| Accounts payable | $69.7M | $39.3M | **+77%** | DPO 29.6 vs 21.5 days. Q1T OCF was helped by a **+$23.1M payables swing** and still came in at **-$31.1M**. |
| Customer deposits (`ContractWithCustomerLiabilityCurrent`) | $40.8M | $4.2M | Saxdor | **-17% QoQ** (Jun-26: $49.4M). This is Saxdor's order-book proxy and it is shrinking. Management did not discuss Saxdor deposits or the order book on the Q1T call (Motley Fool transcript, 2026-11-05). |

### 1d. Capitalized costs, impairments and M&A track record

- **Capitalized costs.** The ERP project abandoned in FY24 wrote off **$8.7M** of capitalized software/construction-in-process. Capitalization judgment has already failed once.
- **Prior acquisition already impaired.** Maverick Boat Group (Saltwater Fishing) took an **$88.4M impairment** in FY24. Goodwill in Saltwater is still shown "net of accumulated impairment losses of $49.2M" (10-Q Note 8).
- **Saxdor price and earnout.** Purchase price **$203.9M**: ~$129.6M cash (derived), 1,523,794 shares at $27.37 ($41.7M), and an earnout initially fair-valued at $32.6M. **Maximum total consideration is ~$255.5M** (10-Q Note 4).
- **What Saxdor earns.** Q1T segment adj. EBITDA was $4.1M on $51.1M of sales (8.0%) (10-Q Note 18). Even a generous ~$16-18M annualized EBITDA (UNVERIFIED annualization; seasonality unknown) means MBUU paid **~11-16x segment EBITDA** for an 8%-margin business. Its own stock trades at 7.3x adj. EBITDA, so the money would have done more buying back MBUU's own shares at that multiple.
- **Saxdor holds a large share of the balance sheet:** 26.6% of total assets (10-Q Item 4).
- **Intangible-heavy balance sheet.** Goodwill $78.6M + other intangibles $290.5M = **$369.1M, 69% of total equity** ($535.8M).
  - Tangible equity is **$166.7M**, or **$118.6M ex the $48.0M deferred tax asset**.
  - That is **$5.76 per FD share** (XBRL, 2026-09-30).

### 1e. Controls, auditor, governance and related parties

- **Controls.** Saxdor was **excluded from the FY26 ICFR assessment** (28.0% of total assets; 10-K Item 9A and KPMG report). It is still being integrated (10-Q Item 4). Disclosure controls were concluded effective. No material weakness and no going-concern language.
- **Auditor.** KPMG LLP, auditor **since 2015** (10-K). No auditor change. Critical audit matters: warranty-liability assumptions for certain brands, and the Saxdor earnout/acquisition valuation.
- **Credibility.** The 8-K of 2026-11-27 (acc. 0001590976-26-000081) discloses an agreement in principle with the SEC (**$300K penalty + cease-and-desist**). The issues were:
  - alleged *negligent misstatements in MD&A regarding channel inventory levels* in Q3-Q4 FY23 and Q1 FY24;
  - non-disclosure of the deteriorating Tommy's Boats relationship.

  The FY23 Q4 release (acc. -23-000064) said the company had "reached normalized channel inventories faster than anticipated". **Management's channel-inventory commentary, the very variable the bull's recovery thesis rests on ("matching retail to wholesale"), has a regulatory finding against it.**
- **Related parties** are immaterial: $409K of director retainers to two original shareholders (10-K Note 19).
- **Board vote.** Director M. Lanigan was re-elected with **3,159,591 votes withheld** (~20% of votes cast; 8-K 2026-11-04). He **sold 20,000 shares at $20.46 on 2026-12-03** (yfinance `insider_transactions`, Form 4 feed). There were no open-market insider purchases in the last 6 months; the recent "acquisitions" are all grants.

### 1f. Off-balance-sheet: dealer floor-plan repurchase obligations

- **$351.6M** of dealer floor-plan inventory is subject to MBUU repurchase obligations (10-Q Note 17, 2026-09-30). That is **83% of FD market cap**, with **zero reserve**.
- The largest dealer group, **OneWater Marine (22.3% of FY26 sales**; 42.0% of Saltwater Fishing), has a $147M market cap against $869M of total debt (yfinance `info`, 2026-12-09).
- OneWater reported adjusted net leverage of **3.8x**. Its Q4 FY26 revenue fell **-7.4%** and same-store sales **-3.8%** (OneWater FY26 8-K Ex-99.1 via web search, 2026-12-09).

**Accounting verdict.** There is no evidence of revenue-recognition fraud. DSO is clean and the auditor is stable. But the earnings *quality* is poor:
- the GAAP turn is a one-off credit;
- adj. EBITDA runs 48-56% above GAAP EBITDA, with "non-recurring" items that recur;
- finished goods and payables are swelling;
- the newest acquisition is outside ICFR and was bought at roughly 2x MBUU's own multiple;
- management's channel-inventory statements carry an SEC negligence finding.

---

## 2. Dilution & Capital-Structure Traps

### 2a. NEW: a $300M universal shelf with at-the-market language (omitted by the bull)

- **S-3 filed 2026-08-28** (acc. 0001193125-26-372426; Reg. No. 333-298613), declared **effective 2026-09-08** (EDGAR "EFFECT"). Base prospectus **424B3 filed 2026-09-10** (acc. 0001193125-26-386803).
- It registers **$300,000,000** of Class A common, preferred stock, debt securities, warrants, rights and units. The prospectus states: *"We may engage in at-the-market offerings into an existing trading market in accordance with rule 415(a)(4)."*
- **$300M is ~71% of FD market cap at P0**, or capacity for **~14.5M new shares (70% of the FD count)** at $20.66.
- No 424B5 takedown has been filed yet (EDGAR submissions, through 2026-12-09).
- It also registers resale of **191,630** Class A shares by selling stockholders (incl. 37,636 via LLC-unit exchange). That amount is immaterial.
- **Why it matters.** A company claiming "$213.5M liquidity" (Ex-99.1 Q1T) and a $70M buyback put a primary shelf equal to ~3/4 of its market cap in place *in the same month it withdrew its FY27 guide*. That is optionality to issue, not to shrink. The bull's model assumes "no equity raises".

### 2b. Saxdor earnout: share-settleable at the company's option

- **Maximum €71.3M / $84.2M**, payable in CY2027, 2028 and 2029 on CY2026-28 targets. Settlement is **"in cash, shares of Class A Common Stock, or a combination of both at the Company's sole discretion"** (10-Q Note 16).
- **The first set of conditions has already been met** (10-Q Note 16). Diluted EPS already includes **170,436 contingently issuable shares**.
- Fair value is $29.27M (Level 3; 18.5% discount rate). It rose by +$1.25M in Q1T, so the liability is drifting toward the maximum.
- **Share-settlement math at P0:**
  - FV-equivalent: **1.42M shares (+6.9%)**;
  - at the maximum: **4.08M shares (+19.8%)**;
  - at $15: **5.61M shares (+27%)**.
- **Trap.** In the bull case the earnout pays out at the maximum, consuming ~$84M of FCF (about a year of bull-case FCF). In the bear case MBUU is cash-constrained and settles in cheap shares. Either way, holders pay.

### 2c. Saxdor consideration shares: Rule 144 overhang

- 1,523,794 Class A shares were issued to Saxdor sellers on 2026-03-02 (8-K items 2.01/3.02, acc. 0001590976-26-000010). They are 7.8% of Class A and sit **~25% under water** ($27.37 issue price vs $20.66).
- As unregistered shares of a reporting company they became eligible for Rule 144 resale after six months (~Sep-2026). Any contractual lock-up is UNVERIFIED (not found in the 10-Q).

### 2d. Debt and covenants

- **Face debt $173.75M** (10-Q Note 11, 2026-09-30):
  - Term Loan A $98.75M, amortizing $1.25M per quarter;
  - revolver $75.0M drawn on a $250M facility at a 5.35% weighted rate.
- **Both mature 2031-07-10, inside the 5-year window** (credit agreement 8-K 2026-07-13, acc. 0001590976-26-000029). A refinancing in 2030-31 is part of every scenario.
- **Covenants:** a minimum EBITDA-to-interest ratio and a maximum total-debt-to-EBITDA ratio. The levels are not disclosed in the 10-Q or 8-K (**UNVERIFIED**). MBUU was in compliance at 2026-09-30.
- **Restricted payments (buybacks and distributions)** are permitted only if pro-forma **consolidated leverage ≤ 2.75x and liquidity ≥ $15M** (10-Q Note 11).
  - Gross debt/TTM adj. EBITDA is **2.27x** today ($173.75M / $76.5M).
  - **A 25% EBITDA decline takes it to ~3.0x and shuts off buybacks.**
- The accordion adds $100M, plus more while leverage stays ≤ 2.50x.

### 2e. Other debt-like claims

- **Tax receivable agreement:** $38.7M, undiscounted (10-Q). It accelerates to a lump sum on change of control, which taxes any takeover.
- **Operating leases:** ~$10.5M (per bull; not re-verified).
- **Floor-plan repurchase obligations:** $351.6M contingent (see 1f).
- **None:** no converts, warrants, preferreds or royalty financings outstanding (10-Q Notes 11/15; EDGAR filing list).

### 2f. Re-derived fully diluted share count

| Component | Shares | Source |
|---|---|---|
| Class A outstanding | 19,653,313 | 10-Q cover, as of 2026-11-02 |
| Non-controlling LLC units (1:1 exchangeable) | 270,419 | 10-Q NCI table, 2026-09-30 |
| Vested participating director RSUs | 294,319 (weighted average; point-in-time UNVERIFIED) | 10-Q Note 16 |
| Unvested RSUs + RSAs (reported count) | 371,900 | 10-Q Note 15 (roll-forward: 417,609 - 17,338 vested - 29,843 forfeited + 1,472 granted) |
| **FD ex-earnout** | **20,589,951** | derived |
| + Earnout share-settled at FV ($29.27M / $20.66) | 1,416,651 → **22.01M** | derived |
| + Earnout share-settled at maximum ($84.2M / $20.66) | 4,075,508 → **24.67M (+19.8%)** | derived |
| Shelf capacity at P0 (not counted) | up to ~14.5M | derived |

- **FD market cap** is $425.4M.
- **Core EV** is $558.8M (FD cap + $173.75M debt - $40.34M cash). **EV including TRA and earnout FV** is $626.7M.
- **Buyback reality:** **zero shares repurchased in Q1T** against a $70M authorization while the stock sat at 52-week lows (10-Q Part II Item 2: "Total — $ — — $70,000"). The CFO said the company "will still continue to be opportunistic" and will also focus on working capital and paying down debt (Q1T call, Motley Fool transcript, 2026-11-05).
- MBUU did retire 1.24M shares in FY26 (per the bull, 10-K Item 5). But the 3-year diluted share CAGR is only **-1.2%/yr** (Stage-1 `share_cagr`, XBRL) *including* those purchases and the 1.52M Saxdor issuance.

---

## 3. Competitive & Margin-Compression Risk

### 3a. The core wake franchise is losing to MasterCraft right now

This is the single most damaging fact the bull missed. It accepted management's "Malibu continued to gain share" (Ex-99.1 Q1T) without checking the competitor's numbers.

| Quarter ended | MBUU Malibu segment (wake/ski) | MCFT Performance & Wake |
|---|---|---|
| Net sales | **$71.5M, -9.1% YoY** (2026-09-30) | **$81.7M, +40.5% YoY** (2026-10-04) |
| Units | **505 vs 538 (-6.1%)** | **457 vs 377 (+21.2%)** |
| Net sales per unit | **-3.2%** (dealer incentives) | **+16.2% to $179K** |
| Segment adj. EBITDA | **$5.8M vs $10.9M (-46%); margin 8.2% vs 13.9%** | Legacy adj. EBITDA growth "nearly 140%" |
| Guidance | FY27 guide **superseded/withdrawn**; H2-CY26 adj. EBITDA guide $27.3-29.3M (~5.7% margin) | Transition-period guide **raised**: sales $293-297M, adj. EBITDA $32-34M |
| Source | MBUU 10-Q Note 18 and MD&A | MCFT 8-K Ex-99.1, 2026-11-10 (acc. 0001193125-26-454450) |

- In dollar terms, **MasterCraft's wake segment now out-sells Malibu's.** MasterCraft is pushing price up (+16% per unit) while Malibu is cutting net price through incentives.
- The CEO said "We continue to gain share across our portfolio, including at Malibu" but gave **no figures** (Q1T call transcript). Wholesale is not retail, and MCFT may be restocking a channel it cleaned earlier. Even so, the burden of proof is now on MBUU.
- **The wake category is the weakest in the market.** SSI powerboat registrations were **-11% in Jul-Sep 2026**, with "ski-wake, in particular, more pressured than the broader market" (CEO, Q1T transcript). Management expects a "mid to high single digit decline" over the transition period (CFO).
- **Wake-specific regulation is tightening.** Vermont's 2026 rules cut the lakes where wake boats are allowed from ~30 to **18** (of ~800), with a 500-ft shore offset, 20-ft depth and 50-acre minimum. Bills are pending in Wisconsin (SB 1024/1025), Connecticut (SB 313) and North Carolina (SB 587). Sources: WCAX 2026-05-21 and 2026-07-02, VTDigger 2026-05-31, docs.legis.wisconsin.gov, cga.ct.gov, via web search 2026-12-09. It is a slow-moving but one-directional headwind to the highest-margin category.

### 3b. Competitors and their resources (named with evidence)

1. **MasterCraft (MCFT).**
   - Wake leader resurging (above) and, since 2026-05-15, owner of Marine Products (Chaparral sterndrives vs Cobalt; Robalo outboards vs MBUU Saltwater) (MCFT Ex-99.1).
   - **Net cash $41.9M, zero debt; EV/EBITDA 13.6x** (yfinance, 2026-12-09). It has the currency and balance sheet to fight on price and dealers.
2. **Brunswick (BC).**
   - $5.72B revenue (~6x MBUU) (yfinance).
   - Its **Navan** brand was launched specifically against **Axopar, Saxdor and Ryck**. Brunswick says Navan is now "one of the top three brands in the exploration segment and the fastest-growing name in the Brunswick portfolio" (Brunswick press releases and Motor Boat & Yachting coverage, via web search 2026-12-09).
   - **Saxdor, the bull's growth leg, faces a better-capitalized, vertically integrated (Mercury engines) competitor.**
3. **Correct Craft (Nautique/Centurion/Supreme, private)** and **Tigé (private)** in wake; **Axopar (private, Finland)** in adventure boats. They pay MBUU Surf Gate royalties (10-K), but royalty income does not protect volume. Share data for these private companies is UNVERIFIED.

### 3c. The dealers are consolidating and gaining bargaining power

- **Concentration is rising.** Top-10 dealers were **62.4% of FY26 net sales, up from 42.8% (FY25) and 40.4% (FY24)**. OneWater was 22.3%, and 42.0% of Saltwater Fishing (10-K Item 1 and Note 1).
- **Saltwater Fishing's top-10 dealers are 80.8%** of segment sales.
- **MarineMax**, which MBUU expects to exceed 10% of Saxdor's FY27 sales (10-K), agreed on 2026-08-10 to be **taken private by Blackstone-backed Safe Harbor Marinas at $53.00/share (~$1.5B EV)**. Secondary sources report the deal has since closed (Business Observer FL 2026-08-10, finviz/GlobeNewswire, via web search 2026-12-09). A PE-owned mega-dealer is a tougher counterparty on terms, floor-plan support and brand allocation.
- **OneWater** guided FY27 on the assumption of **flat industry units**, with adj. EBITDA of $80-95M and adj. net leverage of 3.8x. One source puts liquidity at ~$58.5M (UNVERIFIED secondary). A stressed 22% customer can force inventory down MBUU's throat in reverse, via repurchase obligations, or simply order less.
- **The downside is precedent, not hypothesis.** The **Tommy's Boats** rupture (2024) cost a $3.5M settlement, litigation and an SEC finding.

### 3d. Peak-cycle margins were a pull-forward artifact

- FY21-23 adj. EBITDA margins of 20.3-20.5% (FY22 $246.5M, FY23 $284.0M, verified in Ex-99.1 FY23) came during the COVID demand surge and the dealer restock. Revenue then fell **-40%**, from $1,388M (FY23) to $829M (FY24) (XBRL).
- The **three full years since are 9.9%, 9.3% and 8.1%**. TTM is 7.9%, Q1T 5.7%, and the H2-CY26 guide implies **~5.7%** ($28.3M / $495M midpoints). Margins are still **falling**, not recovering.
- **Mix is structurally worse than at the peak.** In Q1T the wake segment (historical margin engine) was only 28% of sales, at 8.2%. Saltwater ran 5.7%, Cobalt 8.7% and Saxdor 8.0% (target 10-11%, per the CFO), plus ~$4.9M per quarter (~$20M/yr) of unallocated corporate cost inside adj. EBITDA. Segment adj. EBITDA summed to $19.2M against consolidated adj. EBITDA of $14.3M in Q1T (10-Q Note 18; Ex-99.1). Getting back to 17.5-20% blended needs every segment at or above its own historical best.
- **Promotions** are expected to "remain elevated relative to historical levels" (CEO, Q1T transcript).

### 3e. Valuation evidence

- **MBUU's own history: the market capitalizes peak margins at trough multiples.** EV/adj. EBITDA, re-verified by me with yfinance month-end closes x SEC diluted WASO + SEC debt - SEC cash:
  - **8.64x** Jun-21 (early boom; FY21 EBITDA $190.1M per bull, not re-verified);
  - **4.63x** Jun-22 ($1,142M / $246.5M);
  - **3.98x** Jun-23 ($1,132M / $284.0M).
- The 5x bull needs ≥7-9x on record EBITDA.

---

## 4. Pre-Mortem (written December 2031)

*"MBUU closed 2031 at $5.10, -75% from the $20.66 reference price of 9-Dec-2026. Every ingredient was visible in the Q1T 10-Q."*

1. **March 2027: the reset that wasn't the bottom.** The first calendar-year outlook guided CY2027 sales to ~$1.05B and adj. EBITDA to ~$90M, below the superseded FY27 range ($101-109M) and well below the ~$1.12B street revenue figure cited by the bull (stockanalysis.com; UNVERIFIED by me). Management again said it was "intentional about our outlook". The stock fell to the mid-teens. The $70M buyback authorization expired on 2027-06-30 with almost nothing bought.

2. **2027-28: wake share loss became visible.** MasterCraft's next-gen X-Series and its combined Chaparral/Robalo dealer network kept taking floor space. Malibu-segment wholesale fell for eight straight quarters. Net price per unit kept sliding as incentives stayed "elevated". Segment margins never got back above 12%. Vermont-style lake restrictions spread through Wisconsin and Connecticut towns, keeping the category's retail base shrinking at the edges.

3. **2028: Saxdor disappointed and was written down.** Navan and Axopar fought on price in a European adventure-boat market that had already peaked. Customer deposits, the order-book proxy that had fallen 17% QoQ in Sep-2026, kept shrinking. The Fort Pierce ramp ran over budget. MBUU paid the first earnout tranche (first conditions met in 2026) half in shares at ~$14. Saxdor missed the later targets. In Q4-2028 MBUU impaired Saxdor's goodwill and trade name by ~$70M, its second large write-down of an acquisition in five years after the $88.4M Maverick impairment of FY24.

4. **2028-29: dealer stress hit the balance sheet.** A mild consumer recession and sticky boat-loan rates pushed industry retail units down again. OneWater (22% of MBUU sales, 3.8x levered in 2026) tripped its covenants and liquidated aged inventory. For the first time MBUU had to honor floor-plan repurchase obligations (part of the $351.6M) and book reserves. Adj. EBITDA fell to ~$50M, total debt/EBITDA exceeded 3x, the 2.75x restricted-payments test shut off buybacks, and lenders repriced the facility in an amendment.

5. **2029: dilution instead of buybacks.** With the 2031 maturity approaching and the revolver drawn, MBUU used the $300M shelf (registered in Aug-2026, with ATM language) to sell ~4.5M shares at ~$10. The second earnout tranche was settled in stock. The FD count went from 20.6M to ~26M, the opposite of the bull's 18.3M.

6. **2030-31: the recovery came, but small.** Retail stabilized. With a mix dominated by sterndrive, saltwater and Saxdor, adj. EBITDA recovered only to ~$62M (6.5% on ~$950M), well short of the 17.5% "mid-cycle". The July-2031 refinancing came with a higher spread. The Chubb litigation settled for far less than the ~$79M headline, net of fees. At 4.5x EBITDA (still a "premium" to the 4.0x paid in 2023), EV was ~$280M. Less ~$120M net debt and ~$25M TRA, equity was ~$135M, or **~$5.10/share on 26M shares**.

**Root causes:**
- (a) Investors capitalized a pandemic-era margin as "mid-cycle".
- (b) The highest-margin franchise lost share to a better-capitalized peer.
- (c) A serial acquirer overpaid at the top and impaired.
- (d) Dealer concentration turned a downturn into a balance-sheet event.
- (e) Dilution capacity (shelf plus share-settled earnout) was in place before it was needed.

---

## 5. Bull Math Audit

My corrected model is `/tmp/claude-0/s/834364320345/scratchpad/MBUU_bear/model/bear_model.py` (fixed-point price path, SBC issued at path prices, earnout, TRA, buybacks).

| # | Bull assumption | Problem | Correction |
|---|---|---|---|
| 1 | **P0 = $20.19** (18:56 UTC) | IBKR last at 20:59:51 UTC is $20.66 (+2.3%). Every multiple is overstated. | P0 $20.66; 5x = $103.30. Bull Base 53.24/20.66 = **2.58x**; Bull 129.43/20.66 = **6.26x**. |
| 2 | **Base revenue CY2031 $1,240M** (3.9% CAGR from CY26E $1,026M) | The industry is flat (OneWater FY27 assumes flat units; MBUU expects a market decline over the transition period). The core wake segment is shrinking (-9.1%) and losing to MCFT. Saxdor growth is guided only "mid-teens through 1H CY27" and faces Navan. | **$1,150M** (2.3% CAGR): legacy ~+1%/yr, Saxdor ~8-10%/yr. |
| 3 | **Base adj. EBITDA margin 12.5% (Y5), 11.0% (Y3)** | Three full years at 9.9%, 9.3% and 8.1%; TTM 7.9%; Q1T 5.7%; H2-CY26 guide ~5.7%. The trend is *down*. Mix: wake is 28% of sales at 8.2%, Saxdor is capped at a 10-11% target, plus ~$20M/yr of unallocated corporate cost. | **10.5%** at Y5 (8.5% CY27 → 10.5% CY30-31). That still requires the CY27 margin to rise ~280 bp above the H2-CY26 run-rate. |
| 4 | **Base buybacks of 50% of FCF retire 3.31M shares (-16%)** to 18.31M | Zero buybacks in Q1T at 52-week lows. CFO priorities are working capital and debt. The 2.75x leverage gate applies. An $84.2M earnout competes for cash. A **$300M primary shelf was registered in Aug-2026**. | 30% of post-earnout FCF. The share count only offsets SBC: **20.06M at Y5** (vs 18.31M). |
| 5 | **Earnout cash at FV ($29.3M) in the Base** | First conditions are already met, and FV rose +$1.25M in Q1T. The company may settle in shares. | Base $35M cash over 2027-29. The bear case assumes share settlement and dilution (see 2b). |
| 6 | **Base exit 6.5x adj. EBITDA** | Applied to *adjusted* EBITDA that adds back SBC and recurring litigation fees (~$10M/yr). MBUU's own history: **4.0-4.6x at peak margins** and ~8x only on trough or early-boom EBITDA. | **6.0x**, still above any peak-margin multiple MBUU has received. |
| 7 | **Bull scenario: $1,650M at 20.0% = $330M EBITDA at 7.0x → 6.41x** | Revenue 19% above the FY23 record *and* margin above the FY23 record (20.5% was achieved with a much richer wake mix). The 7.0x has never been paid at peak margins. The two conditions have historically been mutually exclusive (bull's own words). | Corrected bull: $1,520M at 17.5% (mgmt "mid-cycle baseline") = $266M at 6.5x → **$95.23 = 4.61x**. **5x terminal needs ≥7.1x even in the bull case** (sensitivity: 7.0x → 4.93x; 8.0x → 5.56x). |
| 8 | **Bull Y3 touch path: $253.7M EBITDA in 2029 at 9.0x** | Needs a 17.5% margin on $1.45B (above record revenue) within 3 years of a 5.7%-margin quarter, *and* a multiple only ever seen in the Jun-2021 COVID mania (8.64x). | In my bull, 2029 EBITDA is $202.5M. Touching $103.30 needs ≥10x on 2029 or ≥9x on 2030 ($239M). |
| 9 | **Scenario probabilities: Base 57% at 2.64x; probability-weighted ~2.4x** | The empirical median 5-year terminal multiple for $150M-5B starts is **1.14-1.80x** (median of medians 1.24x). P(terminal ≥3x) is 4.1-15.9% (median 10.5%) (`base_rates.json`). The closest feature cell (cap $300M-1B, 36-month drawdown 60-80%, price $15-50; n=209, 81 tickers) has a **median terminal multiple of 1.14x** (`cond_obs.pkl`, my query). Putting 57% on a 2.6x outcome is roughly 5x over-confident. | Bear 0.38 (0.88x) / Base 0.55 (**1.70x**) / Bull 0.07 (4.61x) → **probability-weighted 1.59x**. |
| 10 | **P5 chain "x1.6 deep cyclical trough"**, citing BC's 35% hit rate from 2008-09 starts and MBUU's 12.5% of 2014-16 windows | Both anchors are extraordinary macro windows: the GFC trough, and MBUU's post-IPO wake-surf adoption plus the COVID boom. My peer check: among 20 recreational names in the calibration price file, the 21 starts with ≥60% 36-month drawdown touched ≥5x 33% of the time, but **every such start (2016-09 to 2020-09) had its window include the 2020-21 COVID demand shock**, so the effective n is about 1. MCFT from a -80% drawdown in Mar-2020 still only reached 4.63x. | x1.4, based on the generic drawdown cell haircut for survivorship (see section 8). |
| 11 | **Omissions** | The $300M shelf (ATM language); Rule 144-eligible Saxdor shares; MCFT's +40.5% wake quarter; MarineMax's take-private; OneWater's leverage; the FY23 "normalized channel inventory" claim now subject to an SEC negligence settlement. | Included here. |
| 12 | **In the bull's favour, conceded** | The bull ignored the Q4 seasonal working-capital release. The Chubb bad-faith claim is genuine optionality, but even at ~$79M it is ~$3.8/FD share (0.19x P0), irrelevant to 5x. | I credit +$15M of Q4-CY26 FCF in all scenarios. |

**Corrected Base case (Y5 = FY Dec-2031):**
- revenue $1,150M; adj. EBITDA $120.8M (10.5%); FCF $51.8M;
- net debt -$0.4M (net cash); remaining TRA $21.5M; diluted shares 20.06M;
- EV at 6.0x = $724.5M; equity $703.4M.
- **Price $35.07 = 1.70x P0.**

**Sensitivity:**
- Exit 4.5x / 5.0x / 6.5x / 7.0x → 1.27x / 1.41x / 1.84x / 1.98x.
- Y5 margin 9% / 10% / 11.5% / 12.5% → 1.42x / 1.61x / 1.88x / 2.06x.
- **Even with the bull's 12.5% margin and my other corrections, the Base is ~2.1x, not 2.6x.**

**Corrected Bear case:** a 2027-28 downturn, then $1,000M revenue and $85M EBITDA (8.5%) at 5.5x gives $18.21 (0.88x). This bear case is still *milder* than the pre-mortem: it has no impairment-driven covenant stress and no ATM.

---

## 6. Verdict: **KILL** (for the 5-10x mandate)

- **5x needs two things that have never coincided for MBUU.** It needs ~$250-270M of EBITDA (3.3-3.5x TTM adj. EBITDA of $76.5M, near the FY23 record) *and* a ≥7-9x multiple at peak margins. MBUU was paid 4.0-4.6x at its last peak.
- **The required equity value exceeds the COVID-mania peak.** $2.13B is above the ~$1.95B peak market cap.
- **Every near-term datapoint points the wrong way:**
  - guidance withdrawn and reset lower;
  - Q1T sales "modestly below our guided range";
  - wake segment EBITDA -46% while the main competitor grew its wake sales 40%;
  - dealer concentration up 20 points in a year, with the largest dealer levered;
  - zero buybacks;
  - a $300M shelf and a share-settleable earnout in place.
- **The corrected Base of 1.70x is about the empirical median** for small/mid caps. That is an ordinary cyclical, not a 5-10x candidate.
- **Watchlist would be too generous.** Even the bull's own best case, once its multiple is corrected, fails 5x terminal. The P5_touch of ~2.7% sits roughly 18x below the CIO bar of 50%.
- A value investor might own MBUU for a 1.5-2x cyclical recovery. That is outside this mandate, and the red-team found no informational edge supporting even that.

---

## 7. Three Falsifiable Kill Criteria (next 2-4 quarters)

These are triggers that would confirm the thesis is dead. Any one of them is sufficient.

| # | KPI | Threshold | Window |
|---|---|---|---|
| 1 | **Initial CY2027 adj. EBITDA outlook** (first calendar-year guide) | Midpoint **< $100M** (below the low end of the superseded FY27 range of $101-109M), **or** net-sales midpoint < $1.08B | March 2027 (transition-period results / 10-KT) |
| 2 | **Malibu (wake) segment health vs MasterCraft** (10-Q Note 18 vs MCFT Ex-99.1) | Malibu-segment net sales **down YoY** *and* segment adj. EBITDA margin **< 12%** in *both* the Dec-2026 and Mar-2027 quarters, while MCFT Performance & Wake net sales are up YoY in the comparable quarters | Dec-26 and Mar-27 quarters (reported by ~May 2027) |
| 3 | **Balance-sheet / dilution trigger** | Any of: gross debt / TTM adj. EBITDA **> 2.5x** at a quarter-end (vs 2.27x at Sep-26); **any 424B5 or ATM takedown** under Reg. No. 333-298613; or **≥ 1.0M Class A shares issued** to settle the Saxdor earnout | Through the Sep-2027 quarter (reported ~Nov 2027) |

---

## 8. Adjusted Probabilities

**Anchors** (`05_calibration/base_rates.json`, $150M-5B start caps, 7 windows):
- P(touch ≥5x) 2.8-7.9%, median **5.83%**;
- P(touch ≥10x) 0.48-2.37%, median **1.03%**;
- P(terminal ≥5x) 0.93-5.85%, median **2.60%**.

**MBUU's observable start features** (my computation on `px_monthly.pkl`):
- 36-month drawdown **-62.3%** (vs the Dec-2023 month-end $54.82);
- 12-month return -26.8% (momentum Q1);
- 12-month volatility 33.6% (Q3);
- FD cap ~$425M (300M-1B bucket); price $15-50.

**Closest cells** (`cond_obs.pkl`):

| Cell | n / tickers | touch5 | touch10 | term5 | Median terminal multiple |
|---|---|---|---|---|---|
| cap 300M-1B & drawdown 60-80% & price $15-50 | 209 / 81 | **11.0%** | 2.9% | 7.7% | 1.14x |
| + momentum Q1 | 144 / 70 | 13.2% | 3.5% | 8.3% | — |

These cells are the *most* survivorship-biased in the dataset, because deep-drawdown names that later delisted are absent. Overlapping windows shrink the effective n.

### P5_touch

| Step | Factor | Running | Evidence |
|---|---|---|---|
| Base rate | | **5.83%** | median of 7 windows |
| Deep drawdown / cheap (dd36 -62%, P/S at its 5-year 0th percentile per Stage-1) | x1.4 | 8.2% | The conditional cell runs ~1.6x the unconditional rate in the same data (11.0% vs 6.8%). Haircut for survivorship concentrated in drawdown cells. Recreational-peer deep-drawdown touches all relied on the COVID shock. |
| Target above the all-time high; mature ~$1B-revenue cyclical | x0.5 | 4.1% | $103.30 > $93.00 ATH. $2.13B FD equity > ~$1.95B peak cap. Needs EBITDA ~3.4x TTM *and* ≥7-9x at peak margins vs 4.0-4.6x paid in FY22-23. My corrected bull reaches only $95. |
| Fundamentals deteriorating; core share loss | x0.7 | 2.9% | FY27 guide superseded; Q1T sales below guide; H2-CY26 adj. margin ~5.7%. Malibu segment -9.1% sales, -46% EBITDA vs MCFT P&W +40.5%. Top-10 dealers 62.4% (from 42.8%). OneWater levered. SSI -11%. Director selling, no insider buys. |
| Dilution / capital-structure drag | x0.9 | 2.57% | $300M shelf with ATM language; earnout share-settleable (up to +19.8%); zero buybacks; 2.75x restricted-payments gate. |
| Takeout optionality | x1.05 | **2.70%** | Consolidation (MCFT-Marine Products; MarineMax-Safe Harbor) supports some strategic interest. But a ≥5x premium (≥$2.1B equity) is implausible, and the $38.7M TRA accelerates on change of control. |

**Scenario cross-check:**
- P(Bull) 0.07 x P(touch $103.30 | Bull) ~0.35 (needs ≥9-10x on 2029-30 EBITDA) ≈ 2.45%.
- Plus a ~0.25% tail (an unmodeled macro demand shock, or a strategic bid) ≈ **2.7%**. Consistent with the chain.

**P5_touch = 0.027** (bull: 0.04).

### P5_terminal

Chain: 2.60% x1.4 (drawdown) x0.5 (above ATH) x0.7 (fundamentals) x0.9 (dilution) **x0.8** (terminal-specific: the price must sit ≥5x on one specific date, at peak-cycle margins that MBUU's market capitalizes at 4-5x; my corrected Bull at 6.5x lands at 4.61x, below 5x) = **0.92%**.

Cross-check: P(Bull) 0.07 x P(Y5 multiple ≥7.1x EV/EBITDA with ≥$266M EBITDA | Bull) ~0.15 ≈ 1.05%.

**P5_terminal = 0.009** (bull: 0.03). Consistency: P5_terminal 0.009 ≤ P(Bull) 0.07 (only the bull scenario can reach 5x at Y5), and ≤ P5_touch.

### P10_touch

Chain: 1.03% x1.4 (drawdown) **x0.2** (needs $206.60, i.e. ~$4.25B FD equity, **2.2x the COVID-peak market cap**, implying ~$420M EBITDA at 10x, 48% above the $284M record, or $330M at ~13x) x0.7 (fundamentals) x0.9 (dilution) = **0.18%**.

**P10_touch = 0.002** (bull: 0.005).

**Ordering checks:** P10_touch (0.002) ≤ P5_touch (0.027); P5_terminal (0.009) ≤ P5_touch (0.027). **The CIO bar (P5_touch > 50%) is missed by ~18x.**

---

## Sources

**SEC EDGAR (CIK 1590976), fetched 2026-12-09:**
- Submissions JSON: https://data.sec.gov/submissions/CIK0001590976.json
- XBRL companyfacts: https://data.sec.gov/api/xbrl/companyfacts/CIK0001590976.json (AR, inventory, finished goods, AP, contract liabilities, goodwill, intangibles, equity, DTA, debt, warranty)
- 10-Q, Q1 of the transition period (2026-09-30), acc. 0001590976-26-000078: https://www.sec.gov/Archives/edgar/data/1590976/000159097626000078/mbuu-20260930.htm (Notes 4, 8, 11, 15, 16, 17, 18; Item 4; Part II Item 2; cover)
- 10-K FY2026, acc. 0001590976-26-000037: https://www.sec.gov/Archives/edgar/data/1590976/000159097626000037/mbuu-20260630.htm (dealer concentration, ICFR exclusion of Saxdor, KPMG since 2015, CAMs, Note 19)
- 8-K Ex-99.1, Q1T (2026-11-05), acc. 0001590976-26-000075: https://www.sec.gov/Archives/edgar/data/1590976/000159097626000075/exhibit991-q12027earningre.htm
- 8-K/A Ex-99.1, FY26 (2026-08-31), acc. 0001590976-26-000042: https://www.sec.gov/Archives/edgar/data/1590976/000159097626000042/correctedex991-4q2026earni.htm
- 8-K Ex-99.1, FY25, acc. 0001590976-25-000076: https://www.sec.gov/Archives/edgar/data/1590976/000159097625000076/exhibit991-4q2025earningre.htm
- 8-K Ex-99.1, FY23, acc. 0001590976-23-000064: https://www.sec.gov/Archives/edgar/data/1590976/000159097623000064/exhibit991-4q2023earningre.htm
- S-3 (2026-08-28), acc. 0001193125-26-372426: https://www.sec.gov/Archives/edgar/data/1590976/000119312526372426/d143643ds3.htm
- 424B3 (2026-09-10), acc. 0001193125-26-386803: https://www.sec.gov/Archives/edgar/data/1590976/000119312526386803/d143643d424b3.htm
- 8-K credit agreement (2026-07-13), acc. 0001590976-26-000029: https://www.sec.gov/Archives/edgar/data/1590976/000159097626000029/mbuu-20260710.htm
- 8-K SEC settlement in principle (2026-11-27), acc. 0001590976-26-000081: https://www.sec.gov/Archives/edgar/data/1590976/000159097626000081/mbuu-20261127.htm
- 8-K annual meeting and charter amendments (2026-11-04), acc. 0001193125-26-447215: https://www.sec.gov/Archives/edgar/data/1590976/000119312526447215/d203694d8k.htm
- 8-K director departure (2026-08-24), acc. 0001590976-26-000031
- 8-K pro forma for the S-3 (2026-08-28), acc. 0001590976-26-000040

**MasterCraft:**
- MCFT 8-K Ex-99.1 (2026-11-10), acc. 0001193125-26-454450: https://www.sec.gov/Archives/edgar/data/1638290/000119312526454450/mcft-ex99_1.htm

**Market data:**
- IBKR `get_price_snapshot` conid 143541502, 2026-12-09 20:59:51 UTC (P0, bid/ask, 13/26/52-week stats)
- yfinance 1.8 (2026-12-09): MBUU/MCFT/BC/ONEW/HZO/PII `info`; MBUU monthly history (ATH, Jun-21/22/23 closes); MBUU `insider_transactions`

**Calibration:**
- `05_calibration/base_rates.json`, `conditional_rates.json`, `cond_obs.pkl`, `px_monthly.pkl` (my cell queries and peer drawdown check)

**Stage-1:**
- `01_screen/shortlist.json` (MBUU entry), `data/shortlist_enriched/MBUU.json` (S-3 flag `shelf_24m`, XBRL series), `MBUU_press_release_scan.json`, `data/triage/web_notes.json`, `screen_report.md`

**Web (accessed 2026-12-09):**
- Q1T call transcript (Motley Fool, 2026-11-05): https://www.fool.com/earnings/call-transcripts/2026/11/05/malibu-boats-mbuu-q1-2027-earnings-call-transcript/
- MarineMax / Safe Harbor: https://www.businessobserverfl.com/news/2026/aug/10/marinemax-agrees-to-15-billion-sale-to-blackstone-owned-marina-company/ ; https://finviz.com/news/379750/marinemax-enters-into-definitive-agreement-to-be-acquired-by-blackstone-infrastructure-portfolio-company-safe-harbor-in-a-15-billion-all-cash-transaction ; https://www.webull.com/news/16018891675476992
- OneWater FY26 results: https://www.sec.gov/Archives/edgar/data/0001772921/000177292126000057/onew-q426earningsreleasexe.htm ; https://www.panabee.com/news/onewater-marine-earnings-q4-2026
- Wake-boat regulation: https://www.wcax.com/news/2026/05/21/vermont-expands-wake-boating-restrictions/ ; https://www.wcax.com/2026/07/02/vermont-shrinks-list-lakes-where-wake-boats-are-allowed/ ; https://vtdigger.org/2026/05/31/new-vermont-rules-ban-wake-surfing-on-lake-fairlee/ ; https://docs.legis.wisconsin.gov/2025/related/proposals/sb1024 ; https://prdext2.cga.ct.gov/2026/TOB/S/PDF/2026SB-00313-R00-SB.PDF
- Brunswick Navan vs Saxdor/Axopar: https://www.mby.com/news/navan-s30-first-look-brunswick-group-129617 ; https://www.brunswick.com/news/press-releases/detail/937/navan-accelerates-dealer-growth-across-north-america-with

**Read for audit:**
- `/home/user/git_day_2/10x_research_run/02_dossiers/MBUU_bull.md`

**UNVERIFIED / excluded from the math:**
- Covenant ratio levels
- Saxdor seller lock-up terms
- Saxdor annualized EBITDA (seasonality unknown)
- Private-competitor market shares
- OneWater liquidity of ~$58.5M (secondary source)
- MarineMax deal closing date (secondary sources only)
- Operating leases of $10.5M and FY21 adj. EBITDA of $190.1M (taken from the bull, not re-verified)
