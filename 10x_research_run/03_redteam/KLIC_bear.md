# KLIC: Stage-3 Short-Seller Red-Team

## 0. Header and reference price

| Field | Value |
|---|---|
| Ticker | KLIC (Nasdaq), Kulicke and Soffa Industries, Inc. CIK 56978; IBKR conid 270963. FY ends on the Saturday closest to Sep 30. |
| **P0** | **$57.87**: IBKR `get_price_snapshot` last, SMART, status REALTIME, ts 1796845289 = **2026-12-09 19:41:29 UTC**. Bid/ask $57.76/$57.97; prior close $58.95. IBKR misc stats: 52-week open $47.66, 52-week high $135.80, 13-week low $52.99. IBKR 30-day historical vol 93.3%; implied vol (underlying) 66.9%. Cross-check: yfinance last close $57.84 on 2026-12-09. |
| 5x / 10x | **$289.35 / $578.70**. At 54.37M fully diluted shares (Section 2) that is a **$15.7B / $31.5B** market cap, against $3.15B today. |
| Bull P0 | $57.98 at 18:03 UTC. My P0 is 0.2% lower, which is immaterial. Rebased to $57.87, the bull's base-case Y5 multiple is ~2.50x (bull: 2.53x). |
| **Verdict** | **KILL** for the 5-10x mandate. Corrected base-case Y5 is **1.60x** P0 (range 1.23-1.85x at 7-12x EV/EBIT). P5_touch **2.1%** (bull: 4%), P5_terminal **0.7%** (bull: 1.5%), P10_touch **0.3%** (bull: 0.5%). |

**Process and limits (disclosed):**
- The shared WebSearch budget for this run was **exhausted on my first query**: a search for the identity of "Haoseng Industrial", KLIC's new largest customer, returned no results. I ran **no new web searches**.
- Instead I re-verified the bull's key management quotes by fetching the primary URL it cited: the EarningsWhispers Q4 FY26 call transcript, fetched 2026-12-09.
- Everything else comes from SEC EDGAR, which I pulled myself on 2026-12-09:
  - 10-K FY26, accn 0000056978-26-000040;
  - 10-K FY25, accn 0000056978-25-000081;
  - 10-K FY22, accn 0000056978-22-000136;
  - 10-K/A FY22, accn 0000056978-23-000103;
  - NT 10-Q, accn 0000056978-18-000047;
  - CORRESP of 2026-03-19, accn 0000056978-26-000016;
  - 8-Ks of 2026-08-17 (CEO hire) and 2026-10-14 (bonus plan);
  - Q4 FY26 Ex-99.1;
  - submissions JSON and XBRL companyfacts.
- Market data comes from IBKR and yfinance 1.8, both fetched 2026-12-09.
- These items are **UNVERIFIED**:
  - who Haoseng Industrial is: an OSAT, a distributor or a trading company;
  - TCB-only revenue (inside Advanced Solutions);
  - TCB market share;
  - Hanwha Precision Machinery's financials.

---

## 1. Accounting and quality of earnings

**Bottom line:** I found no fraud and no going-concern issue, and current controls are clean. But the FY26 earnings print rests on concentrated, slow-paying Chinese receivables, a reserve release and a peak-cycle backlog. The company also has a history of control lapses.

### 1a. Receivables: two Chinese OSATs carry 216-266 days of sales outstanding

The blended DSO looks stable, but it hides a two-customer skew. The calculation (10-K FY26 Note 16 concentration tables x XBRL AR and revenue):

| FY26 | AR $M | Revenue $M | AR / annual revenue | Implied annual DSO |
|---|---|---|---|---|
| Haoseng Industrial (32.6% of AR, 16.1% of revenue) | 138.6 | 190.5 | 73% | **266 days** |
| Tianshui Huatian (22.2% of AR, 13.5% of revenue) | 94.4 | 159.7 | 59% | **216 days** |
| All other customers | 192.2 | 832.8 | 23% | 84 days |
| **Total** | **425.2** | **1,182.9** | 36% | 131 (annual basis) / 94 (Q4 x 91) |

- **Allowance for doubtful accounts is $0** on $425.2M of AR (XBRL `AllowanceForDoubtfulAccountsReceivableCurrent` = 0; 10-K Schedule II). That is aggressive for $233M owed by two China-based customers.
  - The $233M equals 45% of cash plus short-term investments and 24% of book equity ($982.0M).
- **Haoseng was below 10% of revenue in FY25 and is now the largest customer.**
  - Its identity is UNVERIFIED (search budget exhausted).
  - If it is a trading company or distributor rather than an end-user OSAT, sell-in vs sell-through becomes a live risk.
- **Mitigant:** this looks structural, not new. Huatian carried a similar ~259-day ratio in FY25 (30.3% of $183.5M AR against 12.0% of $654.1M revenue, 10-K FY25).
  - In the last down-cycle, AR liquidated from $431.6M (Jan 2022) to $158.6M (Sep 2023) (XBRL), with no allowance build.
  - So this is a **credit-concentration flag, not a fabrication signal.**

The blended quarterly DSO trend (XBRL `AccountsNotesAndLoansReceivableNetCurrent` / quarterly `Revenues` x 91) independently confirms the bull's figures:

| Quarter end | Revenue $M | AR $M | DSO | Inventory $M | DIO |
|---|---|---|---|---|---|
| 2025-10-04 | 177.6 | 183.5 | 94 | 160.2 | 151 |
| 2026-01-03 | 199.6 | 215.8 | 98 | 176.5 | 160 |
| 2026-04-04 | 242.6 | 255.6 | 96 | 206.3 | 153 |
| 2026-07-04 | 330.4 | 329.5 | 91 | 227.1 | 120 |
| 2026-10-03 | 410.3 | 425.2 | 94 | 237.5 | 101 |

### 1b. Cash conversion: a year of record earnings left net cash flat

- **OCF/NI.** FY26 operating cash flow was $71.9M against net income of $182.6M (**39%**). FCF was $50.1M (27% of NI). Source: XBRL annual.
- **Net cash went nowhere over a full cycle.** Cash plus short-term investments (XBRL):
  - $530.1M at FY20 end;
  - $739.8M at FY21;
  - $775.5M at FY22;
  - $759.4M at FY23;
  - $577.1M at FY24;
  - $510.7M at FY25;
  - **$517.0M at FY26.**
- **Where FY20-FY26 cash went.** Cumulative FY21-FY26:
  - net income $971.7M;
  - FCF $933.6M;
  - buybacks $619.3M (XBRL `PaymentsForRepurchaseOfCommonStock`);
  - dividends of roughly $245M (XBRL through FY24 plus $0.82/share after that).
  - Through-cycle FCF averaged **$156M/yr**. The bull's base case needs ~$290M/yr (Section 5).

### 1c. Inventory: reserve release, and purchase commitments that tripled

- **Reserve release.**
  - The inventory reserve fell from $70.5M to $60.6M in FY26: additions of $9.9M, and $19.8M of "sale or scrap of previously reserved inventory" (10-K Schedule II).
  - Over the same year gross inventory rose from $230.7M to $298.2M.
  - Reserve coverage therefore fell from **30.6% to 20.3%** of gross inventory (XBRL `InventoryValuationReserves` / `InventoryGross`).
  - Any sale of fully reserved inventory carries zero cost and flatters gross margin. The 10-K does not split sale vs scrap, so the FY26 gross-margin benefit is **UNVERIFIED**.
  - The auditor flagged the excess and obsolete raw-material reserve as a **critical audit matter** (PwC Singapore, 10-K p.49).
- **Inventory purchase obligations.** These were **$608.7M at FY26, against $177.3M at FY25 (3.4x)**, $607.2M of it due within one year (10-K FY26 and FY25 Item 7 tables).
  - They equal **84% of the $720.3M backlog.**
  - KLIC's own orders are "a portion ... non-cancellable".
  - Its customers' orders are, in a majority of cases, cancellable "with limited or no penalties" (10-K Item 1, Backlog).
  - That asymmetry is how semicap down-cycles turn into write-downs. KLIC took a $57.3M inventory write-down in FY24 (XBRL `InventoryWriteDown`) and a further $44.0M of reserve additions in FY25 (Schedule II).

### 1d. GAAP vs adjusted, SBC and recurring "one-offs"

- **FY26 adjustments are small and clean.** The non-GAAP add-backs total ~$32.0M pre-tax (Ex-99.1, Q4 FY26):
  - SBC $26.9M (2.3% of revenue);
  - amortization $1.2M;
  - restructuring $3.2M;
  - impairment $0.9M;
  - escrow gain -$0.3M.
- **EBITDA.** GAAP EBITDA (operating income plus D&A) is $227.6M. The company publishes no "adjusted EBITDA", so there is no EBITDA-inflation issue.
- **But "non-recurring" items recur.** In FY23-FY26:
  - asset impairments $106.7M;
  - goodwill impairments $29.0M (FY23 $9.8M, FY25 $19.2M);
  - an FY24 inventory write-down of $57.3M (all XBRL);
  - against a one-time **$71.1M Project W reimbursement gain** in FY25 (10-K Note 15 footnote 2).
- **Those charges exceed the profit.** Cumulative FY23-FY26 GAAP operating income was only **$155.5M**, less than the up-to-~$193M of impairments and write-downs. The XBRL tags may partly overlap; even the $106.7M of asset impairments alone is about two-thirds of that operating income.
- **Diversification bets have failed before.** These charges came from failed diversification projects: Project W (advanced display) and the cessation of the EA equipment business.
  - That track record matters because the bull case is another diversification bet (Advanced Solutions / TCB).
  - Advanced Solutions lost $155.4M in FY24, about $23M in FY25 excluding the reimbursement, and $38.4M in FY26 (10-K segment note).

### 1e. Capitalized costs, related parties, tax

- **No capitalized software and no material contract assets.** No XBRL tag or 10-K disclosure exists for either; the contract-asset policy exists, but no balance is reported.
- **Capex.** FY26 capex of $21.8M includes $17.1M in Advanced Solutions, which is the Singapore floor (10-K segment capex table).
- **Related parties.** "Related part[y]" has zero hits in the 10-K. The CEO 8-K (2026-08-17) affirms there are no related-party transactions.
- **Tax rate floor has risen.** The Singapore tax incentive **expired in January 2025** (10-K Note 14). It had cut the FY25 tax provision by $10.7M.
  - The FY26 ETR was 21.1% and management guides ">20%".
  - Undistributed foreign earnings are not indefinitely reinvested.
  - There is no tax tailwind left.

### 1f. Controls history and SEC scrutiny

