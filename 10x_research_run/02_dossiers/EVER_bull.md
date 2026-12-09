# EVER: Stage-2 Bull Dossier (archetype A)

## 0. Header

| Field | Value |
|---|---|
| Ticker | EVER (Nasdaq GM, Class A), IBKR conid 324062315 |
| Company | EverQuote, Inc. (CIK 1640428; Delaware; Cambridge, MA). Dual class: Class B carries 10 votes per share. |
| Archetype | A |
| **P0** | **$29.49**, IBKR `get_price_snapshot` last (SMART, status REALTIME), ts 1796839355 = **2026-12-09 18:02:35 UTC**. Bid/ask $29.47/$29.54. Cross-check: yfinance currentPrice $29.505 (2026-12-09). Stage-1 IBKR check was $29.44 at 17:41 UTC. |
| Date | 2026-12-09 |
| 5x / 10x price | **$147.45 / $294.90**. At 39.38M fully diluted shares that is a **$5.81B / $11.61B** equity value, against a $1.16B FD market cap today. |
| One-line thesis | This is a net-cash, now-profitable P&C insurance lead marketplace (TTM revenue $799M, +24%) on ~10x EV/EBITDA and ~10x FY27 consensus EPS. A soft auto-insurance market and agentic-AI distribution give a credible **1.5-2.5x** base case. 5x needs roughly 2-3x revenue **and** 2x margins **and** a premium multiple across a full carrier cycle. **Verdict: the honest answer to ">50% for 5-10x" is NO (P5_touch ~2.5%).** |

Context the bull must face up front (IBKR `misc_statistics`, 2026-12-09):
- The 52-week range is **$13.88 to $31.20**. The 13-week low is $17.38 and the 52-week open was $26.90.
- P0 sits **5% below the 52-week high**, after a ~70% rally off the late-September low.
- Part of that rally was a ~20% jump after the Q3 print on 2026-11-02. Price was $23.51 going into the release (finviz/Earnings Whispers recap).
- The all-time high is $63.44 (Jul-2020 monthly high, yfinance). That came when revenue was less than half today's level.

---

## 1. Verified Financial Baseline

| Metric | Value | Source | Period/date |
|---|---|---|---|
| Price (P0) | $29.49 | IBKR snapshot conid 324062315 | 2026-12-09 18:02:35 UTC |
| Basic shares outstanding | **35,472,131** (31,914,485 Class A + 3,557,646 Class B) | 10-Q Q3-26 cover and balance sheet, accn 0001193125-26-445464 | as of 2026-09-30 |
| Stock options | 1,056,142 at WAEP $10.67 (all vested or expected to vest). No grants in 2026. 9M-26 exercise proceeds of $1.51M imply roughly 0.14M exercised, so the 9/30/26 count is lower (UNVERIFIED). TSM at P0: **0.674M** net shares (upper bound). | FY25 10-K equity note (accn 0001193125-26-066957); XBRL ShareBasedCompensationArrangementByShareBasedPaymentAwardOptionsOutstandingNumber; 10-Q cash-flow statement | 2025-12-31 |
| Service RSUs (unvested) | **2,148,144** (no strike; counted 100%) | 10-Q Q3-26 Note 7 | 2026-09-30 |
| pRSUs (unvested) | **1,086,508** at maximum: 431,129 with conditions met, 211,161 tied to 2H-26 targets, 444,218 tied to 2027-29 targets (10-100% vesting) | 10-Q Q3-26 Note 7 | 2026-09-30 |
| Warrants / converts / preferred | **None**. 10M preferred shares authorized, none issued. No convertible or term debt. | 10-Q Q3-26 balance sheet and Note 5 | 2026-09-30 |
| **Fully diluted shares (TSM at P0)** | **39.38M** = 35.472 + 0.674 + 2.148 + 1.087 (conservative: all RSUs and max pRSUs). Reported diluted WASO is 36.928M. | derived | 2026-12-09 |
| Market cap | **$1,046M basic / $1,161M fully diluted** | P0 x shares | 2026-12-09 |
| Cash (+ST investments) | **$229.07M** cash and equivalents; no ST investments | 10-Q Q3-26 balance sheet; XBRL CashAndCashEquivalentsAtCarryingValue | 2026-09-30 |
| Debt | **$0**. The $60M senior secured revolver from Western Alliance Bank (+$25M accordion) has "no amounts outstanding" and matures **2028-08-01**. Operating lease liabilities total $1.625M ($1.339M current + $0.286M non-current; excluded from EV). No royalty or synthetic financing. | 10-Q Note 5, Item 3; Q3-26 Ex-99.1 ("no outstanding debt") | 2026-09-30 |
| Enterprise value | **$932M** (FD market cap minus cash); $817M on basic shares | derived | 2026-12-09 |
| TTM revenue | **$799.3M** (+24.0% YoY vs $644.7M) | XBRL RevenueFromContractWithCustomerExcludingAssessedTax, Q4-25 to Q3-26 | TTM to 2026-09-30 |
| Q3-26 revenue | $218.1M (+25.4%): Auto $190.4M (+20.8%), Home & renters $27.7M (+70.0%) | 8-K Ex-99.1, accn 0001193125-26-443633 | Q3-26 |
| Gross margin (GAAP) | 97.8% TTM. **Misleading**: advertising sits in S&M. | XBRL Revenue minus CostOfRevenue | TTM |
| **Variable marketing margin (economic gross margin)** | **28.1% TTM**. FY24 31.0%, FY25 27.7%, Q3-26 28.7%. Q4-26 is guided to ~27%, which the CFO calls "a reasonable proxy for next year." | FY25 10-K MD&A; Q3-26 Ex-99.1 (VMD $175.4M for 9M-26); Q4-25 VMD derived from XBRL AdvertisingExpense (FY $500.7M minus 9M $354.7M); call recap | TTM / Q4-26 guide |
| Operating margin (GAAP) | **11.2% TTM** ($89.5M). Q3-26 was 11.0%, depressed by a $4.0M vendor-contract termination. Best full year was FY25 at 8.4%. | XBRL OperatingIncomeLoss | TTM |
| Adjusted EBITDA | $119.9M TTM (15.0%). Q4-26 guide is $29-32M (~14.0% of midpoint revenue). | FY25 10-K ($94.6M FY25); Ex-99.1 ($94.9M 9M-26) | TTM |
| FCF | **$115.3M** (OCF $121.4M minus capex $6.1M) = 14.4% margin. Flattered by near-zero cash taxes (NOLs) and a +$13.4M AP swing in Q3. | XBRL NetCashProvidedByUsedInOperatingActivities / PaymentsToAcquireProductiveAssets | TTM |
| Net income | $113.8M TTM, inflated by the **$48.5M valuation-allowance release in Q4-25**. 9M-26 effective tax rate is 24.3% ($18.0M / $74.0M). | XBRL NetIncomeLoss; FY25 10-K MD&A | TTM |
| SBC | $23.0M = **2.87% of revenue** | XBRL AllocatedShareBasedCompensationExpense | TTM |
| 3-year share count CAGR | **+3.25%/yr** diluted WASO (33.549M Q3-23, a loss quarter so equal to basic, to 36.928M Q3-26); **+1.8%/yr** basic WASO (to 35.379M). Basic shares have *fallen* from 36.25M (12/31/25) to 35.47M after $29.0M of 2026 buybacks. | XBRL WeightedAverageNumberOfDilutedSharesOutstanding / Basic; PaymentsForRepurchaseOfCommonStock | Q3-23 to Q3-26 |
| Buyback | New **$50M** authorization (2026-10-21, no expiry). The prior $50M program (2.5M shares) concluded in Q2-26. | 8-K accn 0001193125-26-427815; Q3 call recap (earningswhispers) | 2026-10-21 |
| Valuation | EV/Sales 1.17x (FD); EV/GAAP EBITDA 10.0x (FD; 8.8x basic); EV/adj. EBITDA 7.8x; P/E on FY27 consensus EPS $2.83 = 10.4x | derived; yfinance earnings_estimate | 2026-12-09 |
| Short interest | **6.20M shares = 25.2% of float**, 8.9 days to cover (prior month 6.91M) | yfinance (exchange-reported short interest) | 2026-11-13 |
| Voting control | Class B (3.56M x 10 votes) holds **52.7%** of votes | derived from 10-Q share counts; 10-K Note 7 (10 votes per Class B share) | 2026-09-30 |

