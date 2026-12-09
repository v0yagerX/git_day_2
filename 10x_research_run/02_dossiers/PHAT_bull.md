# PHAT: Stage-2 Bull Dossier (archetype A)

## 0. Header

| Field | Value |
|---|---|
| Ticker | PHAT (Nasdaq), IBKR conid 389073036 |
| Company | Phathom Pharmaceuticals, Inc. (CIK 1783183, Delaware, Florham Park NJ). It is a single-product commercial pharma company selling VOQUEZNA (vonoprazan, a potassium-competitive acid blocker or PCAB) under a Takeda license for the US, EU and Canada. |
| Archetype | A |
| **P0** | **$5.25**, IBKR `get_price_snapshot` last (SMART, status REALTIME), ts 1796840553 = **2026-12-09 18:22:33 UTC**. Bid/ask $5.25/$5.29; prior close $5.10; 52-week range $4.585-$18.31; 52-week-ago open $15.03; underlying implied volatility 78.9% annualized. Cross-check: yfinance currentPrice $5.25 (2026-12-09). |
| Date | 2026-12-09 |
| 5x / 10x price | $26.25 / $52.50. At ~89.2M fully diluted shares that is ~$2.34B / ~$4.68B of equity. Adding net claims of ~$378M (term loan + revenue-interest financing − cash) gives an EV of ~$2.7B / ~$5.1B. |
| One-line thesis | The bull case is a fast-growing, newly breakeven GI brand (+71% YoY in Q3-26, 78-81% gross margin) priced at ~1.7x consensus FY27 sales because of an existential exclusivity lawsuit. If FDA's NCE*GAIN exclusivity to 5/3/2032 survives, the stock is plausibly a 2-4x. A 5x requires a re-rating near the stock's own Dec-2025 peak multiple, or a takeout, against a hard loss-of-exclusivity (LOE) wall in 2032. **Verdict: the honest answer to ">50% for 5-10x" is NO (P5_touch ~6%, P10_touch ~0.5%).** |

Context the bull case must face up front:
- The stock is down 71% from the 52-week high of $18.31 (IBKR misc_statistics). Weekly closes were $17.53-17.56 in late Dec-2025 (yfinance).
- The drops were driven by three events:
  - the January-2026 $16.00 equity raise, a −13.7% day on 2026-01-08;
  - the July-2026 guidance cut, −22.4% on 2026-07-30;
  - the October-2026 BDR lawsuit against FDA over VOQUEZNA's exclusivity, −18.1% on 2026-10-23. Daily moves are from yfinance history.
- Stage-1 materially **understated EV**. It used $415M and omitted the $387.5M revenue-interest-financing (RIF) liability. The corrected EV is ~$846M (Section 1).

---

## 1. Verified Financial Baseline