- **Current status is clean.** ICFR is effective at 2026-10-03, with no going-concern language. PwC Singapore has been the auditor since 2011, so there has been no auditor change.
- **The history is not clean:**
  1. **2018 non-reliance.** The NT 10-Q (2018-05-10) disclosed an internal investigation into "unauthorized transactions by a senior finance employee". The FY2017 financials "can no longer be relied upon due to the misstated warranty accruals". This was followed by a 10-K/A and 10-Q/A on 2018-05-31.
  2. **2023 material weakness.** The 10-K/A for FY22 (2023-08-08) followed SEC comment letters. Management "identified a material weakness related to the Company's segment reporting" and concluded ICFR was not effective as of 2022-10-01.
  3. **2026 SEC comment letter** (CORRESP 2026-03-19, signed by the CFO as interim CEO). Staff challenged:
     - a **negative SG&A** in the Advanced Solutions segment;
     - the absence of segment operating-income discussion in MD&A;
     - unquantified revenue drivers.
     The company's response disclosed that **Advanced Solutions Q1 FY26 revenue fell $10.9M (-38.9%) YoY** on lower LED sales.
- **Why it matters.** The segment that carries the entire bull optionality is the one whose reporting the SEC has questioned twice.
  - Its $112.7M of FY26 revenue mixes TCB with legacy LED/die-attach.
  - TCB-only revenue is **UNVERIFIED**.

### 1g. Incentives and insider behavior

- **Bonus metrics changed.** The FY27 bonus plan (8-K 2026-10-14) replaced Net Income/Operating Margin with **Operating Profit and Gross Margin** and added discretionary business-unit scorecards. That is easier to hit late in an up-cycle.
- **Insiders sold into the rally.** EDGAR shows **16 Form 144 notices** from Dec 2025 to Jun 2026, six of them in May-Jun 2026 near the $100-135 peak.
  - The Stage-1 data shows zero open-market insider buyers in the last 6 months (shortlist.json `insider_open_mkt_buyers_6m` = 0).
  - Dollar amounts were not pulled (UNVERIFIED).

---

## 2. Dilution and capital-structure traps

**Bottom line:** there are no classic dilution traps. The trap is capital allocation and off-balance-sheet purchase commitments.

| Item | Finding | Source |
|---|---|---|
| ATM / shelf (S-3, 424B5) | **None.** No S-3, S-3ASR or 424B form appears in EDGAR submissions back to 2014-10 (form list: 10-K, 10-Q, 8-K, S-8, 144, SD, CORRESP...). | submissions JSON, 2026-12-09 |
| Convertibles / warrants / preferred | **None.** Preferred: 5M authorized, 0 issued (XBRL). No convertible or warrant tags or disclosure. | XBRL; 10-K Notes 10-11 |
| Debt | **$0 funded.** A $10M bank-guarantee facility; interest expense $0.15M (FY26). Stage-1 flag `DEBT_TAGS_ABSENT_ASSUMED_0` is confirmed benign. | 10-K Note 10; XBRL |
| Leases | $38.5M operating lease liability | XBRL |
| **Off-balance-sheet** | **$608.7M inventory purchase obligations** (1.18x cash+STI), partly non-cancellable | 10-K Item 7 |
| Basic shares | 51.92M (2025-10-04), then 52.30M (2026-10-03), then **52.88M (2026-11-13 cover)**: **+1.85% in 13 months**, including +0.58M in the 6 weeks after FY-end from October RSU vesting | XBRL `CommonStockSharesOutstanding`; dei cover |
| Buybacks | Collapsed from $281.3M (FY22), $150.8M (FY24) and $97.1M (FY25) to **$10.5M (FY26)**. Q4 FY26 buys were 35K shares at $84-96, near the top. $223.3M authorization remains. | XBRL; 10-K Item 5 |
| RSU / PSU overhang | 1,080K time-based RSUs; 410K relative-TSR PSUs at target (0-200%); 0 Growth PSUs; 3.3M shares available under the plan (6.2% of basic) | 10-K Note 11 |
| New CEO | $14.0M one-time new-hire award (50% RSU / 50% PSU) plus a $6.0M/yr target annual award. That is ~0.35M shares at P0 for the first year alone. | 8-K 2026-08-17 |
| **Fully diluted shares** | **54.37M** = 52.883 + 1.080 + 0.410 at target; **54.78M** at 200% PSU vesting. This slightly double-counts the October vesting, so ~54.0-54.4M is the realistic range. | derived |
| Market cap / EV at P0 | $3,060M basic / **$3,146M FD**; EV = $3,146M - $517.0M = **$2,629M** | derived |

**The real capital-structure risks:**
1. **Cycle-top M&A.** Management said on the Q4 call:
   - "we're open to a transaction that makes sense" (CFO Lester Wong);
   - "if the right opportunity shows up, we wouldn't be shy to do it" (CEO Raj Talluri).
   - That came from a new CEO (from Enovix, effective 2026-09-01) holding $517M of cash at peak sector valuations, in a company whose last two diversification bets were written off (Section 1d).
2. **Gross dilution of about 0.9%/yr.** SBC runs at $26.9M/yr (≈0.46M shares/yr at P0). Merely holding the share count flat needs ~$27M/yr of buybacks. FY26 bought back only $10.5M.
3. **Purchase commitments act like quasi-debt in a down-cycle.**

---

## 3. Competitive and margin-compression risk

### 3a. FY26 was a China ball-bonder capacity build, not an AI franchise