**Stage-1 flags.**
- `DEBT_TAGS_ABSENT_ASSUMED_0` is **confirmed benign**: the revolver is undrawn per 10-Q Note 5.
- `SPLIT_ADJUSTED` is a **data artifact, not a split**. yfinance shows no splits. The "split events" come from XBRL share counts that some filings reported in thousands (e.g. Q1-23 diluted shares tagged as 32,892).

---

## 2. SEC filing and unit-economics forensics

Sources: 10-Q Q3-26 (accn 0001193125-26-445464, filed 2026-11-03), Q3-26 earnings release (Ex-99.1, accn 0001193125-26-443633, 2026-11-02), FY25 10-K (accn 0001193125-26-066957, filed 2026-02-24), and the Q3-26 call (third-party transcript summary at earningswhispers.com, fetched 2026-12-09; not verbatim-verified).

**Business model reality.**
- EVER buys consumer traffic, mainly from search and social media plus its "verified partner network". It resells that traffic as clicks, data leads and calls to carriers and agents.
- Q3-26 advertising expense was **$155.4M on $218.1M revenue (71%)** (XBRL AdvertisingExpense).
- The economic gross margin is therefore the ~28% VMM, not 97.8%.
- Non-advertising costs (personnel, tech, G&A) were ~16.9% of TTM revenue (VMD $224.8M minus op income $89.5M = $135.3M). That ratio is the lever for margin expansion.
- The structural ceiling on GAAP operating margin is roughly VMM minus a minimum overhead, i.e. **~18-20%**. Reaching it needs revenue to roughly double with flat overhead.

**Backlog / RPO.**
- **Not applicable.** Revenue is recognized per referral at delivery, and customers have "no long-term minimum financial commitments" (10-Q risk factors).
- Deferred revenue is $1.8M (immaterial). There is zero contracted visibility.

**Net dollar retention.** Not disclosed (no NDR metric). A proxy from the call recap: "eight of the top 10 carriers grew sequentially in Q3" (UNVERIFIED as verbatim).

**Customer concentration (10-Q Note 2; FY25 10-K).**

| Period | Largest customer | 2nd customer |
|---|---|---|
| FY2023 | 18% | <10% |
| FY2024 | 39% | <10% |
| FY2025 | 38% | 11% |
| 9M-25 | 37% | 11% |
| 9M-26 | 35% | 10% |
| Q3-26 | 34% | 11% |

- At 9/30/26, three customers were 31% / 15% / 13% of AR.
- Customers are not named in the filings (identity UNVERIFIED).
- The FY23 to FY24 jump (18% to 39%) shows how a single carrier's budget swing drives the P&L.