| Metric | Value | Source | Period/date |
|---|---|---|---|
| Price (P0) | $5.25 | IBKR snapshot conid 389073036 (REALTIME) | 2026-12-09 18:22:33 UTC |
| Basic shares outstanding | 81,291,520 | 10-Q cover (dei:EntityCommonStockSharesOutstanding), accn 0001193125-26-436961 | as of 2026-10-27 |
| Pre-funded warrants ($0.001 strike, all held by Frazier) | 3,859,000 | 10-Q Note 7 ("3,859,000 pre-funded warrants"); Frazier 13D/A accn 0001231919-26-001523 itemizes 2,596,399 + 12,523 + 1,109,569 + 10,376 + 130,133 = 3,859,000 | 2026-09-30 / 2026-11-02 |
| Other warrants | 91,228. Of these, 74,782 Hercules warrants at $33.43 expire 2028-09-17 and are out of the money (OTM); terms of the remaining 16,446 are UNVERIFIED (assumed OTM). Total warrants reserved: 3,950,228. | 10-Q Note 5 and Note 7 (reserve table) | 2026-09-30 |
| RSUs / PSUs unvested | 2,819,774 RSUs + 393,636 PSUs, counted 100% | 10-Q Note 7 | 2026-09-30 |
| Options | 7,178,108 at a weighted-average exercise price (WAEP) of $8.58. Aggregate intrinsic value was $8.158M at the 9/30/26 close of $7.30 (yfinance). | 10-Q Note 7 | 2026-09-30 |
| Options net shares under the treasury-stock method (TSM) at P0 | **~0.8M (estimate)**, bounded 0-1.55M: the upper bound is $8.158M intrinsic ÷ $5.25. The strike distribution is not disclosed, so this is UNVERIFIED. | derived | 2026-12-09 |
| **Fully diluted shares (TSM at P0)** | **~89.16M** = 81.29 + 3.86 + 2.82 + 0.39 + 0.8 (range 88.4-89.9M) | derived | 2026-12-09 |
| Market cap, basic | $426.8M (81.29M × $5.25). Including pre-funded warrants: $447.0M. **Fully diluted: $468.1M.** | derived from the rows above | 2026-12-09 |
| Cash & equivalents (no ST investments) | $184.6M, plus $2.9M restricted cash. **Covenant-trapped: RIF minimum cash is $119.3M from 10/1/2026**, stepping up to 75% of the unpaid investment amount from 10/1/2027 and 100% from 10/1/2028. | 10-Q balance sheet and Note 6 | 2026-09-30 |
| Term loan (Hercules) | $175.0M principal (carrying $165.5M net of discount) plus a $3.5M final fee. Rate is the greater of Prime + 3.10% or 9.85%. Interest-only through Dec-2027; $52.5M amortizes in 2028 and $126.0M is due 2/1/2029. Maturity is extendable to 12/1/2030 on a revenue milestone. Debt is secured by substantially all assets including IP. | 10-Q Note 5 | 2026-09-30 |
| Revenue-interest financing (synthetic royalty; NovaQuest/Sagard/Hercules/OC III) | **Carrying value $387.5M** ($40.5M current + $347.0M long-term) at a 10.17% effective rate. Terms: 10% royalty on net sales with UNVERIFIED step-down tiers (9M-26 effective rate 8.75% = $19.0M / $217.3M). Cap is 200% × $275M = $550M; $36.4M was paid through 9/30/26, so **$513.6M remains to the cap**. **Minimum-amount true-ups: payments must total $275M by 12/31/2028 and $550M by 12/31/2037.** Default acceleration is 2.0x after 4/1/2028. | 10-Q Note 6 | 2026-09-30 |
| Convertibles / preferred | None | 10-Q balance sheet | 2026-09-30 |
| **Enterprise value** | **~$846M** = FD market cap $468.1M + term loan $175.0M + RIF $387.5M − cash $184.6M. Using the term-loan carrying value: $836.6M. Undiscounted-claims view: TL $178.5M + RIF $513.6M = $692M of claims vs. $184.6M cash. | derived | 2026-12-09 |
| TTM revenue | $274.9M (+86.8% YoY vs $147.2M) | SEC XBRL us-gaap:Revenues; Q4-25 derived = FY25 $175.110M (10-K) − 9M25 $117.526M (10-Q) | TTM to 2026-09-30 |
| TTM gross margin | 80.7% (prior TTM 87.2%). Q3-26: 78.3% vs Q3-25: 87.5%. | us-gaap:GrossProfit; 10-Q | TTM to 2026-09-30 |
| TTM operating margin | −9.3% (op. loss −$25.5M). Q3-26: −0.1% (−$0.085M). | us-gaap:OperatingIncomeLoss; 10-Q | TTM to 2026-09-30 |
| TTM net loss | −$83.0M (Q4-25 −$21.1M = FY25 −$221.2M − 9M25 −$200.1M; 9M26 −$61.8M) | 10-K FY25, 10-Q | TTM to 2026-09-30 |
| TTM FCF | −$21.0M (operating cash flow −$20.7M, capex $0.3M). Q3-26 OCF was +$1.8M. | us-gaap:NetCashProvidedByUsedInOperatingActivities; PaymentsToAcquirePropertyPlantAndEquipment | TTM to 2026-09-30 |
| SBC % of revenue | 8.6% ($23.8M TTM) | us-gaap:AllocatedShareBasedCompensationExpense | TTM to 2026-09-30 |
| 3-year share-count CAGR | **+14.3%** (diluted weighted-average shares 56.78M in Q3-23 → 84.89M in Q3-26, which includes pre-funded warrants) | us-gaap:WeightedAverageNumberOfDilutedSharesOutstanding | 2023-09-30 → 2026-09-30 |
| 9M-26 non-offering share issuance | 2,928,908 shares (~4.8% annualized on 81.2M): 401(k) stock match 397,944 + RSU/PSU vests 1,133,280 + ESPP 358,085 + option exercises 1,039,599. In addition, the Jan-26 offering sold 6,875,000 shares + 1,250,078 pre-funded warrants at $16.00. | 10-Q statement of stockholders' deficit | 9M to 2026-09-30 |
| Federal NOLs | ~$1.0B, indefinite with the 80% limitation. A Sec. 382 study has not been done. | 10-K FY25 tax note | 2025-12-31 |
| ATM capacity | $150M available under the 2023 ATM; no sales in 9M-26 | 10-Q Note 7 | 2026-09-30 |
| EV / TTM sales; EV / FY27 consensus sales | 3.08x; **1.73x** (FY27 consensus $488.0M, range $435-543M) | derived; yfinance revenue_estimate | 2026-12-09 |
| Short interest | 9.69M shares, 12.5% of float | yfinance info | 2026-12-09 |

**Stage-1 data issues found:**
1. EV omitted the $387.5M RIF liability.
2. The `defrev` field ($40.52M, tagged ContractWithCustomerLiabilityCurrent) is actually the *current portion of the RIF liability*. There is no deferred revenue or RPO.
3. The Q4 net-income values in the XBRL series (e.g., +$199.9M for Q4-25) are scale artifacts. The actual Q4-25 net loss was $21.1M.
4. The debt tag captured only the term loan.

---

## 2. SEC filing & unit-economics forensics

Sources: 10-Q Q3-26 (accn 0001193125-26-436961, filed 2026-10-29), Q3-26 Ex-99.1 (accn 0001193125-26-436959), Q2-26 Ex-99.1 (accn 0001193125-26-324865) and 10-K FY25 (accn 0001193125-26-073379). A full call transcript was not retrieved; call content below comes from secondary summaries (finviz, Stocktwits) and is marked as such.

**Revenue trajectory (SEC XBRL, $M):**

| Q4-24 | Q1-25 | Q2-25 | Q3-25 | Q4-25 | Q1-26 | Q2-26 | Q3-26 |
|---|---|---|---|---|---|---|---|
| 29.7 | 28.5 | 39.5 | 49.5 | 57.6 | 58.3 | 74.3 | 84.7 |