- **China drove the growth.**
  - China destination sales were **$795.4M = 67.2%** of FY26 revenue, against $363.6M in FY25 (10-K Note 15, geographic table).
  - China added **$431.8M = 81.6% of the $528.9M revenue increase.**
  - Customers *headquartered* in China were 56.3% (53.5% in FY25).
- **Ball Bonding drove it by segment.** Ball Bonding was $768.0M against $293.0M, contributing **+$475.0M of the +$528.9M** (10-K Note 15).
  - Its segment margin rose from 28.8% to **39.5%**.
  - That is volume leverage, not a structural shift.
- **Concentration rose.**
  - Top-10 customers were 64.5% of revenue, against 54.8% in FY25 and 49.1% in FY22.
  - A **new** customer, Haoseng, went from below 10% to 16.1%.
- **The tell-tale signs of a capacity-add cycle:**
  - Utilization is "around 93%" in China and ~90% overall (CFO, Q4 FY26 call, via the EarningsWhispers transcript fetched 2026-12-09).
  - Lead times are stretched.
  - Purchase obligations are 3.4x the prior year.
  - Management concedes "the second half, I think the visibility is not as good" (CFO) and "Yes, it is cyclical ... it's just nature of the beast" (CEO).

### 3b. Backlog is not protection: the FY21 backlog was bigger and preceded a 51% collapse

| Fiscal year-end | Backlog | Revenue that FY | Revenue next FY | Revenue FY+2 |
|---|---|---|---|---|
| FY21 (2021-10-02) | **$787.2M** | $1,517.7M | $1,503.6M | **$742.5M (-51%)** |
| FY22 (2022-10-01) | $510.1M | $1,503.6M | $742.5M | $706.2M |
| FY25 (2025-10-04) | $245.3M | $654.1M | $1,182.9M | n/a |
| **FY26 (2026-10-03)** | **$720.3M** | $1,182.9M | consensus $1.69B | consensus $1.56B (range $1.07-1.815B) |

Sources: backlog from 10-K FY22, FY25 and FY26 Item 1; revenue from XBRL; consensus from yfinance `revenue_estimate` (3 analysts, 2026-12-09).

### 3c. KLIC's long-run revenue barely grows trough to trough

Annual revenue in $M (XBRL `Revenues` / `SalesRevenueNet`):

| Fiscal year | Revenue $M | Fiscal year | Revenue $M |
|---|---|---|---|
| FY10 | 763 | FY18 | 889 |
| FY11 | 830 | FY19 | 540 |
| FY12 | 791 | FY20 | 623 |
| FY13 | 535 | FY21 | 1,518 |
| FY14 | 569 | FY22 | 1,504 |
| FY15 | 536 | FY23 | 742 |
| FY16 | 627 | FY24 | 706 |
| FY17 | 809 | FY25 | 654 |
| | | FY26 | 1,183 |

- **Trough-to-trough CAGR (FY15 to FY25) is 2.0%/yr.**
- **Every 5-year window since FY10 contains a revenue drop of at least 32%:** FY13 -32%, FY19 -39%, FY23 -51%.
- **Peak-cycle margins.**
  - FY26 gross margin of 48.4% is already near the FY22 peak of 49.8% (FY21: 45.9%).
  - GAAP opex is structurally higher: $360.8M in FY26 against $278.2M in FY22.
  - The Q1 FY27 GAAP opex guide is $98.9M/qtr, or about $396M annualized (Ex-99.1).
  - The next trough therefore lands on a higher fixed-cost base than FY23, when operating income was only $39.4M on $742M of revenue.

### 3d. Named competitors: KLIC is the smallest, lowest-margin player in the TCB fight

Competitors named in the 10-K (FY26 Item 1):
- **Equipment:** ASM Pacific Technology, Hesse, Han's Laser, BESI, Hanwha Precision Machinery, Hanmi Semiconductor, Nordson.
- **Consumables:** PECO, Disco, Small Precision Tools, Chaozhou Three-Circle.

Peer data is from yfinance `info` (2026-12-09), converted at yfinance FX rates of 2026-12-09 (EURUSD 1.0861, KRW 1320.41, HKD 7.8281, CNY 6.6739):

| Company | Arena | TTM revenue (USD) | Gross margin | Operating margin | EV/EBITDA | Note |
|---|---|---|---|---|---|---|
| **KLIC Advanced Solutions** (segment) | TCB, die attach, LED | **$112.7M** | **44.4% (from 58.0%)** | **-34%** | n/a | 10-K: GM fell on "less favorable product mix" |
| BESI (BESI.AS) | Hybrid bonding, TCB | ~$961M | 64.7% | 40.5% | 29.9x | 8.5x KLIC AS revenue |
| Hanmi (042700.KS) | HBM TCB incumbent | ~$429M | 60.1% | 45.4% | 60.0x | |
| ASMPT (0522.HK) | Wire bond **and** TCB | ~$2,296M (+43% YoY) | 40.4% | 12.2% | 13.1x; EV/S 1.9x | The upcycle is industry-wide, not KLIC share gain |
| Han's Laser (002008.SZ) | Chinese domestic equipment | ~$4,124M (+58% YoY) | 34.6% | 14.0% | 12.4x | A localization threat inside KLIC's 67%-China revenue base |
| Hanwha Precision Machinery | HBM TCB | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | Named in the 10-K |

