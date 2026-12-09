# ERO: Stage-2 Bull Dossier (forensic, adversarial-honest)

## 0. Header

| Field | Value |
|---|---|
| Ticker / Company | ERO / Ero Copper Corp. (NYSE + TSX; files 40-F and 6-K as a foreign private issuer; CIK 1853860) |
| Archetype | C (cyclical / commodity-levered operating inflection) |
| **P0** | **$21.99**: IBKR `get_price_snapshot` conid 491932200 (SMART), field `last`, status REALTIME, ts 1796840028 = **2026-12-09 18:13:48 UTC**. Bid/ask 21.93/21.97; prior close 22.14; 52-week range 20.35-40.79 (IBKR misc_statistics). Stage-1 IBKR check was 22.04 at 17:41 UTC. |
| Date | 2026-12-09 |
| One-line thesis | A low-cost, high-grade Brazilian copper producer trading at about 4.1x TTM adjusted EBITDA after a 46% drawdown. Two things drive it: an environmental suspension at Tucumã (Nov 26, 2026) and copper falling about 18% from its Sep-2026 high. The best honest bull case is a 3.6-4.6x outcome that needs copper well above today's record levels, Tucumã restarted, and Furnas under construction. 10x has no fundamental path, and 5x needs realized copper of about $8.1/lb or more. **The answer against the CIO bar (P5_touch > 50%) is NO: P5_touch ≈ 4%.** |

**Material event the Stage-1 screen missed.** On Nov 26, 2026 Ero suspended all mining and processing at Tucumã on a notice from Pará State's environment secretariat (SEMAS). The cause was two contact-water overflows after extreme rainfall: about 275 mm in the first 20 days of November, which the company says is 170% above normal for the whole month. SEMAS found anomalous pH readings in local water samples. Fines are about US$2.9M from SEMAS plus a disputed US$1.9M municipal fine over fish mortality ([6-K 0001171843-26-007735, filed 2026-11-27](https://www.sec.gov/Archives/edgar/data/1853860/000117184326007735/exh_991.htm)). The remediation plan was to be filed "on or before December 3rd, 2026" ([6-K 0001171843-26-007812, 2026-12-01](https://www.sec.gov/Archives/edgar/data/1853860/000117184326007812/exh_991.htm)). I found no public confirmation of the filing or of a restart date as of 2026-12-09 ([clickpetroleoegas.com.br, 2026-12-02/03](https://clickpetroleoegas.com.br/agua-acida-escapa-de-mina-de-cobre-e-chega-a-afluente-no-para-apos-multas-de-r-169-milhoes-empresa-prepara-plano-para-tentar-retomar-a-extracao-e-o-beneficiamento-fcmo87/)). That article reports SEMAS inspections on Nov 22-23, an aggravating finding that the 48-hour notification deadline was missed, and fines of R$16.93M in total.

Tucumã's weight in the 9M-2026 numbers was 36.7% of revenue ($328.8M of $895.5M) and **47.1% of operating income ($162.7M of $345.3M)** (Q3-26 FS note 3, [6-K 0001628280-26-068971, 2026-11-02](https://www.sec.gov/Archives/edgar/data/1853860/000162828026068971/erocopper-fsx2026q3.htm)).

---

## 1. Verified Financial Baseline

TTM = Q4-2025 + 9M-2026 (Oct 1, 2025 to Sep 30, 2026). Q4-25 is derived as FY2025 (40-F) minus 9M-2025 (Q3-25 6-K). All $ are USD.