- **QoQ growth is decelerating:** +27.4% in Q2 and +14.1% in Q3 (derived).
- **YoY growth is decelerating:** +104% in Q1, +88% in Q2 and +71% in Q3.
- Q3 revenue missed consensus: $84.72M vs $86.19M (finviz, 2026-10-29).
- **FY26 guidance:** cut on 2026-07-30 from $320-345M to **$310-325M**, citing prior-authorization delays (Q2 Ex-99.1; Stocktwits 2026-09-09). Reaffirmed on 2026-10-29.
  - The guidance implies Q4-26 revenue of $92.7-107.7M (+61% to +87% YoY). yfinance Q4 consensus is $97.8M.
- **Prescriptions (Q3 Ex-99.1):** ~380k in Q3, split ~248k covered (65%; +19% QoQ) and ~132k cash-pay (+6% QoQ). Over 2M cumulative.
  - Net revenue per prescription: **$223 in Q3 vs $229 in Q2** (derived), a mild decline.
  - The cash-pay channel runs through the BlinkRx pharmacy partner, which launched a $0-copay offer at the end of Q3.
- **Gross-to-net** guidance is 55-59%. Accrued revenue allowances rose to $98.2M from $65.5M at Dec-25 (+50%), in line with revenue (+47% Q3-26 vs Q4-25). No sign of an accrual release flattering revenue.

**Backlog/RPO and net dollar retention:** not applicable. This is product revenue to wholesalers with no RPO and no subscription. A Stage-1 "deferred revenue" figure was a mis-tag (see Section 1).

**Customer concentration (10-Q Note 1):** three wholesalers accounted for **67%** of Q3-26 product sales (each 20-24%) and **80%** of AR (each 23-30%). In Q3-25 the same figure was 70% of sales. This is a normal US specialty-pharma distribution structure, not a demand concentration.

**Incremental margins (derived from SEC quarterly operating income):**
- **TTM vs prior TTM:** Δrevenue +$127.7M, Δoperating income +$188.0M, giving an **incremental margin of 147%**. This is not repeatable. It reflects the 2025 cut in direct-to-consumer advertising: 9M SG&A fell $64.3M, including −$56.4M of advertising (10-Q MD&A).
- **Cleaner run-rate, Q3-26 vs Q3-25:** Δrevenue +$35.2M, Δoperating income +$15.2M, giving an **incremental margin of 43%**. Opex is growing again: Q3 SG&A was +$6.1M YoY and R&D +$1.7M for the NERD Phase 3 and EoE program.
- **FY26 guidance:** non-GAAP opex excluding SBC of $235-245M.

**Gross-margin forensics (red flag):**
- The Takeda royalty was flat as a share of revenue: $8.5M (10.0% of revenue) in Q3-26 vs $5.0M (10.1%) in Q3-25 (10-Q Note 3).
- Non-royalty COGS jumped from **2.4% to 11.6% of revenue** (derived). Management cited "fulfillment costs" (10-Q) and "one-time manufacturing charges" (finviz summary of the call).
- Q3 gross margin of 78.3% was below the ~80% guide.
- The Takeda license also carries **up to $250M of sales milestones**. The tiers are UNVERIFIED and not yet accrued; they will hit as sales scale.

**DSO and inventory:**
- **DSO** (AR / quarterly revenue × 92):
  - Q3-25: 103.7 days
  - Q4-25: 124.8 days
  - Q3-26: **116.8 days**

  AR is billed at gross WAC less contra-AR credits, while the 55-59% gross-to-net rebates sit in accrued liabilities. Net-revenue DSO is therefore structurally inflated. The trend is mildly adverse YoY but improved vs Dec-25.
- **Inventory** totals $35.0M ($7.6M current + $27.3M non-current API raw materials), up from $26.3M at Dec-25. This is a deliberate API stockpile.
- **Supply chain:** Evonik (API), Catalent and Sandoz. The Sandoz supply agreement for the Dual/Triple Paks expires Nov-2028; the Triple Pak was ~1% of FY25 revenue (10-K; 10-Q Note 3).

**Cash and liquidity:**
- Cash rose $2.1M in Q3 to $184.6M. Operating cash flow was positive for the second straight quarter.
- Management says cash plus operating cash flow "will be sufficient to ... satisfy all outstanding debt obligations without requiring additional debt or equity financing" (Q3 Ex-99.1).
- **Forensic caveat:** that statement must cover three claims:
  - (a) the **$275M RIF minimum by 12/31/2028**. Only $36.4M was paid by 9/30/26; my model has royalties reaching ~$129-142M by end-2028, implying a **~$130-160M cash true-up at 12/31/2028**.
  - (b) **$178.5M of term-loan amortization and balloon in 2028-Feb 2029**.
  - (c) a RIF minimum-cash covenant that traps $119M+ today.

  Those three claims, (a) and (b) totalling ~$310-340M, come due within ~14 months of each other. The derivation is in model.py in the scratchpad.

**Governance and ownership:**
- The principal accounting officer resigned effective 2026-12-04. 8-K 2026-11-18 (accn 0001193125-26-467065) states "not the result of any disagreement". The CFO assumed the role (8-K accn 0001193125-26-488369).
- Frazier Life Sciences holds 12.47M shares plus 3.859M pre-funded warrants, ~19% economic (13D/A 2026-11-02).
- There were no open-market insider buys in the last 6 months (Stage-1 yfinance Form-4 feed).
- The company had 371 full-time employees at 12/31/2025 (10-K) after a May-2025 restructuring that cut 26 roles (~6%) (10-Q Note 10).

---

## 3. The nonlinear 1-5 year catalyst

The single variable that dominates the 5-year distribution is **regulatory exclusivity for VOQUEZNA tablets**. The FDA Orange Book listing for NDA 215151, product 001 (accessdata.fda.gov, fetched 2026-12-09) shows:

| Protection | Expiry |
|---|---|
| NP exclusivity | 11/01/2026 (expired) |
| NCE exclusivity (without GAIN) | **05/03/2027** |
| I-948 (NERD heartburn indication) | 07/17/2027 |
| **NCE*GAIN exclusivity** | **05/03/2032** |
| US 7,977,488 (drug substance) | **04/10/2030** (reflects the 607-day PTE; per the 10-K, PTE scope for tablets "can[not] be assured", and the unextended date is Aug-2028) |
| US 9,186,411 (drug product/formulation) | **08/11/2030** |

**Catalyst 1: BDR v. FDA (D.D.C., filed 2026-10-21). This is the binary event.**
- BDR's position is that the GAIN 5-year extension, which attaches to the QIDP-designated H. pylori Paks, should not cover the stand-alone tablets. FDA had granted Phathom's citizen petition on 2025-06-06 (8-K accn 0001193125-26-430621).
- FDA then opened docket FDA-2026-N-13038 (8-K accn 0001193125-26-430977); comments were due 2026-11-23. Per RAPS (2026-12-04), the docket asks **whether FDA could carve the H. pylori indications out of VOQUEZNA's label and whether that would remove the tablets from the NCE*GAIN umbrella**. I read this as FDA reconsidering, which is a negative signal.
- AAM (the generics trade group) backs BDR. PhRMA backs Phathom and asked for a Federal Register notice with ≥60 days of comment. A second ANDA filer, Saba, seeks consolidation.
- **No court schedule or FDA decision date was found (UNVERIFIED). I expect a resolution in 2027.**
- **Win:** no ANDA can be received until 5/3/2031 (Paragraph IV) or 5/3/2032. With a pediatric written request from the EoE program, there is a potential +6 months (Q2-26 Ex-99.1). That gives a clean ~5-year runway to LOE in May-2032 (Nov-2032 with pediatric exclusivity). On re-rating alone, this is the 2-4x path.
- **Loss:** ANDAs are receivable from 2027. Generic entry is then gated by the Orange Book patents (DS 4/10/2030, DP 8/11/2030) and 30-month stays, with plausible entry from **~2028 (if the PTE fails for tablets and the formulation patent falls) to ~H2-2030**. The equity is then worth roughly zero once the RIF minimums are counted (Section 5).

**Catalyst 2: Tegoprazan (Sebela/Braintree).**
- The NDA was submitted 2026-01-09 for erosive esophagitis healing, maintenance and NERD (Sebela PR via PRNewswire/BioSpace, 2026-01-12).
- Approval is "anticipated January 2027" per the Sebela release and Q1-2027 per the Stocktwits/Leerink article of 2026-09-09. Neither date is FDA-confirmed (UNVERIFIED).
- The CEO claims a "3-year commercial lead" and argued that a second PCAB expands the category (Stocktwits 2026-09-09).

**Catalyst 3: Cash-flow inflection.**
- Management expects 2027 revenue growth to outpace opex, with business-development capacity from 2027 (finviz Q3 summary).
- Consensus is FY27 revenue $488M and EPS +$0.90 (normalized), vs FY26E −$0.04 (yfinance, 2026-12-09).

**Catalyst 4: Lifecycle.**
- **EoE Phase 2 (pHalcon-EoE-201) was positive (2026-11-30, 8-K accn 0001193125-26-480842):**
  - 37.5% vs 6.8% histologic response (p=0.0005)
  - 6.4 vs 1.8 fewer dysphagia days (p<0.0001)
  - the EREFS secondary endpoint missed

  Next steps are FDA discussions and a possible pediatric program, which could add 6 months of exclusivity.
- **pHalcon-NERD-302** (as-needed dosing, ~500 patients): **topline Q1-2028** (8-K accn 0001193125-26-407696).

**Catalyst 5: Debt wall.**
- Term-loan amortization starts Jan-2028.
- **RIF $275M minimum on 12/31/2028.**
- Term-loan balloon on 2/1/2029 (extendable to 12/1/2030 on a revenue milestone; the milestone is UNVERIFIED).

**What the market may be under-modeling (the bull argument):** even in the adverse case, Orange Book patents protect tablet sales to 2030, so the adverse case is not a 2027 cliff. In the win case, consensus FY27 sales of $488M at 1.7x EV/sales is cheap for a growing brand with ~5 years of runway.

**What the bull must concede:** a win only buys exclusivity to May-2032. Sections 5 and 6 show this caps intrinsic value well below 5x.

---

## 4. Moat & competitive reality

**Top direct competitors (evidence: 10-K FY25 "Competition" section unless noted):**
1. **Generic PPIs** (omeprazole, esomeprazole, pantoprazole, etc.; Rx and OTC). These are the entrenched, near-free standard of care.
   - Payer step-edits and prior authorization are the binding constraint. They were the cited cause of the July-2026 guidance cut, which management called "access friction" (Stocktwits 2026-09-09).
   - Leerink initiated at Market Perform with a $10 target, calling GERD a "highly genericized" market (same source).
2. **Tegoprazan, Sebela/Braintree.** It is the first US PCAB challenger.
   - Phase 3 TRIUMpH enrolled >2,000 US patients; the NDA was filed Jan-2026; the drug is approved in 21 countries (Sebela PR / HCPLive 2026-01-12).
   - Sebela is a private GI-focused specialty company.
   - It will compete directly for the same gastroenterologist prescribers and payer formularies. A price-led PCAB entry would pressure gross-to-net.