**Interpretation:**
- **No pricing power yet.** KLIC's TCB business is a sub-scale entrant whose gross margin is *falling*, while the incumbents earn 60-65% gross margins.
- **No named win.** The CEO named no HBM or logic TCB customer; he referred only to "a leading memory customer" (transcript).
- **Hybrid bonding has slipped.** It is now "first hybrid system for a customer evaluation in fiscal 2027."
- **Even the bull concedes the market agrees.** In the bull's words, the valuation gap "tells you the market does not see KLIC as a share winner in HBM TCB."
- **Substitution risk.** The 10-K risk factors warn that the industry "may ... shift a significant part of its volume into alternative packaging technologies which do not employ our products".
- **Export controls.** Advanced-packaging products are subject to the EAR.

### 3e. Sector tape

Since the June 2026 peak (yfinance, through 2026-12-09):

| Ticker | Drawdown from June 2026 peak |
|---|---|
| SMH | -36% |
| BESI | -58% |
| Hanmi | -53% |
| AMAT | -56% |
| KLIC | -57% |

- The KLIC de-rating is sector-wide, so the stock does not look idiosyncratically cheap.
- The multiple expansion the bull case needs would have to come from a **second** AI-semicap mania bigger than the first. KLIC's 5x price ($289) is **2.1x its June 2026 mania high** ($135.80).
- The stock fell **-11.2% on 2026-11-20**, right after the record Q4 print and $720M backlog. The market is already discounting the cycle.

---

## 4. Pre-mortem (written December 2031): KLIC fell 75% to ~$14.50

*Hypothetical narrative of the failure path, constructed from the verified 2026 risk factors above.*

1. **1H FY27 (Oct 2026-Mar 2027): the print looked fine.** Q1 and Q2 FY27 revenue came in near the $410M guide. Haoseng and Huatian were still taking deliveries against the $720M backlog.
   - Warning signs were visible but ignored: AR from the two customers kept climbing past $250M with a zero allowance, and inventory plus purchase obligations sat above $800M.
2. **2H FY27: the China OSATs finished their ball-bonder capacity build.** Utilization fell from 93% to the low 80s as consumer and auto demand stayed soft.
   - Orders were deferred "with limited or no penalties" (exactly as the 10-K warned).
   - The Q3 FY27 guide dropped to ~$330M; the stock went from ~$60 to ~$40.
   - FY27 year-end backlog fell to ~$300M, a repeat of the FY21-to-FY23 sequence.
3. **FY28: revenue fell ~45% to ~$900M** (FY23 was -51%).
   - With GAAP opex near $390M, the company swung to a GAAP operating loss.
   - Non-cancellable portions of the $608.7M FY26 purchase commitments became excess inventory. KLIC took $80-100M of write-downs, a larger version of the FY24 and FY25 charges.
   - Haoseng, which turned out to be a regional trading intermediary, stretched payments. KLIC booked its first material bad-debt provision against China AR.
4. **TCB never became the second engine.**
   - Advanced Solutions reached ~$170M in FY27, inside the $150-200M target, which was celebrated. It then stalled.
   - HBM TCB stayed with Hanmi and Hanwha. Logic chip-on-substrate went to ASMPT and BESI.
   - Panel-level stayed in "evaluation", and the hybrid bonder never passed qualification.
   - The Singapore floor, built for ~$500M of capacity, ran at under 40% utilization, and the segment kept losing $30-40M a year.
5. **Capital allocation made it worse.** In FY28, the new CEO used ~$450M of cash plus a term loan to buy a hybrid-bonding / advanced-dispense business near the top of AI valuations, consistent with "we wouldn't be shy". Goodwill was impaired 18 months later.
   - Buybacks stopped to "preserve flexibility", and SBC kept adding ~1%/yr.
   - Net cash fell from $517M to under $100M.