**Incremental margins (last 4Q vs prior-year 4Q, XBRL).**
- Revenue rose $799.3M vs $644.7M (**+$154.7M**). GAAP operating income rose $89.5M vs $51.7M (+$37.7M). That is a **24.4% incremental margin**.
- Adjusted for one-offs it is **21.7%**: $4.0M vendor termination in Q3-26 and the $8.2M legal settlement in 2025.
- This is real operating leverage. But management has guided it *down* for 2027: Q4 VMM falls to ~27% and adj. EBITDA margin to ~14%, from 16.3% in Q3, because of AI-channel investment.

**DSO.**

| Date | DSO |
|---|---|
| 2025-09-30 | 36.1 days (AR $68.2M) |
| 2025-12-31 | 35.4 days |
| 2026-09-30 | 33.7 days (AR $79.9M) |

DSO is improving, with no receivables stress. Accounts payable of $83.6M, mostly media vendors, exceeds AR, so working capital is a funding source in growth. **It reverses in a downturn.**

**Inventory.** None (asset-light).

**Tax / FCF quality (important for the bridge).**
- The Q4-25 valuation-allowance release was $48.5M (FY25 10-K).
- Federal NOLs were **$52.9M at 12/31/25**, usable up to 80% of taxable income. State NOLs were $75.9M; federal R&D credits $11.0M (10-K tax note).
- 9M-26 pre-tax income of $74.0M means the federal NOL is largely consumed in 2026 (9M-26 deferred tax charge of $12.9M, cash-flow statement).
- **Cash taxes should step up in 2027.** On a full ~24% rate, FCF conversion falls by roughly $15-25M/yr vs TTM.
- TTM FCF of $115M is therefore *above* a normalized level (~$95-105M).

**Governance / incentive yellow flags.**
- **pRSU goalposts moved.** On 2026-11-02 the board amended the 2025 executive outperformance pRSUs to redefine Adjusted EBITDA "as a percentage of the Company's GAAP revenue". The stated purpose was to address "the possible impact on 2027 Adjusted EBITDA of the Company's expected increased investment in AI" (10-Q Item 5). Management expects 2027 absolute EBITDA to disappoint and has re-based its own incentive. Neutral-to-negative.
- **Founder control.** Class B holds 52.7% of votes. Any takeover at a premium needs the founders' consent.
- A **new subsidiary, Batnac, LLC**, was joined to the credit agreement (First Amendment, 2026-08-03). The Second Amendment (2026-10-21) permits up to $75M of buybacks and $15M of investments. Batnac's purpose is **UNVERIFIED** (web search found nothing). It may relate to Luva or agency activities.
- A $1.25M strategic investment in Q3-26 matches the Waniwani minority stake (press reports, Aug-2026).

**Cyclicality, verified from SEC annual data.**

| Year | Revenue | GAAP operating income |
|---|---|---|
| 2021 | $418.5M | -$21.9M |
| 2022 | $404.1M | -$24.8M |
| 2023 | **$287.9M** | **-$52.0M** |
| 2024 | $500.2M | +$31.8M |
| 2025 | $692.5M | +$58.3M |