3. **Generic vonoprazan (BDR, Saba and any other ANDA filers)** if the exclusivity challenge succeeds. Other PCABs are in development but not yet a US threat:
   - Cinclus Pharma's linaprazan glurate (EU Phase 3, US Phase 3 planned);
   - Daewoong's fexuprazan, whose owner is seeking a US partner.
   - In H. pylori, VOQUEZNA also competes with Talicia (RedHill). In EoE, the competition would be Dupixent (weekly injectable) and Eohilia (oral budesonide suspension). These come from the 10-K and the 8-K of 2026-11-30.

**Why a larger incumbent cannot simply crush them (and the limits of that argument):**
- VOQUEZNA is today the only FDA-approved PCAB (10-Q MD&A).
- The molecule is protected by NCE*GAIN exclusivity to 2032 **if upheld**. Takeda holds the global molecule and licensed US/EU/Canada rights exclusively to Phathom (10-Q Note 3).
- Efficacy differentiation is claimed: a 93% vs ~85% 8-week erosive esophagitis healing comparison was cited by the CEO, but it is cross-trial and not head-to-head (Stocktwits).
- Coverage reaches >120M (>80%) of US commercial lives (10-Q MD&A).
- **However, the moat is regulatory, not structural.** A big-pharma partner of tegoprazan could outspend Phathom's ~$235-245M opex base. The product is a small molecule that is easy to manufacture ("commercially available technologies", 10-K). After LOE, generic substitution would be rapid in a PPI-anchored market.

**Hiring, reviews, supply chain:**
- Headcount was 371 FTEs (10-K, 12/31/2025); restructuring cut 6% in May-2025. Hiring trends after that are UNVERIFIED.
- Customer or patient reviews were not systematically gathered (UNVERIFIED). Indirect evidence:
  - 38 independent abstracts at ACG 2026 (Q3 Ex-99.1);
  - a cost-effectiveness analysis vs PPIs presented at ACG (company-sponsored).
- The supply chain has single-supplier exposure at Evonik (API) and Sandoz (Paks; contract to Nov-2028; clarithromycin supply risk flagged). It is mitigated by a $27.3M non-current API inventory.

---

## 5. Reverse-engineered math bridge (MANDATORY)

**Model:** scratchpad `model.py` / `model2.py`. Common assumptions:
- Q4-26 at the guidance midpoint.
- Gross margin 79% (the Takeda ~10% royalty is in COGS).
- RIF royalty 8.0% of net sales, below the 8.75% 9M-26 effective rate because of assumed tier step-downs (UNVERIFIED tiers). It is capped at $550M cumulative, with the **12/31/2028 true-up to $275M**.
- Term loan at 9.85%: $52.5M amortization in 2028 and a $126M balloon in 2029.
- Cash taxes ~5% of pre-tax income because of ~$1.0B of federal NOLs limited to 80%.
- ΔNWC at 5% of Δrevenue.
- Takeda sales milestones as modeled; the tiers are UNVERIFIED and the cap is $250M.
- Starting fully diluted shares: 89.16M.

**Exit-multiple anchors:** yfinance `info`, fetched 2026-12-09 18:34 UTC. These are LOE-exposed, mostly single-franchise specialty-pharma peers.

| Peer | EV/EBITDA | EV/Revenue | Note |
|---|---|---|---|
| HRMY | 5.8x | 1.44x | |
| SUPN | 5.7x | 2.73x | |
| COLL | 4.3x | 2.22x | |
| ANIP | 7.2x | 1.62x | |
| ARDX | n/m | 1.63x | GI commercial launch, revenue growth +16% |
| CORT | 64.6x | 7.58x | high-growth outlier |

**Own history:** at the Dec-2025 peak (~$17.50-18.31), PHAT's EV was ~$1.76-1.82B. That is ~5.5-5.7x FY26 revenue at the later guidance midpoint ($317.5M) and ~10x FY25 revenue (derived from the 10-K balance sheet and 10-Q share counts). It is ~1.7x consensus FY27 revenue today.

### 5a. Scenario definitions
- **Bear (adverse exclusivity):**
  - BDR/FDA outcome removes GAIN from the tablets.
  - Generic entry ~H2-2030 after the Orange Book patents.
  - Tegoprazan launches in 2027.
  - A $75M equity raise at $2.50 in 2028 (30M shares) to bridge the true-up and the balloon (assumption).
- **Base (exclusivity upheld, consensus-like):**
  - NCE*GAIN holds to 5/3/2032.
  - Revenue tracks near consensus, then decelerates with tegoprazan in the market.
  - Opex rises to ~$300M.
  - Dilution of 3%/yr.
- **Bull (best honest case):**
  - Exclusivity upheld, plus pediatric exclusivity (LOE Nov-2032).
  - PRN NERD label (Phase 3 in Q1-28) and primary-care expansion.
  - Revenue approaches management's "$1B in GI" aspiration (Q2 Ex-99.1, CEO quote) by 2030.
  - Dilution of 2.5%/yr.

### 5b. Bridge table (Year 3 = FY2029, Year 5 = FY2031; $M except per share)