| Metric | Value | Source | Period / date |
|---|---|---|---|
| Price (P0) | $21.99 | IBKR snapshot, conid 491932200 | 2026-12-09 18:13:48 UTC |
| Basic shares | 104,419,206 | Q3-26 MD&A "Outstanding Share Data" (acc. 0001628280-26-068971) | 2026-11-02 |
| Market cap (basic) | **$2,296.2M** | 104.419M x $21.99 | 2026-12-09 |
| Options | 1,117,212 at WAEP C$23.14 (US$16.31); 459,726 vested | Q3-26 FS note 13(a) | 2026-09-30 |
| PSUs (0-200% vesting; equity-settled since 2026-06-29) | 863,381 | Q3-26 FS note 13(b) | 2026-09-30 |
| RSUs (equity-settled) | 252,853 | Q3-26 FS note 13(c) | 2026-09-30 |
| DSUs | 364,506, **cash-settled only, so not dilutive** (a $13.4M liability) | Q3-26 FS note 13(d) | 2026-09-30 |
| Warrants / convertibles | **None** (the loans note lists none) | Q3-26 FS note 10 | 2026-09-30 |
| **Fully diluted shares (TSM at P0)** | **105.82M**: basic 104.419 + options net 0.289 (1.117M - 1.117M x 16.31/21.99) + PSU 0.863 (at 100%) + RSU 0.253. 106.69M with PSUs at 200%. Company Q3 diluted weighted average: 105,977,099. | Derived from notes 13(a)-(f) | P0 |
| Market cap (fully diluted) | $2,327.1M | 105.82M x $21.99 | P0 |
| Cash (no ST investments) | $114.1M | Q3-26 balance sheet | 2026-09-30 |
| Debt (carrying, incl. accrued interest) | **$467.5M**: $400M 6.50% senior unsecured notes **due 2030-02-15** ($399.3M); RCF $50M drawn of $200M, SOFR+2.00-4.25%, matures Dec-2028 ($49.5M); copper prepayment $9.1M principal ($10.1M); equipment loans $8.4M; BRL bank loan $0.1M | Q3-26 FS note 10 | 2026-09-30 |
| Leases | $20.7M ($13.6M current + $7.2M non-current) | Q3-26 balance sheet | 2026-09-30 |
| Royalty/stream (synthetic financing) | Royal Gold Xavantina gold stream: deferred revenue **$95.3M**. 25% of gold at 40% of spot until 160koz are delivered; 67,749 oz delivered to date. | Q3-26 FS note 11 | 2026-09-30 |
| Net debt (company definition) | $353.5M (Q2-26: $452.7M; Dec-25: $501.7M) | Q3-26 press release (EX-99.3) | 2026-09-30 |
| **Enterprise value** | **$2,707.6M** (FD market cap 2,327.1 + debt 467.5 + leases 20.7 - cash 114.1 + NCI 6.4). **$2,802.9M** including the stream liability. | Derived | P0 / 2026-09-30 BS |
| TTM revenue | **$1,215.7M** (FY25 785.8 - 9M25 465.7 + 9M26 895.5). Matches yfinance `totalRevenue` of 1,215.67M. | XBRL ifrs-full:RevenueFromContractsWithCustomers (40-F acc. 0001628280-26-022073) + 6-Ks | TTM Sep-26 |
| TTM revenue growth | +106.7% vs prior TTM of $588.2M | Q3-25 6-K (acc. 0001853860-25-000010) for 9M-24/9M-25 | TTM Sep-26 |
| Gross margin | **46.2%** (GP $561.3M) | XBRL ifrs-full:GrossProfit + Q3-26 FS | TTM |
| Operating margin | **40.1%** (operating income $486.9M) | XBRL ifrs-full:ProfitLossFromOperatingActivities + Q3-26 FS | TTM |
| Adjusted EBITDA (company, non-IFRS) | $656.6M; EV/adj. EBITDA = **4.1x** | Q3-26 PR footnote 3 | TTM Sep-26 |
| Net income (incl. NCI) | $396.8M (9M-26 includes a $69.6M FX gain, non-operating) | Q3-26 FS | TTM |
| FCF (OCF - PP&E capex - E&E) | **$253.7M** (OCF 551.0 - PP&E 273.4 - E&E 23.8) = 20.9% margin | 40-F + Q3-26 cash flow statement | TTM |
| FCF after interest and leases (both classified as financing) | **$191.7M** (less interest paid $40.7M and lease payments $21.3M) | same | TTM |
| SBC % revenue | 1.65% ($20.1M). FY2025 was 3.1% ($24.6M); 9M-26 was reduced by a $2.8M PSU modification credit. | XBRL ifrs-full:AdjustmentsForSharebasedPayments + Q3-26 FS | TTM |
| 3-year share count CAGR | **4.17%/yr** on cover shares Dec-22 to Dec-25 (92,182,633 to 104,192,288; the 2023 step-up was +10.6M). Excluding 2023: **0.57%/yr** (Dec-23 102,747,558 to Nov-26 104,419,206). | XBRL dei:EntityCommonStockSharesOutstanding (40-F covers) + Q3-26 MD&A | 2022-2026 |

**Stage-1 data corrections:**
- Stage-1 `ebitda_ttm` of $272.1M (EV/EBITDA 9.8x) is **wrong**. It added `ifrs-full:DepreciationAndAmortisationExpense`, which is only the G&A-level D&A ($1.5M in FY25). Cash-flow D&A was $115.7M in FY25 and $120.0M in 9M-26. True TTM adjusted EBITDA is $656.6M, so EV/EBITDA is about 4.1x.
- The flags "ANNUAL_ONLY / STALE_FINANCIALS" are resolved: the Q3-26 6-K carries full interim IFRS statements.
- Stage-1 `debt` from Yahoo ($467.5M) **matches** SEC carrying value.
- Stage-1 missed the Nov-26 suspension.

---

## 2. SEC filing and unit-economics forensics