- The 2023 trough (−29% revenue) happened when auto carriers had "deteriorated underwriting performance" (10-Q MD&A, management's own words).
- **The current boom is the recovery leg of that cycle.**

---

## 3. The nonlinear 1-5 year catalyst

| # | Catalyst | Date / trackable KPI | Evidence | Mispriced? |
|---|---|---|---|---|
| 1 | **Soft auto-insurance market persists**. Carriers flush with underwriting profit compete for share via advertising. | Each quarterly print; carrier combined ratios. Management cites analyst forecasts of a soft market "well into 2029 or beyond" (Q3 call recap). | Personal-auto combined ratio was ~92% in 2025 vs 112% in 2022 (BCG 2026). S&P GMI projects auto combined ratios of **97.1 (2026) and 98.9 (2027)**. S&P describes rising advertising spend in personal auto. | **Two-sided.** Rising combined ratios toward 100 are what preceded the 2022-23 budget cuts. The bull needs the soft market to last; the data point to margin compression by 2027-28. |
| 2 | **Agentic-AI distribution (Luva, plus apps on OpenAI/Meta/Anthropic)**. EVER becomes the carrier-approved layer for AI-agent shopping. | Luva launched late Oct-2026. App approvals pending (2027). KPI: LLM-sourced traffic share, **<1% today** (call recap). Waniwani partnership (Aug-2026). White paper "Agentic Barbarians at the Carriers' Gates" (Oct-2026). | Q3-26 Ex-99.1; finviz Q3 recap; coverager/AIM reports | Optionality is real but unproven. Monetization is "hybrid" (commission, performance, referral). Competitors MediaAlpha (ChatGPT app) and Insurify (AI Agent Gateway, Aug-2026) are doing the same. **EVER fell 10.9% in one session on an Insurify AI-tool launch** (barchart), so the market already treats AI as *net threat* as much as opportunity. |
| 3 | **$1B revenue milestone pulled forward** to "within the next one to two years" (from "two to three years" in Nov-2025) | 2027-2028; FY27 consensus is $913M | Q3-26 call recap (earningswhispers) | Already in consensus (FY27 +11%). |
| 4 | **Home & renters vertical**: +70% YoY to $27.7M in Q3-26 (12.7% of revenue). 9M growth +46.5%. | Quarterly vertical disclosure | Q3-26 Ex-99.1 | Small base. Management told analysts not to model 70%. Diversifies away from auto (89% of 9M-26 revenue). |
| 5 | **Margin trough in 2027, then leverage** as AI investment matures | 2027 adj. EBITDA margin (~14% implied) vs 16.3% in Q3-26. pRSU measurement windows end Dec-2027 to Dec-2029. | 10-Q Item 5; Q4 guide | Consensus FY27 EPS was cut from $3.08 to $2.83 in the week to 2026-12-09 (yfinance eps_trend). A 2028 margin rebound is under-modeled **only if** carrier budgets hold. |
| 6 | **Capital return**: $50M buyback (~4.8% of basic market cap) on net cash of $229M | 10-K FY26 (late Feb-2027) and 10-Qs | 8-K 2026-10-21 | Supportive, not nonlinear. |
| 7 | **Short squeeze**: 25% of float short, 8.9 days to cover | Bi-monthly short-interest reports | yfinance (2026-11-13) | Can produce a spike (+20% on the Q3 print), not a 5x. |

**Next dated checkpoint:** the Q4-26 print and 2027 commentary, expected **late Feb-2027** (FY25 print was 2026-02-23 per 8-K accn 0001193125-26-063953). Watch three things:
- Q4 revenue vs the $213-223M guide.
- Whether 2027 revenue growth tracks above the +11% consensus.
- The 2027 adj. EBITDA margin against the ~14% Q4 proxy.

---

## 4. Moat and competitive reality

**Top 3 direct competitors (evidence fetched 2026-12-09).**

1. **QuinStreet (QNST)**, the most direct public comparable.
   - FQ1-27 (Sep-26 quarter) auto-insurance revenue grew **+42% YoY**. The insurance business runs above $800M annualized. Total revenue was $416.7M (+46%) (Zacks/Coverager recaps of QNST FQ1-27).
   - **EVER's auto vertical grew only +20.8% in the same quarter.** EVER is growing with the tide, not taking share from its closest peer.
   - QNST trades at 0.84x EV/Sales and 15.5x EV/EBITDA (yfinance).
2. **MediaAlpha (MAX)**, the insurance ad-exchange.
   - Q3-26 revenue $375.9M (+23%), adj. EBITDA $39.5M (+36%) (MAX 8-K / finsee recap).
   - It launched a carrier-approved conversational AI app in ChatGPT.
   - 0.68x EV/Sales, 9.2x EV/EBITDA.
3. **Insurify (private)**, an AI-first comparison site.
   - Its **AI Agent Gateway** (Aug-13-2026) delivers bindable quotes. It claims 120+ insurer partners (insurify.com).
   - Others: The Zebra (100+ partners), SmartFinancial, Compare.com, and LendingTree (TREE; 0.66x EV/Sales, 7.3x EV/EBITDA).

**Peer multiples (yfinance, 2026-12-09):**

| Company | EV/Sales | EV/EBITDA |
|---|---|---|
| EVER | 1.04x | 9.2x |
| MAX | 0.68x | 9.2x |
| QNST | 0.84x | 15.5x |
| TREE | 0.66x | 7.3x |
| SLQT | 0.51x | 8.4x |
| CARG | 3.05x | 10.8x |

The whole category is priced as cyclical, low-moat performance marketing. CARG (CarGurus, an auto listings marketplace) is the high-multiple outlier because of a 26% operating margin from a dealer subscription model EVER does not have.

**Why a hyperscaler or larger incumbent cannot crush them: honest answer, they can squeeze EVER from both sides.**
- **Supply side.** EVER's traffic is bought largely from Google and Meta. The 10-K risk factors cite "dependence on third-party media sources". Advertising is 71% of revenue, so platform pricing sets EVER's margin.
  - VMM fell from 31.0% (FY24) to 27.7% (FY25) "primarily due to competitive pricing for advertising spend" (FY25 10-K).
  - An analyst asked about "adaptation to Google search changes" on the Q3 call.
- **Demand side.** LLM agents that can quote and bind directly could disintermediate lead marketplaces.
- **Defense.**
  1. Carriers do not want a single dominant agent. EVER's white paper frames agents as a threat to carriers ("continuous reshopping"), and carriers want a carrier-controlled intermediary.
  2. Precedent: Google entered auto insurance comparison with **Google Compare (US launch Mar-2015) and shut it in Mar-2016**, partly because large carriers (Allstate, Progressive) did not participate (Insurance Journal / Insurance Business, 2016-02-23).
  3. EVER has 15+ years of conversion data, deep integrations with the largest carriers (top carrier ~34% of revenue), and a licensed-agency footprint.
- These are real but **not** proprietary moats of the kind that justify a 20x multiple.

**Hiring trend.**
- Headcount rose from **331 (Jan-31-2025) to 356 (Jan-31-2026)**, +7.6%, while revenue grew +38% (FY24 and FY25 10-K Item 1). That works out to ~$2.2M revenue per employee: lean.
- R&D expense +13.6% YoY in Q3-26 and G&A +85% (incl. the $4.0M termination) (Ex-99.1), consistent with the AI build.

**Customer (consumer) reviews.**
- Poor: BBB shows 278 complaints in 3 years (bbb.org profile). SmartCustomer rates EVER 1.3. Complaints center on repeated sales calls after quote requests (Insurify review page, a competitor source).
- TCPA/telemarketing exposure is a standing risk factor in the 10-Q.
- An April-2026 trademark suit (Solo Insurance Services) concerns Google-ad keyword use (insurancebusinessmag).
- A 2020 short report (The Bear Cave, 2020-10-15) raised lead-quality and complaint issues. No accounting allegations were made.

**Supply-chain positioning.** EVER is a price-taker in its input market (digital ad inventory) and sells to a concentrated, cyclical buyer base (P&C carriers). That is the opposite of a chokepoint.

---

## 5. Reverse-engineered math bridge

**Common assumptions (model: `/tmp/claude-0/s/834364320345/scratchpad/EVER/bridge.py`, run 2026-12-09).**
- Start: FD shares 39.38M. Cash at Dec-26 is $254M = $229.07M (2026-09-30) + ~$25M estimated Q4-26 FCF (**estimate**, from Q4 adj. EBITDA guide of $29-32M less tax/WC).
- Tax 24% from FY27 (9M-26 ETR 24.3%; federal NOL $52.9M largely consumed in 2026).
- Interest income at 2.5% of opening cash (TTM interest income $4.2M on ~$190M average cash).
- D&A 0.5% of revenue; SBC 2.8%; capex 0.8%. FCF = NI + SBC + D&A − capex (working capital assumed neutral).
- EBITDA = GAAP operating income + D&A (no SBC add-back).
- Year 3 = FY2029 (Dec-31-2029). Year 5 = FY2031 (Dec-31-2031). Equity value = EV + accumulated net cash.

**Exit-multiple anchors.**
- EVER's own history (year-end price x diluted WASO, SEC cash/revenue/EBITDA):

| Year end | EV/Sales | EV/GAAP EBITDA |
|---|---|---|
| 2020 | 2.82x | n/m (loss) |
| 2021 | 1.01x | n/m |
| 2022 | 1.08x | n/m |
| 2023 | 1.29x | n/m |
| 2024 | 1.26x | 16.8x |
| 2025 | 1.22x | 13.6x |
| Today (FD) | 1.17x | 10.0x |

- The mid-2020 peak ($58.16 Jun-2020 close) was ~5x TTM sales (approximate; TTM revenue at that date not separately verified).
- Peers: 7.3-15.5x EV/EBITDA (section 4).

| Line ($M unless noted) | Bear FY29 (Y3) | Bear FY31 (Y5) | Base FY29 (Y3) | Base FY31 (Y5) | 10x-Bull FY29 (Y3) | 10x-Bull FY31 (Y5) |
|---|---|---|---|---|---|---|
| Revenue path FY27 / 28 / 29 / 30 / 31 | 900 / **720** / 760 / 840 / 900 (carrier pullback in 2028, as in 2023) | same | 910 / 960 / 1,040 / 1,110 / 1,190 (FY27 = consensus $913M; ~7.7% CAGR) | same | 960 / 1,200 / 1,500 / 1,900 / 2,400 (~24% CAGR, no down-cycle) | same |
| Revenue | 760 | 900 | 1,040 | 1,190 | 1,500 | 2,400 |
| GAAP operating margin | 6.0% | 9.0% | 12.5% | 13.5% | 17.0% | 21.0% |
| EBIT | 46 | 81 | 130 | 161 | 255 | 504 |
| + Interest income (2.5% of opening cash) | 9 | 12 | 10 | 15 | 11 | 24 |
| − Tax at 24% | −13 | −22 | −34 | −42 | −64 | −127 |
| Net income | 41 | 70 | 106 | 133 | 202 | 401 |
| FCF / FCF margin | 60 / 8.0% | 93 / 10.3% | 132 / 12.7% | 163 / 13.7% | 240 / 16.0% | 461 / 19.2% |
| Dilution assumption | +1%/yr: buybacks cut to protect cash; SBC granted at low prices | | −0.5%/yr: $40M/yr buybacks exceed SBC (2026 basic count already down 2.1%) | | 0%/yr: $40M/yr buybacks at high prices only offset SBC | |
| Diluted shares (M) | 40.6 | 41.4 | 38.8 | 38.4 | 39.4 | 39.4 |
| Net cash at year end (after buybacks) | 409 | 542 | 480 | 710 | 647 | 1,362 |
| EBITDA (EBIT + D&A) | 49 | 86 | 135 | 167 | 263 | 516 |
| Exit multiple | 7x EV/EBITDA (TREE 7.3x; trough-cycle) | 7x | 10x EV/EBITDA (EVER today 10.0x FD; peer midpoint) | 10x | **20x** EV/EBITDA (no listed peer; above EVER's FY24 16.8x peak) | **20x** |
| EV | 346 | 599 | 1,352 | 1,666 | 5,250 | 10,320 |
| Equity value | 755 | 1,140 | 1,832 | 2,376 | 5,897 | 11,682 |
| **Implied share price** | **$18.60** | **$27.55** | **$47.23** | **$61.86** | **$149.74** | **$296.64** |
| **Multiple of P0** | **0.63x** | **0.93x** | **1.60x** | **2.10x** | **5.08x** | **10.06x** |
| Implied P/E; EV/Sales | 18.2x; 0.46x | 16.2x; 0.67x | 17.3x; 1.30x | 17.8x; 1.40x | 29.2x; 3.5x | 29.1x; 4.3x |

**Sensitivity (honest).**
- **Bear multiple.** In Dec-2023, at the last trough, the market still paid 1.29x EV/Sales. At 1.0x EV/Sales, Bear Y3 is $28.8 (0.98x). The bear range at Y3 is therefore **0.6-1.0x**.
- **Bear depth.** The bear is **not** a worst case. A 2023 replica (−29% revenue with an operating *loss*) plus permanent AI disintermediation of the lead model would push the price below $15.
- **Base multiple.** At a 13.6x exit (FY25 year-end), Base Y5 is $78 (2.6x). At 8x it is $53 (1.8x).
- **Bull multiple.** At 15x instead of 20x, Bull Y5 is $231 (7.8x) and Y3 is $117 (4.0x).

**What MUST be true for 10x ($294.90; ~$11.6B FD equity). All of these together:**
1. **Revenue reaches ~$2.4B by FY2031**: a ~24% CAGR from FY26E ~$822M (9M-26 $604.0M + Q4 guide midpoint $218M), sustained for five years **with no carrier-budget down-cycle**. Since its 2018 IPO, EVER's growth runs have lasted three years at most: 2019-21, then a carrier-driven contraction (2022 −3%, 2023 −29%), then 2024-26. It has never posted five straight growth years.
2. **GAAP operating margin reaches ≥21%** (vs 11.2% TTM; best full year 8.4%). That needs VMM held at ~28% while non-advertising costs fall from ~17% to ~7% of revenue, against a VMM that has trended *down* (31.0% FY24, 27.7% FY25, ~27% guided proxy for 2027).
3. **The market pays ~20x EBITDA / ~29x P/E** for a lead marketplace. No listed peer trades above 15.5x today, and EVER's own best on real profits was 16.8x (FY24 year-end).
4. **Agentic/LLM distribution becomes a large, high-margin revenue line with EVER as the carrier-approved layer** (LLM traffic <1% today), and **Google, OpenAI and Insurify do not disintermediate it**.
5. The **top customer (34% of revenue)** keeps growing with EVER, and the ~$1.4B cash pile is not spent on dilutive M&A.

**Minimum conditions for 5x ($147.45; ~$5.8B FD equity; EV ~$5.0-5.3B after $0.5-0.8B net cash).** Any one of:
- **(a)** EBITDA ~$335-355M at **15x**, e.g. **~$1.6-1.9B revenue at 18-22% EBITDA margin** by FY2030-31: roughly 2-2.3x revenue *and* ~1.7x margin.
- **(b)** EBITDA ~$250-265M at **20x**, i.e. the Bull Y3 path ($1.5B revenue at ~17.5%) plus a premium AI multiple.
- **(c)** A **2020-style sentiment multiple** of ~4.5x EV/Sales on ~$1.2B revenue. This is a *touch* path, not a terminal one: in 2020-21 the stock round-tripped from $58 to $13.

Each path needs at least a doubling of revenue or margins, plus a multiple no peer currently earns, across a period in which the P&C cycle is forecast to turn (combined ratios projected at 97-99 by 2027).

---

## 6. Probabilities

**Scenario weights.** Bear **0.37**, Base **0.615**, 10x-Bull **0.015** (sum 1.00).
- Only the 10x-Bull exceeds 5x: 5.08x at Y3, 10.06x at Y5. Base peaks around 2.1x and Bear is ~0.6-1.0x.
- Expected Y5 multiple: 0.37 x 0.93 + 0.615 x 2.10 + 0.015 x 10.06 = **~1.8x**, at the top of the base-rate median range (1.1-1.8x).
- Bear is weighted heavily because the cycle evidence (S&P GMI combined-ratio path, EVER's own 2023 history) makes a carrier pullback within five years more likely than not. Only part of that path does lasting damage.

**P5_touch adjustment chain.**
1. Start at **6.0%**: typical 5-year ≥5x touch rate for $150M-$5B starting caps (`05_calibration/base_rates.json`; range 2.8-7.9%).
2. **x0.8 = 4.8%**: survivorship haircut (the base rate is survivors-only and biased upward).
3. **x1.3 = 6.2%**: high volatility. 1-year realized vol is **77%** and 30-day is 41% (yfinance daily, computed 2026-12-09). The 2026 range was $13.88-$31.20 (2.25x, IBKR).
4. **x1.1 = 6.9%**: AI-distribution narrative optionality (Luva launch; OpenAI/Meta/Anthropic apps pending; Waniwani stake). A 2020-style re-rating to ~5x sales is a historical precedent for EVER.
5. **x0.6 = 4.1%**: starting at or near peak carrier profitability.
   - Personal-auto combined ratio was ~92% in 2025 (BCG). S&P GMI projects **97.1 (2026) and 98.9 (2027)**.
   - EVER's 2023 revenue fell 29% with a −$52M operating loss when carriers retrenched (SEC).
   - Q4-26 growth is guided to decelerate to ~12%, and FY27 consensus is +11%.
6. **x0.7 = 2.9%**: EVER's own price history.
   - Across 43 monthly 60-month windows since the Jun-2018 IPO, 16% touched ≥5x. **Every one started at ≤$11.34** (sub-~$350M market cap after the 2018 IPO crash).
   - **No window starting at or above $13 touched 5x.** None ended ≥5x (terminal ≥5x = 0%; median terminal multiple 0.70x) (yfinance monthly, computed 2026-12-09).
   - P0 is ~5% below the 52-week high.
7. **x0.85 = ~2.5%**: no evidence of share gain, plus concentration.
   - QNST auto grew +42% vs EVER auto +21% in the same quarter; MAX grew +23%.
   - The top customer is 34% of revenue.
   - VMM has compressed for two years on ad-cost competition (10-K).
8. Neutral items (x1.0):
   - $229M net cash, no debt and a buyback make ruin unlikely but add no 5x upside.
   - The 25% short interest can amplify spikes but not 5x alone.
   - Founder voting control (52.7%) makes a ≥5x takeover premium implausible.

**P5_touch ≈ 2.5%.**
- Cross-check: a zero-drift GBM gives 6.1% at σ = 50% and 9.0% at σ = 60% (closed form, computed). GBM overstates odds for a business whose revenue is mean-reverting with the carrier underwriting cycle.
- 2.5% is consistent with P(10x-Bull) = 1.5% (those paths reach 5x around FY2029) plus ~1% from sentiment-multiple paths on base-like fundamentals.

**P5_terminal ≈ 1.0%.**
- At or below P(bull) = 1.5%, as required. The base-rate terminal/touch ratio is ~0.3-0.7.
- EVER's own terminal ≥5x frequency is 0%, and its 2020-21 history shows full round-trips.

**P10_touch ≈ 0.6%.**
- The 10x-Bull only crosses 10x at the very end of the window (Y5 = 10.06x), so roughly half of that family touches 10x by 2031-12-09.
- Base-rate 10x touch is 0.5-2.4% before haircuts. After the same ~0.4x net name-specific factor, the range is ~0.2-1.0%.

**CIO bar (P5_touch > 50%): FAILS by roughly 20x.**

---

## 7. Variant perception

**Consensus (yfinance analyst data, fetched 2026-12-09).**
- 6 analysts, recommendation "buy". Mean target **$32.33** (range $30-35; median $32), i.e. ~10% upside.
- FY26 revenue $822.5M. **FY27 revenue $913.2M (+11.0%; range $893.5-959.2M)**.
- FY27 EPS **$2.83, cut from $3.08 seven days earlier**. FY26 EPS is $2.68.
- Post-Q3 target changes (investing.com, 2026-11-03; layout ambiguous, so treat as approximate):
  - Needham $30→$35
  - Canaccord $28→$32
  - Craig-Hallum $28→$30
  - JPMorgan $29→$30
  - B. Riley $34→$35
- 25% of float is short (2026-11-13), so a large bear camp exists.

**What the bull says consensus misses.**
1. **Duration of the soft market.** Consensus has growth decelerating to +11% in 2027. If the soft market runs "into 2029 or beyond" (management's framing), 2027-28 growth could stay in the high-teens, as at QNST, whose auto vertical is accelerating (+42%).
2. **2027 as the margin trough.** The AI build is being expensed now (Q4 VMM ~27%, adj. EBITDA ~14%). If LLM channels scale, 2028 margins rebound with ~22-24% incremental margins (verified TTM incremental 21.7-24.4%).
3. **The agentic-AI framing could flip from threat to asset.** Carriers fear agents that "continuously reshop" (call recap). A carrier-aligned, multi-carrier marketplace with integrations could become the default agent-facing API. EVER's white paper and early app launches put it in position.
4. **Capital return on a ~10x P/E with 20% of market cap in cash.** Buybacks of ~$40-50M/yr retire ~4-5% of shares a year at current prices.

**Why this is still not a 5x variant (adversarial).**
- Points 1-4, taken together and successful, produce something like the Base-to-Bull midpoint: **~2.5-4x**.
- 5x additionally needs a multiple the category has not earned since the 2020 bubble.
- It also needs the P&C cycle to not turn for five years. S&P GMI's 2027 combined-ratio forecast of 98.9 argues the opposite.
- The Street's 10% upside targets and the downward EPS revision suggest the market is pricing the AI spend correctly, not missing it.

---

## 8. Data gaps and UNVERIFIED items

- **Options outstanding at 2026-09-30**: only the 12/31/25 figure (1,056,142 at $10.67) is disclosed. The FD count uses it as an upper bound; the true number is ~0.14M lower (estimate from exercise proceeds).
- **Q4-26 FCF** (~$25M) used for Dec-26 starting cash is an **estimate**, not reported.
- **Call transcript**: only a third-party summary (earningswhispers.com) and press recaps were read; no verbatim primary transcript. Quotes attributed to management ("reasonable proxy for next year", "well into 2029 or beyond", "<1% LLM traffic", "8 of top 10 carriers grew") are therefore UNVERIFIED as verbatim.
- **AI investment dollar amount** for 2027: not disclosed (UNVERIFIED).
- **Customer identities** (34% and 11% customers): not named in filings (UNVERIFIED).
- **Batnac, LLC purpose**: UNVERIFIED.
- **NDR / carrier retention metrics**: not disclosed.
- **Consensus beyond FY27**: unavailable. The analyst price-target changes come from an investing.com page with an ambiguous layout.
- **Peer figures** (QNST auto +42%, MAX Q3-26) come from press recaps of their filings, not from SEC documents fetched in this task.
- **Mid-2020 peak EV/Sales (~5x)**: approximate. TTM revenue at Jun-2020 was not separately pulled.
- **Insurance-cycle forecasts** (S&P GMI 97.1/98.9; BCG 92%) come from search-result summaries of those reports. The full reports were not read.
- **Consumer review scores** (BBB 278 complaints; SmartCustomer 1.3) come from search summaries. Trustpilot score not found.
- **Web traffic, app rankings and LLM approval status** for Luva: not verified.
- Yahoo's `heldPercentInstitutions` of 110.6% indicates double-counting in that dataset; not used.

---

## 9. Sources

**SEC EDGAR (CIK 1640428), fetched 2026-12-09:**
- 10-Q for Q3-26 (period 2026-09-30), accn **0001193125-26-445464**, filed 2026-11-03: https://www.sec.gov/Archives/edgar/data/1640428/000119312526445464/ever-20260930.htm. Cover shares, balance sheet, Note 2 (concentration, disaggregated revenue), Note 5 (credit agreement), Note 7 (RSU/pRSU), Note 8 (vendor-contract termination), MD&A, Item 5 (pRSU amendment).
- 8-K Q3-26 earnings, Ex-99.1, accn **0001193125-26-443633**, 2026-11-02: https://www.sec.gov/Archives/edgar/data/1640428/000119312526443633/ever-ex99_1.htm
- 8-K credit-agreement amendments and $50M buyback, accn **0001193125-26-427815**, 2026-10-21: https://www.sec.gov/Archives/edgar/data/1640428/000119312526427815/ever-20261021.htm
- 10-K FY2025, accn **0001193125-26-066957**, filed 2026-02-24: https://www.sec.gov/Archives/edgar/data/1640428/000119312526066957/ever-20251231.htm. Option table, NOLs, valuation-allowance release, VMM, concentration, competition, headcount 356, dual-class voting.
- 10-K FY2024, accn 0000950170-25-026724 (headcount 331 at 2025-01-31).
- 8-K FY25 earnings, accn 0001193125-26-063953, 2026-02-23 (timing reference for the Q4 print).
- XBRL companyfacts: https://data.sec.gov/api/xbrl/companyfacts/CIK0001640428.json (revenue, operating income, OCF, capex, SBC, D&A, diluted/basic WASO, AdvertisingExpense, PaymentsForRepurchaseOfCommonStock, options outstanding, IncomeTaxesPaidNet).
- Submissions: https://data.sec.gov/submissions/CIK0001640428.json
- Stage-1 pack: `01_screen/data/shortlist_enriched/EVER.json`, `EVER_press_release_scan.json`, `01_screen/shortlist.json`, `01_screen/data/triage/web_notes.json`.

**Market data:**
- IBKR `get_price_snapshot` conid 324062315 (last, bid/ask, misc_statistics, top_status), 2026-12-09 18:02:35 UTC.
- yfinance 1.8 (2026-12-09):
  - EVER info: short interest, consensus targets, earnings_estimate, revenue_estimate, eps_trend.
  - Monthly prices since IPO (own-history touch rates) and daily prices (realized vol).
  - Splits (none).
  - Peer info: MAX, QNST, TREE, SLQT, CARG.
- `05_calibration/base_rates.json` (outside-view anchor).

**Web (accessed 2026-12-09):**
- Q3-26 call summary: https://www.earningswhispers.com/transcript/EVER/Q32026
- Q3 recap: https://finviz.com/news/413759/everquote-crushes-q3-and-lifts-its-outlook-but-pays-for-an-agentic-ai-bet-with-thinner-margins-and-slower-q4-growth
- Call coverage: https://www.webull.com/news/15857967517375488 ; https://quartr.com/events/everquote-inc-ever-q3-2026_3sF3t3eD
- Analyst targets: https://au.investing.com/equities/everquote-consensus-estimates ; https://fintel.io/s/us/EVER
- AI initiatives:
  - https://finviz.com/news/400541/everquote-releases-new-white-paper-addressing-personal-ai-agents-and-the-future-of-pc-insurance-distribution
  - https://coverager.com/everquote-takes-minority-stake-in-waniwani/
  - https://finviz.com/news/380103/everquote-announces-commercial-partnership-with-waniwani-to-propel-pc-insurers-discoverability-and-engagement-across-agentic-ai-channels
- Insurify AI Agent Gateway: https://insurify.com/press/news/insurify-launches-ai-agent-gateway/
- EVER −10.9% on Insurify AI news: https://www.barchart.com/story/news/163157/why-everquote-ever-stock-is-down-today
- MediaAlpha Q3-26: https://www.sec.gov/Archives/edgar/data/0001818383/000181838326000263/maxq32026-investorsuppleme.htm ; https://finsee.ai/earnings/max/2026/q3/en/
- MediaAlpha ChatGPT app: https://www.barchart.com/story/news/1114669/mediaalpha-launches-the-insurance-industry-s-first-carrier-approved-conversational-ai-application-for-carriers-and-consumers
- QuinStreet FQ1-27:
  - https://www.zacks.com/stock/news/3026489/qnst-q1-earnings-call-highlights-higher-outlook-and-ai-strategy
  - https://coverager.com/quinstreet-auto-insurance-revenue-grows-42/
  - https://finviz.com/news/416480/quinstreet-crushes-q1-expectations-as-auto-insurance-accelerates-again-but-a-measured-raise-and-seasonal-q2-guide-temper-the-upside
- P&C cycle:
  - https://www.spglobal.com/market-intelligence/en/news-insights/articles/2026/1/us-p-c-2026-outlook-competition-revs-up-pricing-slows-on-road-ahead-96093698
  - https://www.bcg.com/publications/2026/soft-rates-and-big-risks-reshape-the-us-p-and-c-market
  - https://www.insurancejournal.com/news/national/2026/01/07/853351.htm
- Google Compare shutdown (2016):
  - https://www.insurancejournal.com/news/national/2016/02/23/399632.htm
  - https://www.insurancebusinessmag.com/news/google-compare-shutdown-isnt-automatic-victory-for-agents-28637.aspx
- Consumer complaints / legal:
  - https://www.bbb.org/us/ma/cambridge/profile/internet-marketing-services/everquote-inc-0021-122911
  - https://insurify.com/car-insurance/everquote-review/
  - https://www.insurancebusinessmag.com/us/news/risk-compliance-legal/agency-accuses-everquote-of-hijacking-its-name-in-google-ads-572912.aspx
  - https://thebearcave.substack.com/p/problems-at-everquote-ever (2020-10-15)
- Competitor partner counts: https://insurify.com/car-insurance/compare-car-insurance/smartfinancial-review/ ; https://www.thezebra.com/auto-insurance/insurance-guide/insurify-insurance-comparison-review/