| Line | Bear Y3 | Bear Y5 | Base Y3 | Base Y5 | Bull Y3 | Bull Y5 | **Required for 10x (Y3)** |
|---|---|---|---|---|---|---|---|
| Revenue | 505 | 110 | 660 | 770 | 860 | 1,100 | **~1,700** |
| Operating margin (GAAP, after SBC & milestones) | 24.5% | −56% | 32.0% | 36.8% | 31.6% | 43.7% | ~42% |
| EBITDA | 125 | −61 | 212 | 284 | 272 | 482 | ~720 |
| Term-loan interest | 12 | 0 | 12 | 0 | 12 | 0 | 0 |
| RIF royalty cash | 40 | 9 | 53 | 62 | 69 | 88 | ~120 |
| Cash taxes (NOL-shielded) | 4 | 0 | 8 | 12 | 10 | 21 | ~40 |
| FCF to equity (after RIF) | 91 | −46 | 164 | 244 | 206 | 414 | ~550 |
| FCF margin | 18% | −42% | 25% | 32% | 24% | 38% | ~32% |
| Diluted shares (M) | 132.8 | 143.6 | 97.4 | 103.4 | 96.0 | 100.9 | ~96 |
| Dilution path | 4%/yr + 30M-share 2028 raise | | 3%/yr SBC/ESPP/401k | | 2.5%/yr | | ≤2.5%/yr, no raise |
| Exit multiple | 1.2x EBITDA (generics ~6 months away) | 0.5x revenue (post-LOE tail) | 4.5x EBITDA (COLL-SUPN band, discounted for 2.3 years to LOE) | 1.0x EBITDA (5 months to LOE) | 7.0x EBITDA (ANIP top of peer band) | 1.5x EBITDA (11 months to LOE) | 7x EBITDA |
| EV | 149 | 55 | 954 | 284 | 1,903 | 722 | ~5,040 |
| + net cash / (− net debt), with RIF counted at PV in the bear case and at remaining-to-cap otherwise | (0) [cash 109 − PV RIF 109] | (27) [cash 87 − PV RIF 113] | (64) | +482 | +37 | +916 | ~0 |
| **Equity value** | 149 | 29 | 890 | 766 | 1,941 | 1,638 | **~5,040** |
| **Implied price** | **$1.12** | **$0.20** | **$9.13** | **$7.41** | **$20.21** | **$16.24** | **$52.50** |
| **Multiple of P0** | 0.21x | 0.04x | 1.74x | 1.41x | 3.85x | 3.09x | 10.0x |

Year-by-year projections (2027-2031) are in the scratchpad model output (`model_out.json`). Highlights:
- **Base:** cash troughs at ~$121M at end-2028 after a ~$146M RIF true-up and $52.5M of amortization, then builds to $584M by end-2031.
- **Bull:** the true-up is ~$133M.

**Probability-weighted** (Section 6 weights): Y3 ≈ $6.69 (1.27x); Y5 ≈ $5.27 (1.00x). The current price looks roughly fair on these assumptions, which is consistent with a market that has already priced the litigation.