Sources: Q3-26 6-K (FS, MD&A, PR; acc. 0001628280-26-068971, 2026-11-02); FY2025 40-F + AIF (acc. 0001628280-26-022073, 2026-03-30). **No Q3-26 transcript was available** (searched; only summaries such as [Quartr](https://quartr.com/events/ero-copper-corp-ero-q3-2026_oqh5z86z) and [MarketBeat](https://www.marketbeat.com/instant-alerts/transcript-ero-copper-q3-earnings-call-highlights-2026-11-03/)), so this is a data gap.

**Backlog / RPO / net dollar retention.** Not applicable: Ero sells metal into spot-referenced provisional-pricing contracts. The only contracted "backlog-like" item is the Royal Gold stream ($95.3M deferred revenue), which is a liability, not an asset.

**Customer concentration.** "Eight significant customers (Sept 30, 2025 - six), including five copper customers ... and three gold customers" in 9M-26 (Q3-26 FS note 3). FY2025 had seven (40-F FS). The interim filing does not disclose the % of revenue per customer (**UNVERIFIED**). The AIF says the company is "not dependent on a particular purchaser" and that concentrate is sold to international traders, with doré sold to COIMPA in Manaus (AIF, 2026-03-30).

**Revenue and price drivers (MD&A).**

| Item | Q3-26 | Q2-26 | Q3-25 | YTD-26 | YTD-25 |
|---|---|---|---|---|---|
| Realized copper price ($/lb) | 6.21 | 5.78 | 4.29 | 5.84 | 4.17 |
| Copper sold (M lb) | 40.07 | 36.39 | 34.61 | 116.05 | 95.18 |
| Consolidated copper C1 ($/lb) | 2.51 | 2.42 | 2.00 | 2.43 | 2.07 |
| Copper produced (t) | 18,345 | 17,315 | 16,664 | 52,947 | 44,601 |

- Realized price was about 0.94-0.96 of the COMEX quarterly average (Q3 COMEX average $6.48, Q2 $6.16; yfinance HG=F).
- The 2026 consolidated C1 guidance was **raised** to $2.25-2.45 from $2.15-2.35. Q3-26 C1 was $2.51/lb (Caraíba $2.89, Tucumã $2.12).
- Realized FX-hedge gains ($30.3M YTD) sit outside unit costs.

**Earnings quality (adversarial).**
1. **The gold windfall is non-recurring.** Q3 Xavantina gold included 17,414 oz recovered from historic concentrate stockpiles at C1 $621/oz. Xavantina's Q3 operating income ($63.1M) **exceeded Tucumã's** ($61.7M). Concentrate sales end in "mid-2027" ([6-K 0001171843-26-000642, 2026-02-05](https://www.sec.gov/Archives/edgar/data/1853860/000117184326000642/exh_991.htm)). Mined gold is barely profitable: 2026 mined AISC guidance is $3,300-3,600/oz against gold at $3,804 (yfinance GC=F, 2026-12-09).
2. **9M-26 pre-tax income includes a $69.6M FX gain** (non-operating).
3. **$16.1M of 9M-26 revenue is non-cash** amortization of stream deferred revenue.
4. **SBC was flattered** by a $2.8M PSU-modification credit.

**Incremental margins.** TTM Sep-26 vs TTM Sep-25: Δ operating income $312.5M / Δ revenue $627.4M = **49.8%**. This is mostly price (realized Cu +40% YoY YTD) and Tucumã volume (Tucumã revenue 9M $328.8M vs $155.0M), not operating leverage that will persist if copper falls.

**DSO.** 11.8 days at Dec-25 (receivables $41.1M / Q4-25 revenue $320.2M x 92) vs **8.4 days** at Sep-26 ($31.6M / $348.0M x 92). This is clean, with no channel stuffing (provisional-pricing receivables).

**Inventory.** $42.1M (Dec-24) to $107.1M (Dec-25) to **$142.2M** (Sep-26). Supplies are $76.4M (vs $54.5M), stockpiles $41.5M (vs $33.9M), finished goods $18.4M (vs $13.5M). That is about 112 days of annualized Q3 cost of production. The build is consumables-led; watch for write-downs if Tucumã stays down (Q3-26 FS note 4).

**Balance sheet trend.** Net debt fell from $501.7M (Dec-25) to $353.5M (Sep-26), with $132.0M of principal repaid YTD and leverage of 0.5x adjusted EBITDA (Q3-26 PR).

Liquidity was $264.1M: $114.1M cash plus $150M undrawn RCF.

The one real maturity wall is the **$400M notes due 2030-02-15**. Contractual loan cash flows are $44.2M due in under 12 months, $110.5M in 1-2 years and $413.0M in 3-5 years (Q3-26 MD&A liquidity table).

Capital commitments total $85.0M over four years (FS note 21). The FX collar covers $390M USD/BRL at 5.33-6.27 through Dec-2027, and a 10% BRL strengthening would cut pre-tax income by $62.5M (FS note 19).

**Insider data.** Stage-1's "0 open-market buyers" is **uninformative**: as a foreign private issuer, Ero's insiders do not file Form 4s, so the SEC Form-4 feed cannot see them (SEDI not checked; **UNVERIFIED**).

---

## 3. The nonlinear 1-5 year catalysts (dated or trackable)

| # | Catalyst | Timing | Evidence | What the market may under-model |
|---|---|---|---|---|
| 1 | **SEMAS approval of the remediation plan and Tucumã restart** | Plan due on or before 2026-12-03; restart date **undisclosed** | 6-K 2026-11-27 and 2026-12-01 | Q3-26 Tucumã operating income was $61.7M per quarter. A Q1-27 restart caps the loss at about 1-2 quarters. Downside: SEMAS imposes structural water-management capex or a longer halt, and the rainy-season repeat risk is **UNVERIFIED** |
| 2 | Tucumã modular tailings filters commissioned | "Q4" 2026, "not reflected in 2026 operational guidance" | Q3-26 PR/MD&A | Throughput upside of an unquantified amount (**UNVERIFIED**) |
| 3 | Pilar Mine new external shaft operational (Caraíba Deepening Extension Zone) | 2027 | 6-K 2026-02-05 | Caraíba outlook goes from 35-40kt (2026) to 40-45kt (2027) and 45-50kt (2028) |
| 4 | Three-year outlook: 75-85kt Cu (2027), 80-90kt (2028); Xavantina mined gold 50-60koz in 2027-28 | Updated with 2027 guidance, likely early Feb-2027 (the 2026 guidance came out 2026-02-05) | 6-K 2026-02-05 | Growth is about +16% from the 2026 guidance midpoint (72.5kt) to the 2028 midpoint (85kt). That is incremental, **not nonlinear** |
| 5 | **Furnas Copper-Gold (Carajás)**: PFS expected 2027; earn-in requires a DFS within 24 months of completing Phase 2 (Phase 2 was done Q4-25) | PFS 2027; DFS around late-2027/2028; JV only after DFS plus Ero's positive investment decision | Q3-26 MD&A; FY25 40-F FS note 8; PEA [6-K 0001171843-26-001025, 2026-02-23](https://www.sec.gov/Archives/edgar/data/1853860/000117184326001025/exh_991.htm) | PEA (100% basis): initial capex **$1.28B**, 13.5 Mtpa, first-15-year average **70kt Cu + 111koz Au** per year, 24-year life, after-tax NPV8 **$2.04B** at $4.60 Cu / $3,300 Au (or $4.7B at $6.10 / $5,550), C1 $0.30/lb LOM. **Ero owns 0% today.** It earns 60% only at the JV, and it must grant VBM a "free carry on certain capital expenditures" (amount **UNVERIFIED**). The AIF says "**the environmental licensing process has not yet commenced**" and that the "Class 5 capital cost estimate" has no project financing. The PEA assumes 3 years of construction, so **first production is realistically 2031-2033, at best the edge of the 5-year window** |
| 6 | Gold concentrate stockpile sales end | Mid-2027 | 6-K 2026-02-05; Q3-26 PR | **Negative**: removes a high-margin, non-recurring revenue stream |
| 7 | Refinancing of the $400M 6.5% notes | Before 2030-02-15 (RCF matures Dec-2028) | Q3-26 FS note 10 | Neutral if copper holds; a binding constraint if copper falls and Furnas capex starts |
| 8 | Copper price | Continuous | COMEX HG front $5.58 (2026-12-09), Dec-27 $5.91, Dec-28 $6.19 (yfinance HGZ26/HGZ27/HGZ28.CMX); Q3-26 average $6.48; 10-year monthly median $3.79, max $6.59 | **The dominant driver.** ERO's ~45% fall from the Aug-26 high ($39.82 close on 2026-08-27) to P0 tracks copper's ~18% fall from Sep-26 ($6.80 on 2026-09-09) with about 2.5x leverage |

---

## 4. Moat and competitive reality

A copper miner is a **price-taker**. "Competition" means competition for capital, smelter and trader offtake, equipment, labor and permits, not for customers. The moat, such as it is, is **grade and cost-curve position**:
- Tucumã head grade was 1.30-1.93% in 2025-26 against a reserve average of 0.83% (2021 FSU in the AIF), which means early high-grading.
- Caraíba underground P&P reserves are 39.5 Mt at 1.42% Cu (AIF; reserve effective date Sep-30-2022, which is **stale**).
- Consolidated C1 is $2.25-2.45/lb against a realized $6.21. Industry cost-curve percentile is **UNVERIFIED**.

**Top 3 direct competitors (listed mid-tier copper producers competing for the same capital; yfinance `info`, 2026-12-09):**

| Peer | Market cap | EV/EBITDA (trailing) | Note |
|---|---|---|---|
| Hudbay Minerals (HBM) | $8.61B | 6.5x | Americas-focused copper-gold; about 3.7x ERO's market cap |
| Capstone Copper (CS.TO) | C$7.10B (≈US$4.97B at CADUSD 0.6995) | 8.1x | Chile/US mid-tier with a growth pipeline |
| Lundin Mining (LUN.TO) | C$22.2B (≈US$15.5B) | 10.1x | Larger diversified copper producer |
| *Others:* FCX 9.5x, SCCO 11.6x, Sandfire (SFR.AX) 10.1x, Teck 4.1x, Atalaya (ATYM.L) 3.7x; **ERO 4.3x** (yfinance) / 4.1x (own calculation) | | | Peer production volumes not fetched (**UNVERIFIED**) |

Regional incumbent: Vale Base Metals runs the Carajás copper-gold district and is **Ero's partner** at Furnas, not a predator. Its data was not fetched (**UNVERIFIED**).

**Why a larger incumbent cannot "crush" Ero:** there is no product competition. A larger player is a potential **acquirer**, but takeover premiums on mid-tier miners are typically tens of percent, which does not reach 5x P0 (**UNVERIFIED** generalization).

**Real competitive weaknesses:**
- Single-country Brazil exposure, with state environmental regulators able to halt production (as just happened).
- BRL-denominated costs.
- An ageing reserve base: Tucumã has a 12-year LOM from 2021 averaging about 27ktpa ("first five years ... approximately 35,000 tonnes per annum", AIF). Caraíba reserves date to 2022.
- Mined gold at Xavantina is near break-even on AISC.

**Hiring trends / customer reviews:** not applicable to a commodity miner; none found.

**Supply chain:** concentrate is trucked to Brazilian ports and sold to international traders (AIF). TC/RC and other charges rose to **$0.32/lb in Q3-26 from $0.19 in Q2-26** (MD&A C1 build-up).

---

## 5. Reverse-engineered math bridge (MANDATORY)

Model file (scratch): `/tmp/claude-0/s/834364320345/scratchpad/ERO/model2.py`. Starting point: est. net debt of **$300M at 2026-12-31**, which is the reported Sep-30 figure of $353.5M less an estimated Q4 FCF (**an assumption**). FD shares 105.82M.

**Cost calibration** (9M-26 actuals, FS note 3/15): copper cash cost of sales (production + sales expense) is $2.74/lb sold and D&A $0.88/lb. G&A is about $55M/yr and SBC about $18M/yr. The tax rate is 17% (9M-26 effective rate 16.5%; Brazil SUDENE/SUDAM incentives). Gold revenue is x0.85 for the Royal Gold stream.

The model reproduces 9M-26 COGS within 3%.

**Copper deck (realized; realized/COMEX ≈ 0.95):**

| Scenario | 2027 | 2028 | 2029-2031 | Basis |
|---|---|---|---|---|
| Bear | $4.50 | $4.25 | $4.25 | Roughly 2024 levels |
| Base | $5.45 | $5.75 | $5.85 | The COMEX futures curve x 0.95 |
| Bull | $6.50 | $7.00 | $7.00 / $7.50 / $7.50 | About 10-20% above the all-time high, sustained |

Gold: $3,000 / $3,500 / $4,500.

**Production (kt Cu; Caraíba + Tucumã):**

| Scenario | 2027 | 2028 | 2029 | 2030 | 2031 | Tucumã restart |
|---|---|---|---|---|---|---|
| Bear | 53 | 72 | 74 | 71 | 69 | Mid-2027 |
| Base | 72 | 83 | 83 | 80 | 76 | ~Q1-27; Tucumã declines toward the reserve grade after 2029 |
| Bull | 81 | 90 | 92 | 90 | 87 | Jan-27; top of guidance |

**Exit multiples (EV/EBITDA)** vs. ERO's current 4.1-4.3x and the peers above (HBM 6.5x, CS 8.1x, LUN 10.1x):
- Bear **5.0x**: trough EBITDA, consistent with ERO now.
- Base **5.5x**: Brazil single-country discount to HBM.
- Bull **7.5x**: between HBM and CS; re-rates as a multi-asset grower with Furnas under construction.

**Furnas** is added at a P/NAV on 60% of NPV:
- Base NPV is about $3.2B, interpolated between the two PEA price cases (**UNVERIFIED interpolation**); bull NPV is about $5.0B.
- Less an assumed **$200M VBM carry (UNVERIFIED)**, plus Ero's capex spent.
- P/NAV: base 0.40x (2029) / 0.70x (2031); bull 0.50x / 0.85x; bear option value of about $0.1B (no investment decision).
- The stream liability ($95.3M) is deducted as debt-like.

### Year 3 = FY2029 (Dec-2029)

| Row | Bear | Base | Bull |
|---|---|---|---|
| Revenue ($M) | 795 | 1,219 | 1,649 |
| Operating margin | 10.8% | 29.6% | 40.2% |
| Adj. EBITDA ($M) | 273 | 566 | 886 |
| Interest / tax ($M) | 35 / 9 | 12 / 59 | 12 / 111 |
| Net income ($M) | 42 | 290 | 541 |
| FCF ($M), after Furnas capex / FCF margin | 18 / 2.3% | 114 / 9.3% (Furnas capex 150) | 163 / 9.9% (Furnas capex 350) |
| FCF excluding Furnas ($M) | 38 | 264 | 513 |
| Diluted shares (M): +0.7%/yr SBC; no converts or warrants | 108.1 | 108.1 | 108.1 |
| Exit multiple | 5.0x | 5.5x | 7.5x |
| EV of operations ($M) | 1,365 | 3,113 | 6,645 |
| + Furnas value ($M) | 100 | 748 | 1,700 |
| - Net debt (+ net cash) ($M) | -400 | +46 | +413 |
| - Stream ($M) | -95 | -95 | -95 |
| **Equity value ($M)** | **970** | **3,812** | **8,663** |
| **Implied price** | **$8.97** | **$35.27** | **$80.17** |
| **Multiple of P0** | **0.41x** | **1.60x** | **3.65x** |
| Implied P/E (sanity check) | 23x (trough) | 13.1x | 16.0x |

### Year 5 = FY2031 (Dec-2031)

| Row | Bear | Base | Bull |
|---|---|---|---|
| Revenue ($M) | 749 | 1,129 | 1,668 |
| Operating margin | 8.1% | 27.5% | 42.3% |
| Adj. EBITDA ($M) | 238 | 501 | 918 |
| Interest / tax ($M) | 34 / 5 | 12 / 51 | 12 / 118 |
| Net income ($M) | 22 | 248 | 575 |
| FCF ($M) / FCF margin | -12 / -1.5% | -142 / -12.6% (Furnas capex 350) | 387 / 23.2% (Furnas capex 150) |
| FCF excluding Furnas ($M) | 8 | 208 | 537 |
| Diluted shares (M) | 109.6 (SBC only) | **119.1** (SBC + **$300M equity raise in 2030 at $32** for Furnas) | 109.6 (SBC only; Furnas funded from FCF) |
| Exit multiple | 5.0x | 5.5x | 7.5x |
| EV of operations ($M) | 1,190 | 2,756 | 6,885 |
| + Furnas value ($M) | 115 | 1,799 | 3,311 |
| - Net debt (+ net cash) ($M) | -410 | +93 | +1,071 |
| - Stream ($M) | -95 | -95 | -95 |
| **Equity value ($M)** | **800** | **4,552** | **11,172** |
| **Implied price** | **$7.30** | **$38.22** | **$101.95** |
| **Multiple of P0** | **0.33x** | **1.74x** | **4.64x** |

**Even the bull case does not reach 5x at Year 5.** That bull case already assumes:
- copper sustained above the all-time high;
- every mine at the top of guidance;
- Furnas licensed, financed and under construction by 2029;
- a 7.5x multiple on peak-cycle EBITDA;
- no equity raise.

### What MUST be true for 10x ($219.90; about $24B equity)

Reverse-solved with bull volumes (87kt Cu, 60koz Au), bull net cash ($1.07B) and Furnas at $3.3B:
- Realized copper of about **$13.0/lb at 10x EV/EBITDA** (≈ COMEX $13.7, 2.1x the record realized $6.21), or **about $16.5/lb at 7.5x**.
- Alternatively, Ero must become a roughly 200kt+ CuEq producer by 2031. That is impossible within the window: Furnas licensing had not started as of March 2026, the PEA assumes 3 years of construction, and even full Furnas output at 60% is about 42kt Cu + 67koz Au.

**Conclusion: there is no fundamental path to 10x.** An equity value of about $24B would exceed Lundin Mining (≈US$15.5B) and First Quantum (≈US$16.6B) today.

### Minimum conditions for 5x ($109.95; about $12B equity)

All of the following must hold, cumulatively:
1. Realized copper of about **$8.1/lb or more** (≈ COMEX $8.5, about 30% above the 10-year monthly high) at a 7.5x multiple, **or** $6.8/lb or more at a 10x multiple. A 10x multiple would be a premium to HBM and CS for a single-country Brazil producer. For Year 3 the thresholds are $9.2/lb at 7.5x and $7.6/lb at 10x.
2. Tucumã restarted by about Q1-2027 with no repeat suspension, plus Caraíba delivering 50kt or more after the Pilar shaft.
3. Furnas: a positive DFS, an investment decision and the state licence by about 2028-29, with the market paying 0.8x P/NAV or more on a roughly $5B NPV during construction.
4. No equity issuance beyond SBC, and net cash of about $1B by 2031.

---

## 6. Probabilities

**Scenarios:** Bear 0.33 / Base 0.55 / Bull 0.12 (sum 1.00).
- Probability-weighted price: **$32.0 (1.45x) at Year 3**; **$35.7 (1.62x) at Year 5**, about 10% IRR.
- The bull probability is set at 12% because it needs copper above all-time highs sustained for four years **and** flawless execution and permitting in Brazil.
- No scenario reaches 5x at Year 5, so P5_terminal must sit inside the right tail of the bull bucket (**P5_terminal < P(bull) = 0.12**).

**Adjustment chain for P5_touch.** The base rate comes from `05_calibration/base_rates.json`: touch ≥5x within 60 months is 2.8-7.9% across start dates, typically about 6%, and survivor-biased upward.

| Step | Factor | Running P5_touch | Reason |
|---|---|---|---|
| Start | | 6.0% | Typical touch base rate |
| Survivorship | x0.8 | 4.8% | The anchor uses currently listed stocks only |
| Volatility / commodity leverage | x1.4 | 6.7% | IBKR implied vol **64%**, 30-day realized vol **76%** (2026-12-09). ERO did go about 4.8x trough to peak (Oct-2022 low $8.43 to the Aug-2026 52-week high of $40.79; yfinance/IBKR) |
| Near-record copper starting point | x0.6 | 4.0% | Q3-26 realized $6.21 vs a 10-year COMEX median of $3.79. 5x needs realized copper of about $8.1/lb or more sustained, and the TTM margin (40%) is already peak-cycle |
| Depressed entry | x1.1 | 4.4% | Down 46% from the 52-week high, partly event-driven (Tucumã), which gives a rebound leg |
| No nonlinear volume step inside the window | x0.85 | **≈3.8%, i.e. ≈4%** | 2028 outlook is 80-90kt (+16%). Furnas is unlikely to produce before about 2031-33 and needs roughly $0.8-1.0B or more of Ero funding including the VBM carry, which risks dilution |

**Cross-checks:**
- A pure GBM model (σ 50-64%, μ 8-12%) gives P5_touch of 11-18% (scratch calculation). That is an upper bound: it ignores that miner equity is anchored to copper, and the IV is inflated by the event.
- Fundamental path: P(COMEX copper touches about $8.5 or more by 2031) is about 15-20% (my judgment; a driftless GBM at 20-25% vol says 35-45%, but that ignores mean reversion from record levels). Multiply by P(ERO touches 5x given that, needing operations and multiple to coincide) of about 25-35%, giving about 4-7%.
- **Final P5_touch = 0.04.**

**Remaining probabilities (same chain x0.63):**
- **P5_terminal:** typical base rate about 3% (0.9-5.9%) x 0.63 ≈ **0.02**. This is ≤ P(bull) = 0.12 and below P5_touch: consistent.
- **P10_touch:** typical base rate about 1.2% (0.5-2.4%) x 0.63 ≈ 0.75%, then x0.35 because no fundamental path exists (it needs copper of about $13/lb or more even at 10x EBITDA), giving ≈ **0.003**.
- Acquisition at ≥5x P0 is effectively 0.

**CIO bar (P5_touch > 50%): FAILS by an order of magnitude.**

---

## 7. Variant perception

**Consensus** (yfinance, 2026-12-09; may predate the Nov-26 suspension and the November copper drop, so **timing UNVERIFIED**):
- FY2026 EPS $4.00 (11 analysts); FY2027 EPS **$4.75** (12 analysts, range $3.32-5.72).
- FY2027 revenue C$1.97B (≈US$1.38B).
- Mean target $40.4 (only 3 analysts in the yfinance target field).
- Recommendations: 4 Strong Buy, 4 Buy, 9 Hold.
- Recent rating changes: BofA upgraded to Buy at a $34 target (2026-07-16); Goldman cut to Neutral at $31 (2026-04-14).

**My view is the opposite of a bullish variant.**
- Base-case 2027 EPS is about $1.6 (NI $167M) and even the bull case is about $3.9. Consensus FY27 looks too high because the 2026 earnings base leaned on:
  - non-recurring stockpile gold, which ends mid-2027 (management guidance; a [finviz summary of the Q3 print](https://finviz.com/news/414951/ero-copper-posts-record-cash-flow-and-a-16-beat-but-one-time-gold-and-rising-copper-costs-complicate-the-story) makes the same point);
  - FX-hedge gains;
  - copper at $6.2-6.5.
- The stock at 4.6x consensus FY27 P/E looks optically cheap, which is the classic peak-earnings trap for a cyclical.

**Where the market *could* be wrong in the bull's favor:**
1. If SEMAS approves the plan quickly, the suspension is a 1-2 quarter, roughly $60-120M EBITDA event, not a franchise impairment. The week of the announcement the stock fell only about 6.4% to C$30.72 ([investingnews.com, 2026-11-27](https://investingnews.com/ero-copper-halts-tucuma-mine/)), so the market is **not** obviously over-discounting it.
2. Furnas is a genuinely large, low-cost option (PEA NPV8 $2.0-4.7B on a 100% basis) that may be under-weighted while Ero still owns 0%.
3. The copper futures curve is in contango (Dec-28 $6.19 vs spot $5.58).

None of these produces 5x.

Sell-side NAV splits quoted in a search-engine summary ("Tucumã = 21% of NBF NAV"; Jefferies saying a restart "within two weeks is possible") could **not** be found in the fetched source article and are **UNVERIFIED**.

---

## 8. Data gaps and UNVERIFIED items

- Tucumã restart date; whether the remediation plan was actually filed by 2026-12-03; SEMAS conditions; final fines; whether the municipal fish-mortality fine (R$10.9M) is linked to Ero; rainy-season repeat risk.
- Q4-2026 production impact and 2027 guidance (not yet issued).
- Q3-26 earnings-call transcript (not available; only summaries).
- Per-customer revenue % (not disclosed in interim filings).
- Furnas: the size of the VBM "free carry"; NPV at intermediate prices (interpolated); licensing timeline (AIF: not commenced); financing structure.
- Reserves: Tucumã (2021 FSU, effective Aug-2021) and Caraíba (effective Sep-30-2022) are stale. Remaining reserves after depletion and Tucumã LOM grade decline are **UNVERIFIED**.
- Q4-2026 cash flow, so the 2026-12-31 net debt of $300M is an assumption.
- LME vs COMEX spread: the realized/COMEX ratio of 0.94-0.96 is inferred from two quarters.
- Peer production volumes and industry cost-curve percentile.
- Consensus estimate timestamps (yfinance does not date-stamp them).
- Insider trading (FPI: no Form 4; SEDI not checked).
- A "Michael Burry position disclosed in September" (investingnews.com) is not verified against 13F.
- The ticker TGB showed as "Trekor Metals Limited" on yfinance and was excluded as unverified.

---

## 9. Sources

- **IBKR** `get_price_snapshot` conid 491932200: last/bid-ask/prior-close/misc_statistics at 2026-12-09 18:13:48 UTC; implied_vol_underlying 0.643, historical_vol 0.762 (2026-12-09).
- **SEC 6-K acc. 0001628280-26-068971** (filed 2026-11-02): Q3-2026 [press release EX-99.3](https://www.sec.gov/Archives/edgar/data/1853860/000162828026068971/erocopper-pressreleasex202.htm), [interim FS EX-99.2](https://www.sec.gov/Archives/edgar/data/1853860/000162828026068971/erocopper-fsx2026q3.htm), [MD&A](https://www.sec.gov/Archives/edgar/data/1853860/000162828026068971/erocopper-mdax2026q3.htm).
- **SEC 6-K acc. 0001171843-26-007735** (2026-11-27): Tucumã suspension press release.
- **SEC 6-K acc. 0001171843-26-007751** (2026-11-30): Form 51-102F3 material change report.
- **SEC 6-K acc. 0001171843-26-007812** (2026-12-01): remediation plan and operations update.
- **SEC 6-K acc. 0001171843-26-006339** (2026-10-01): Q3 results date and call details.
- **SEC 6-K acc. 0001171843-26-000642** (2026-02-05): record Q4-25 production, 2026 guidance, three-year outlook.
- **SEC 6-K acc. 0001171843-26-001025** (2026-02-23): Furnas PEA press release.
- **SEC 6-K acc. 0001171843-26-002028** (2026-03-30): Furnas technical report filing.
- **SEC 40-F acc. 0001628280-26-022073** (2026-03-30): [2026 AIF (EX-99.1)](https://www.sec.gov/Archives/edgar/data/1853860/000162828026022073/a991-2026aif.htm) and [FY2025 audited FS](https://www.sec.gov/Archives/edgar/data/1853860/000162828026022073/ero-20251231.htm). Covers Furnas earn-in terms (note 8), customers, reserves, Tucumã FSU and permitting.
- **SEC 6-K acc. 0001853860-25-000010** (2025-11-04): Q3-2025 interim FS (9M-2024 and 9M-2025 comparatives).
- **SEC XBRL companyfacts** CIK0001853860 (fetched 2026-12-09): dei:EntityCommonStockSharesOutstanding; ifrs-full InterestPaidClassifiedAsFinancingActivities, PaymentsOfLeaseLiabilitiesClassifiedAsFinancingActivities, PurchaseOfExplorationAndEvaluationAssets, Revenue/GrossProfit/OpInc/OCF/Capex/SBC (annual).
- **yfinance** (fetched 2026-12-09):
  - ERO daily/monthly prices; ERO.TO; earnings_estimate, revenue_estimate, recommendations, upgrades_downgrades.
  - HG=F (copper), HGZ26/HGH27/HGZ27/HGZ28.CMX (futures curve), GC=F, BRL=X, CADUSD=X.
  - Peer `info`: HBM, CS.TO, LUN.TO, FM.TO, FCX, SCCO, TECK, IVN.TO, ATYM.L, SFR.AX.
- **Web:**
  - [thedeepdive.ca (2026-11-27)](https://thedeepdive.ca/ero-copper-halts-all-production-at-tucuma-after-brazilian-regulator-steps-in/)
  - [investingnews.com (2026-11-27)](https://investingnews.com/ero-copper-halts-tucuma-mine/)
  - [clickpetroleoegas.com.br (2026-12-02, updated 12-03)](https://clickpetroleoegas.com.br/agua-acida-escapa-de-mina-de-cobre-e-chega-a-afluente-no-para-apos-multas-de-r-169-milhoes-empresa-prepara-plano-para-tentar-retomar-a-extracao-e-o-beneficiamento-fcmo87/)
  - [finviz Q3 summary](https://finviz.com/news/414951/ero-copper-posts-record-cash-flow-and-a-16-beat-but-one-time-gold-and-rising-copper-costs-complicate-the-story)
  - [northernminer.com (paywalled stub)](https://www.northernminer.com/news/ero-copper-halts-brazil-mine-after-overflows/1003898359/)
- **Calibration anchor:** `/home/user/git_day_2/10x_research_run/05_calibration/base_rates.json` (as summarized in the task, computed 2026-12-09).
- **Stage-1 inputs reviewed:** `01_screen/shortlist.json` (ERO), `01_screen/data/shortlist_enriched/ERO.json`, `ERO_press_release_scan.json` (empty), `01_screen/data/triage/web_notes.json` (ERO), `01_screen/screen_report.md` §4-5.