6. **China localization delivered the final blow.** A new BIS rule widened EAR controls on advanced-packaging tools, and Beijing pushed OSATs toward domestic bonders (Han's Laser and others).
   - KLIC's China share in ball bonding, 67% of its revenue base in 2026, eroded structurally rather than cyclically.
7. **Valuation.** With trough revenue of ~$850M, near-zero GAAP EBIT, under $100M of net cash and a broken AI narrative, the stock traded at ~0.9x EV/Sales, about $14.50.
   - The 2026 bull thesis had needed "no down-cycle + $1.5B TCB + 22x EV/EBIT". It got the down-cycle, ~$0.2B of TCB and 0.9x sales.

**Root cause:** buying a cyclical at peak revenue (FY27 consensus $1.69B, above every prior peak) on the theory that "this time it's secular". KLIC had disproved that theory in FY2001, FY2013, FY2019 and FY2023.

---

## 5. Bull math audit

| # | Bull assumption | Problem (verified evidence) | Correction |
|---|---|---|---|
| 1 | **Base exit 12x EV/EBIT on FY31 EBIT of $525M** (25% OPM on $2.1B) | This double-counts the peak. FY31 revenue of $2.1B is +40% above the all-time peak (FY21-22 ~$1.5B), and 25% OPM is near-peak. Yet the multiple is set **above** what the market paid at prior peaks: **7.2x EV/EBIT at FY21-end and 3.4x at FY22-end** (my calc: FY-end price x diluted WASO minus cash+STI, XBRL). | Use **10x** on an upper-mid-cycle FY31, or ~7x if FY31 is a peak. |
| 2 | **Base revenue path** 1.70 / 1.50 / 1.65 / 1.90 / **2.10B** (only -12% in FY28, then new highs) | Every 5-year window since FY10 had a drop of 32% or more (FY13, FY19, FY23). Trough-to-trough CAGR is 2.0%/yr (FY15 to FY25). $2.1B implies a **12.2%/yr** CAGR from an up-cycle FY26 base. Consensus FY28 is already $1.56B (low $1.07B). | 1.69 / 1.30 / 1.25 / 1.50 / **1.75B**. That is still generous: 8.2%/yr from FY26 and +16% above the FY21 peak. |
| 3 | **Base OPM 22% FY29 / 25% FY31** | 25% needs GM ≥48.5% while GAAP opex (~$396M run-rate per the Q1 FY27 guide) grows slower than revenue. Mix is shifting toward Advanced Solutions at a 44% GM. | 13% FY29 (trough-ish), **22% FY31** |
| 4 | **Base net cash $1.47B at FY31** (after $60M/yr buybacks and dividends) | This implies ~$290M/yr average FCF. Actual full-cycle FY21-26 FCF was **$156M/yr**. Cash+STI was $530M at FY20 and $517M at FY26: zero accumulation over a full cycle. | ~$1.19B (90% FCF/NI through-cycle; $35M/yr buybacks) |
| 5 | **Shares -0.5%/yr on $60M/yr buybacks** | FY26 buybacks were $10.5M; basic shares rose 1.85% in 13 months; the CEO's $14M + $6M/yr awards add to SBC. | Flat at 54.37M FD (buybacks merely offset SBC) |
| 6 | **Peer anchoring** (Advanced Solutions "worth today's EV" at a fraction of BESI 12.5x / Hanmi 28.5x EV/S) | Those multiples reflect 60-65% GM and 40-45% OPM incumbents. KLIC's AS has 44% GM, -34% OPM, and revenue still mixed with legacy LED. The correct comp is **ASMPT at 1.9x EV/S**, and KLIC at 2.2x TTM EV/S is already above it. | No sum-of-parts premium |
| 7 | **Bull scenario**: no down-cycle, AS at $1.5B+, 33% OPM, 22x EV/EBIT, P = 3% | That is a four-way conjunction: no down-cycle (0 of the last 3 cycles), above the all-time margin peak (31.3%), 13x AS revenue in 5 years against entrenched incumbents, and a multiple never seen on real earnings. (FY26-end 22.7x was on early-recovery EBIT.) At a still-generous 15x the bull scenario gives **6.8x**, not 9.6x. | P(bull) **1.5%** |
| 8 | **Probability chain** ended at 3.7%, "rounded up toward the own-history 4.5%" | Rounding up violates the calibration rule. The unconditional own-history rate (my calc: **5.7%** touch on monthly highs; 264 monthly starts, 2000-2021) is the wrong anchor. **All 15 of KLIC's 5x-touch start months were cyclical troughs** (Sep-02; Nov-08 to Mar-09; Apr-16 to Dec-16). FY16 is the clean example: FY16-end price $12.93 (yfinance, unadjusted) x 70.42M shares minus $548M cash+STI (XBRL) gives EV ≈ $0.36B against $627M revenue, i.e. EV/S ≈ **0.6x**, against **2.2x** today. No start within ~12 months of a revenue peak ever touched 5x. | Conditional anchor ≈ 0-1%; see Section 8 |
| 9 | "8.2x FY27 / 7.6x FY28 EPS = already discounts a down-cycle" | A low P/E on **peak** earnings is normal for KLIC: FY22-end P/E was ~5.4x and FY21-end ~10.1x (my calc). A low P/E here is the cycle signal, not a sign the down-cycle is priced in. | n/a |
| 10 | "Net cash + buyback = downside support" | Partly true: ~$9.5/share of cash+STI. But $233M of AR sits with two Chinese customers at a $0 allowance, $608.7M of purchase commitments are outstanding, and management is openly willing to do M&A. In the corrected bear case the Y5 value is ~$46 (0.79x). | n/a |

**Corrected bridge** (scratchpad `bear_bridge.py`, computed 2026-12-09):
- P0 $57.87; FD shares 54.37M; net cash $517.0M.
- Tax 21%; 3% yield on net cash; $0.82 dividend.

| Scenario (FY31 = Y5) | Revenue path FY27 to FY31 ($B) | FY31 OPM | FY31 EBIT | Net cash FY31 | Exit | Y5 price | **x P0** |
|---|---|---|---|---|---|---|---|
| Bull's base, replicated | 1.70 / 1.50 / 1.65 / 1.90 / 2.10 | 25% | $525M | $1,382M | 12x | $144.9 | 2.50x |
| **Corrected base** | 1.69 / 1.30 / 1.25 / 1.50 / 1.75 | 22% | $385M | $1,188M | **10x** (7x / 12x) | **$92.7** ($71.4 / $106.8) | **1.60x** (1.23x / 1.85x) |
| Corrected bear | 1.65 / 0.95 / 0.90 / 1.05 / 1.20 | 14% | $168M | $851M | 10x | $45.9 | 0.79x |
| Corrected bull | 1.80 / 1.70 / 2.10 / 2.50 / 3.00 | 30% | $900M | $2,041M | 15x (18x) | $285.8 ($335.5) | 4.94x (5.80x) |
| Bull's bull, at 15x instead of 22x | 1.8 / 2.1 / 2.7 / 3.3 / 3.9 | 33% | $1,287M | $2,501M | 15x | $395.1 | 6.83x |

- **Corrected base-case Year-5 multiple of P0: 1.60x** (about 1.67x including ~$4.10/share of dividends).
- **What 5x actually requires** (FY31, ~$1.3B net cash, 54.4M shares):
  - EBIT of **$963M at 15x**, i.e. ~$3.2B revenue at a 30% OPM;
  - or **$1.2B at 12x**, i.e. ~$4.0B revenue at 30%;
  - or **$722M at 20x**, i.e. ~$2.4B at 30%.
  - Every path needs ≥2.7x FY26 revenue, at or above the all-time margin peak, *and* a multiple KLIC has never sustained.

**Corrected scenario weights:** Bear 0.45, Base 0.535, Bull 0.015. Only the bull branch at ≥15x reaches 5x at Y5.

---

## 6. Verdict: **KILL** (for the 5-10x mandate)

**Justification:**
- **The math does not get there.** Even after correcting the bull's own base case, the 5-year outcome is ~1.6x (1.2-1.9x across exit multiples), squarely inside the outside-view median of 1.1-1.8x. 5x needs a four-way conjunction that KLIC has never delivered in 40 years of cycles.
- **The probability is nowhere near the bar.** P5_touch of 2.1% is ~24x below the CIO bar of >50%. No plausible new evidence in the next 2-4 quarters could close that gap. A TCB beat moves the stock 1.5-2x, not 5x.
- **It is starting at a cycle peak.** FY27 consensus revenue ($1.69B) exceeds every prior peak, and the backlog ($720M) is smaller than the FY21 backlog that preceded a -51% year.
  - The surge is 82% China-sourced, and two Chinese customers hold $233M of AR at a zero allowance.
  - Purchase commitments have tripled to $608.7M.
- **What the bear case is not:** it is not a fraud or a balance-sheet short. KLIC is net-cash, unlevered, with no ATM or converts and clean current controls.
  - The kill is on upside arithmetic and cycle position.
  - As a cyclical trade (buy at a trough of ~0.5-1x EV/S) it is a different mandate. This is **not** a buy-and-hold 5-10x.

---

## 7. Three falsifiable kill criteria (next 2-4 quarters)

These would confirm the bull thesis is dead. If none trips by the FY27 10-K (Nov 2027), re-open as Watchlist.

| # | KPI | Threshold that kills the bull thesis | Window |
|---|---|---|---|
| K1 | **Revenue trajectory and guide** (8-K Ex-99.1) | Q2 FY27 revenue (quarter ending ~2027-04-03) **< $380M**, **or** Q3 FY27 revenue guide midpoint **< $370M** (Q1 guide $410M; consensus Q2 $419M), **or** FY27 year-end backlog (10-K Item 1) **< $500M** (vs $720.3M) | Q2 print ~May 2027; backlog in the 10-K ~Nov 2027 |
| K2 | **Advanced Solutions segment scaling** (10-Q/10-K segment note) | 1H FY27 Advanced Solutions revenue **< $70M**, **or** FY27 Advanced Solutions revenue **< $150M** (low end of management's $150-200M TCB target), **or** Advanced Solutions segment operating loss in 1H FY27 **worse than -$15M** | Q1-Q2 10-Qs (Feb and May 2027); FY27 10-K (Nov 2027) |
| K3 | **Quality of the China-driven surge** (XBRL balance sheet and cash-flow statement) | Blended DSO (AR / quarterly revenue x 91) **> 110 days** at Q2 or Q3 FY27, **or** 1H FY27 operating cash flow **< 50% of 1H net income**, **or** any FY27 quarter with GAAP gross margin **< 46.5%** (guide 48.5% ±1pp), **or** any inventory write-down or purchase-commitment cancellation charge > $10M | Q1-Q3 FY27 10-Qs (Feb-Aug 2027) |

---

## 8. Adjusted probabilities and adjustment chain

**Anchor.** In 05_calibration/base_rates.json, the $150M-$5B start-cap P(touch ≥5x within 60 months) across 7 windows is 5.19%, 2.79%, 7.92%, 6.79%, 7.54%, 5.83% and 5.58%. **The median is 5.8%.** The data is survivors-only, so it is biased upward.

**P5_touch chain:**
1. **5.8%**: base-rate median.
2. **x0.75 = 4.4%**: survivorship haircut. The anchor excludes delisted and bankrupt names.
3. **x1.4 = 6.1%**: verified name-specific upside factors:
   - extreme volatility: IBKR 30-day HV 93.3%, IV 66.9%;
   - the stock proved it can move 2.85x inside a year (IBKR 52-week open $47.66, high $135.80);
   - real TCB optionality: Advanced Solutions $112.7M, ~$500M Singapore capacity, panel FTC first shipments (Q4 call);
   - net cash is 16% of market cap.
4. **x0.45 = 2.8%**: cycle-peak start.
   - FY27 consensus revenue $1.69B exceeds the FY21 peak of $1.52B.
   - The FY21 backlog of $787M preceded a -51% revenue year.
   - All 15 of KLIC's own 5x-touch start months (2000-2021, my calc) were trough starts (FY16-end EV/S ≈ 0.6x), against 2.2x today. No near-peak start ever touched 5x.
   - 5x = $289, which is 2.1x the June 2026 mania high.
5. **x0.85 = 2.3%**: China and customer concentration.
   - China is 67.2% of revenue and 81.6% of FY26 growth.
   - A new customer, Haoseng (identity UNVERIFIED), is 16.1% of revenue and 32.6% of AR, with a $0 allowance.
   - Advanced-packaging products are subject to the EAR.
6. **x0.9 = 2.1%**: Advanced Solutions execution evidence.
   - AS gross margin fell from 58.0% to 44.4%, and the segment loss widened to -$38.4M.
   - Q1 FY26 AS revenue was -38.9% YoY (CORRESP).
   - The hybrid bonder slipped to a "customer evaluation in fiscal 2027".
   - No HBM/logic TCB customer is named.
   - The SEC has questioned KLIC's segment reporting twice: the 2023 material weakness, and the 2026 letter aimed at this segment.
7. **x1.0**: dilution and balance sheet are neutral. There are no ATM, converts or debt, and no extra buyback support either.
8. **x1.0**: acquisition at ≥5x adds nothing. That would be a ~$15.7B takeout of a cyclical wire-bonder; the probability is negligible.

**P5_touch = 2.1%.**
- Cross-check 1: a zero-drift GBM at σ=50% gives ~6%, but realized vol is inflated by the boom-bust, and mean reversion from a cyclical peak cuts the upside tail.
- Cross-check 2: KLIC's unconditional own-history rate is 5.7%, and its peak-conditional rate is 0%.
- 2.1% sits between the two, which is defensible.

**P5_terminal = 0.7%.**
- Touch x ~0.35 (base-rate terminal/touch ratios run 0.24-0.74 by window; for a mean-reverting cyclical I use the low end) = 0.74%. Rounded **down** to 0.7%.
- Consistency: ≤ P(bull) = 1.5% ✓, and only the bull branch at ≥15x reaches 5x at Y5.

**P10_touch = 0.3%.**
- The base-rate 10x/5x touch ratio has a median of ~0.2 (range 0.09-0.30).
- KLIC's own 10x touch rate since 2000 is 0.4% (1 of 264 starts, at a trough).
- $578.70 is a $31.5B FD market cap, 4.3x the mania high. Even the uncorrected bull scenario stops at 9.6x.
- 2.1% x 0.15 = **0.3%**.
- Consistency: P10_touch (0.3%) ≤ P5_terminal (0.7%) ≤ P5_touch (2.1%) ✓.

**CIO bar (P5_touch > 50%): FAILS by ~24x.**

---

## Sources (all fetched 2026-12-09)

**IBKR**
- `get_price_snapshot` conid 270963 (last, bid/ask, prior close, misc_statistics, historical_vol, implied_vol_underlying), ts 2026-12-09 19:41:29 UTC.

**SEC EDGAR**
- 10-K FY26: https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm. Used for backlog, competition, EAR, Schedule II, Notes 11/14/15/16/17, Item 5, Item 7 obligations, Item 9A, and the PwC CAMs.
- 10-K FY25 (accn 0000056978-25-000081): purchase obligations $177.3M, backlog $245.3M.
- 10-K FY22 (accn 0000056978-22-000136): backlog $787.2M (FY21) / $510.1M (FY22); purchase obligations $316.1M.
- 10-K/A FY22 (accn 0000056978-23-000103): segment-reporting material weakness.
- NT 10-Q (accn 0000056978-18-000047): investigation and non-reliance on FY2017.
- CORRESP 2026-03-19 (accn 0000056978-26-000016): SEC comments on the Advanced Solutions segment.
- 8-K 2026-08-17 (accn 0000056978-26-000034): CEO offer terms.
- 8-K 2026-10-14 (accn 0000056978-26-000036): FY27 bonus metrics.
- Ex-99.1 Q4 FY26 (accn 0000056978-26-000038): non-GAAP reconciliation and Q1 FY27 guide.
- Submissions JSON CIK0000056978 (form history, 16 Form 144s since Dec 2025, no S-3/424B).
- XBRL companyfacts CIK0000056978: AR, inventory, reserves, contract liabilities, warranty, cash/STI, shares, buybacks, dividends, impairments, revenue and operating income history FY09-FY26.

**Transcript**
- Q4 FY26 call transcript: https://www.earningswhispers.com/transcript/KLIC/Q42026 (via WebFetch, quotes as extracted).

**yfinance 1.8**
- KLIC daily and monthly history; own-history 5x/10x touch rates for 264 monthly starts, 2000-2021.
- KLIC `earnings_estimate`, `revenue_estimate`, `eps_trend`, `analyst_price_targets`.
- Peer `info` for BESI.AS, 042700.KS, 0522.HK, 002008.SZ, AMAT.
- Peer and SMH drawdowns since June 2026.
- FX rates: EURUSD=X, KRW=X, HKD=X, CNY=X.

**Workspace**
- 02_dossiers/KLIC_bull.md; 01_screen/shortlist.json; 01_screen/data/shortlist_enriched/KLIC.json and KLIC_press_release_scan.json; 01_screen/data/triage/web_notes.json; 01_screen/screen_report.md; 05_calibration/base_rates.json.
- Model: /tmp/claude-0/s/834364320345/scratchpad/KLIC/bear_bridge.py

**WebSearch**
- One query attempted ("Haoseng Industrial" Kulicke Soffa customer). It was not performed because the shared budget was exhausted, and no results were used.