### 5c. What MUST be true for 10x ($52.50)
1. **Y3 route:** ~$1.7B of 2029 revenue (≈2x management's GI aspiration and ≈3.5x consensus FY27) at ~42% operating margin, **and** investors paying ~7x EBITDA for a drug with ≤2.9 years of exclusivity left. This is not credible on current facts.
2. **Y5 route:** ~$5.3B of equity at Dec-2031, when VOQUEZNA is ≤11 months from LOE in the best case. This needs ≥~$700M of **durable post-2032 EBITDA from other assets** (acquired or in-licensed products), i.e., a different company.
3. **Touch route:** at end-2027, the market would need to pay ≥7.5x forward EV/sales (2028E bull revenue $690M → EV ~$5.2B). That is above the stock's own Dec-2025 peak of ~5.5x, which came with 6.4 years of exclusivity left rather than ~4.4.
4. **Takeout route:** a strategic would need to pay ~$5.1B EV for ≤5 years of protected cash flows. No such precedent was verified.

### 5d. Minimum conditions for 5x ($26.25; ~$2.4-2.5B equity)
1. **NCE*GAIN exclusivity to 5/3/2032 upheld**, by court and FDA or by a settlement with generic entry ≥2032. This is necessary in every 5x path.
2. **One of the following valuation routes:**
   - (a) **Touch by 2027-28:** the bull revenue trajectory (FY27 ≥ ~$520M, 2028E ≥ ~$690M) plus a re-rating to **≥4.1x forward EV/sales** (vs 1.7x today and ~5.5x at the Dec-2025 own-history peak). At base revenue (2028E $575M) the required multiple is ≥4.9x.
   - (b) **A strategic takeout at ≥$26.25** (~$2.8B EV including RIF/term-loan claims), most plausibly before 2029 while ≥3-4 years of exclusivity remain.
   - (c) **Y3 terminal:** 2029 revenue ≥ ~$860M valued at ≥9x EBITDA, or ≥ ~$1.1B at 7x.
3. **No dilutive financing** around the **12/31/2028 RIF true-up and 2/1/2029 term-loan balloon**. Gross margin must hold ≥78% despite the fulfillment-cost creep, and the Takeda milestones must not crowd out FCF.
4. **Tegoprazan must not trigger a price war** on gross-to-net (currently 55-59%).

---

## 6. Probabilities

**Scenario weights:** Bear 0.45 / Base 0.44 / Bull 0.11 (sum = 1.00).
- **Bear 0.45** reflects my judgement of ~45% that the GAIN extension for tablets is lost or carved out, based on:
  - FDA's docket explicitly asking about an H. pylori carve-out (RAPS 2026-12-04);
  - AAM's support for BDR;
  - a second ANDA filer joining.

  Against that:
  - FDA's own 2025 grant after a full citizen-petition process;
  - PhRMA's support for Phathom.
- **Bull 0.11** is ~20% of the upheld branch. It requires revenue ≥ $1B by 2030, against consensus FY27 of $488M (high estimate $543M) and a guidance cut in 2026.

**Outside-view anchor** (05_calibration/base_rates.json): for the $150M-1B start-cap bucket, which fits PHAT at ~$0.43-0.47B, P(touch ≥5x within 60 months) is 3.7%-11.3% across 7 windows (median ~9%). The $150M-5B "typical" figure is ~6%. Both are survivor-biased upward. **Anchor: 7%.**

**P5_touch adjustment chain:**
7% (anchor)
→ ×1.4 = 9.8%. **High dispersion and a binary legal catalyst:** IBKR implied volatility is 78.9%; a lognormal martingale with that vol gives a 13.4% 5-year touch-5x probability, which I treat as an upper bound because vol should fall as the company matures.
→ ×1.2 = 11.8%. **Verified recent precedent and fundamental momentum:** the stock traded at $18.31 (3.5x P0) within the past 52 weeks, when exclusivity looked secure; revenue is +71% YoY; Q3 operations were at breakeven; consensus FY27 revenue is +55%.
→ ×0.5 = **5.9%**. **Structural ceiling:**
  - LOE ≤ May/Nov-2032 even in the win case (Orange Book);
  - ~45% odds of an adverse ruling that makes the equity ≈ 0;
  - $692M of undiscounted term-loan and RIF claims, with the $275M RIF minimum due 12/31/2028;
  - a win-case DCF of only ~$5-11/share at end-2027, below the ≥4.1x forward-sales re-rating a touch would need.

**Cross-check by scenario tree:** P(touch | bull) 0.35 × 0.11 + P(touch | base) 0.05 × 0.44 + 0 × 0.45 = **6.05%**. → **P5_touch = 0.06.**

**P5_terminal** (price ≥ $26.25 on 2031-12-09):
- The anchor is ~3%: the $150M-1B bucket terminal-≥5x is 1.3%-7.4%, haircut for survivorship.
- At Dec-2031, even the bull case is ≤11 months from LOE and models at 3.1x.
- 5x terminal needs business development to create durable value beyond VOQUEZNA: P | bull ≈ 0.07 and P | base ≈ 0.005.
- Tree: 0.11 × 0.07 + 0.44 × 0.005 = 0.0099. → **P5_terminal = 0.01**, which is ≤ P(bull) = 0.11 and ≤ P5_touch.

**P10_touch:**
- The anchor is ~1.5%: the $150M-1B 10x-touch range is 0.45%-3.15%.
- Multipliers: ×1.4 (vol) × 1.2 × 0.2 (needs ≥7.5x forward EV/sales or a ~$5B takeout for a ≤5-year-exclusivity asset).
- That gives ≈ 0.5%. Tree: 0.11 × 0.04 + 0.44 × 0.002 ≈ 0.53%. → **P10_touch = 0.005**, which is ≤ P5_touch.

**CIO bar (P5_touch > 50%): NOT MET by a wide margin.**

---

## 7. Variant perception

**Consensus** (yfinance, 2026-12-09):
- 10 analysts: 2 Strong Buy, 8 Buy, 1 Hold.
- Mean target $19.65, median $21.50, range $7.50-$29.00.
- FY26 revenue $315.0M; FY27 revenue $488.0M (range $435-543M).
- FY27 normalized EPS $0.90.

Many targets look stale relative to the October litigation. Dated target changes found:
- Leerink initiated at Market Perform, $10 (2026-09-09, Stocktwits).
- Barclays cut to $14 (2026-08-17) and Guggenheim cut to $22 (2026-07-31), both via a Benzinga quote-page summary in search results. I did not open the primary notes, so these are treated as UNVERIFIED in detail.

**Bull variant (what the market may miss):**
1. At ~1.7x FY27 consensus EV/sales, the price embeds a high probability of early generics. Even a loss is not a 2027 cliff, because the Orange Book DS and DP patents run to 4/10/2030 and 8/11/2030.
2. The positive EoE Phase 2 (2026-11-30) is underappreciated as a route to **pediatric exclusivity** (+6 months on all patents and exclusivities), not just as a new indication.
3. Operating leverage is real: Q3-26 incremental margin was 43%, and opex guidance of $235-245M is roughly flat against +50% revenue growth into 2027.

**Bear variant (what bullish consensus misses; I think this is the stronger variant):**
1. **The RIF is hard debt, not a contingent royalty.** The 200% minimum by 2037 and the 100% minimum by 12/31/2028 mean ~$514M is owed regardless of sales. Stage-1 and yfinance-style EVs that omit or understate it overstate the equity cushion. With TL + RIF at $692M undiscounted against $185M of cash, the equity is a levered option on the litigation.
2. **Even the win case has a 2032 LOE wall.** The sell-side targets of $19.65-21.50 imply ~$1.8-2.0B of equity for ≤5.4 years of exclusivity. That is far above my win-case DCF (~$5-11/share at end-2027) and the peer EV/EBITDA band of 4.3-7.2x.
3. **Gross-margin creep:** non-royalty COGS went from 2.4% to 11.6% of revenue, and net revenue per prescription is drifting down ($229 → $223) as the cash-pay/BlinkRx channel grows.
4. **FDA's own docket questions** suggest the agency is open to a carve-out. With no Chevron deference, courts will read the statute afresh. That is a legal-context judgement, not a verified figure.

---

## 8. Data gaps and UNVERIFIED items
- RIF royalty step-down tiers and annual thresholds: UNVERIFIED. I modeled 8.0%; the 9M-26 effective rate was 8.75%. Whether the 2028 true-up counts toward the 200% cap is assumed yes, UNVERIFIED.
- Takeda sales-milestone tiers (up to $250M): UNVERIFIED. The amounts and timing in the model are assumptions.
- Option strike distribution: UNVERIFIED. TSM net shares estimated at 0.8M (bound 0-1.55M). Terms of 16,446 non-Hercules, non-pre-funded warrants: UNVERIFIED.
- BDR v. FDA briefing schedule and decision timing; FDA's post-docket action: UNVERIFIED.
- Tegoprazan PDUFA date: company and press statements say Jan/Q1-2027, but no FDA confirmation (UNVERIFIED).
- The Q3-26 earnings call transcript was not retrieved. Call commentary (2027 opex vs revenue growth, one-time manufacturing charges) comes from secondary summaries (finviz) and is UNVERIFIED verbatim.
- The cause of the +22% move on 2026-11-24 is unknown.
- The hiring trend after Dec-2025 and patient/physician reviews: UNVERIFIED.
- Whether the 607-day PTE on US 7,977,488 is enforceable against tablet generics (the 10-K flags uncertainty; the Orange Book lists 4/10/2030 for the tablets).
- The Q4-26 cash roll-forward is a model estimate. Cash taxes beyond NOLs and Sec. 382 limits are unanalyzed (UNVERIFIED).
- Analyst target-change details (Barclays, Guggenheim) come from search-result summaries, not primary notes.
- The base rates are survivor-biased upward, so probabilities built on them are generous.

---

## 9. Sources
- IBKR `get_price_snapshot`, conid 389073036 (SMART, REALTIME): last $5.25, ts 2026-12-09 18:22:33 UTC; misc_statistics (52-week high $18.31, low $4.585); implied_vol_underlying 0.789.
- SEC 10-Q Q3-2026, accn **0001193125-26-436961**, filed 2026-10-29: https://www.sec.gov/Archives/edgar/data/1783183/000119312526436961/phat-20260930.htm
- SEC 8-K + Ex-99.1, Q3-2026 results, accn **0001193125-26-436959** (2026-10-29): https://www.sec.gov/Archives/edgar/data/1783183/000119312526436959/d180192dex991.htm
- SEC 8-K + Ex-99.1, Q2-2026 results and guidance cut, accn **0001193125-26-324865** (2026-07-30): https://www.sec.gov/Archives/edgar/data/1783183/000119312526324865/d114879dex991.htm
- SEC 10-K FY2025, accn **0001193125-26-073379** (2026-02-26): https://www.sec.gov/Archives/edgar/data/1783183/000119312526073379/phat-20251231.htm
- SEC 8-K BDR lawsuit, accn 0001193125-26-430621 (2026-10-23); 8-K FDA docket, accn 0001193125-26-430977 (2026-10-26); 8-K EoE Phase 2, accn 0001193125-26-480842 (2026-11-30); 8-K NERD-302 start, accn 0001193125-26-407696 (2026-09-29); 8-K EoE enrollment, accn 0001193125-26-278533 (2026-06-23); 8-K PAO resignation, accn 0001193125-26-467065 (2026-11-18); 8-K PAO appointment, accn 0001193125-26-488369 (2026-12-04).
- SEC Schedule 13D/A (Frazier, Amendment 12), accn 0001231919-26-001523 (2026-11-02).
- SEC XBRL companyfacts / Stage-1 pack `01_screen/data/shortlist_enriched/PHAT.json` (quarterly series, fetched 2026-12-09).
- FDA Orange Book, NDA 215151 product 001 patents and exclusivities (fetched 2026-12-09): https://www.accessdata.fda.gov/scripts/cder/ob/patent_info.cfm?Product_No=001&Appl_No=215151&Appl_type=N
- RAPS, "Brand-name drugmakers, generic drugmakers at odds over Voquenza exclusivity" (2026-12-04): https://www.raps.org/resource/brand-name-drugmakers-generic-drugmakers-at-odds-over-voquenza-exclusivity.html
- Sebela tegoprazan NDA submission (2026-01-12): https://www.prnewswire.com/news-releases/sebela-pharmaceuticals-announces-submission-of-new-drug-application-to-fda-for-tegoprazan-for-the-treatment-of-gastroesophageal-reflux-disease-302657918.html ; https://www.hcplive.com/view/tegoprazan-nda-seeks-fda-approval-for-3-gerd-indications
- Finviz / Earnings Whispers Q3-26 review (2026-10-29): https://finviz.com/news/411751/phathom-misses-on-a-decelerating-quarter-as-cash-flow-progress-collides-with-a-new-voquezna-exclusivity-overhang
- Stocktwits, Leerink initiation and CEO comments (2026-09-09): https://stocktwits.com/news-articles/Markets/Equity/phat-stock-falls-7-as-leerink-sees-little-near-term-upside-ceo-plays-down-upcoming-rival/cZt7al5RJzt
- Analyst target-change search results (Benzinga/TipRanks summaries; not primary): https://www.tipranks.com/news/the-fly/phathom-pharmaceuticals-price-target-lowered-to-22-from-30-at-guggenheim
- DrugPatentWatch VOQUEZNA profile (Orange Book patent numbers cross-check, updated 2026-06-24): https://www.drugpatentwatch.com/p/tradename/VOQUEZNA
- yfinance (2026-12-09 ~18:30 UTC): PHAT `analyst_price_targets`, `revenue_estimate`, `earnings_estimate`, `recommendations_summary`, `info`; daily history 2025-11-01 → 2026-12-09; peer `info` for HRMY, SUPN, COLL, ANIP, ARDX, CORT, AMRX (18:34 UTC).
- Calibration: `05_calibration/base_rates.json` (computed 2026-12-09).
