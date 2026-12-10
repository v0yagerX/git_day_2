### 1. ANGX - Angel Studios, Inc. (research memo: Kill, not on the watchlist; does not meet the >50% bar)

**Research memo only (Kill; not on the watchlist), NOT a buy recommendation.** The reconciliation gave a straight Kill (`resolve_ANGX.md`). Verdict for the 5-10x mandate: **KILL**. Reconciled P5_touch is **4.7%**, about 10x below the >50% CIO bar. Resolved base-case Year-5 multiple is **1.13x**; probability-weighted, **0.89x** (`07_report/resolve_ANGX.md`).

**P0 = $4.63:** IBKR `get_price_snapshot`, conid 812853295, SMART, REALTIME; last print ts 1796849999 = 2026-12-09 20:59:59 UTC; prior close $4.40. Re-fetched in this task on 2026-12-10 ~00:20 UTC with the same last print, so it matches resolve_ANGX.md. 5x = **$23.15** (4.0x the IBKR 52-week high of $5.75); 10x = **$46.30**.

#### Core variant perception
**What the market may be underestimating:** the Angel Guild is a prepaid, recurring subscription engine, not a hit-driven studio. It has **2.94M** paying members (+86% YoY), **$98.5M** of deferred revenue (+94%) and ~**$484M** of Guild ARR (2.94M x $13.73 TTM ARPU x 12). Guild S&M fell from **79.5% to 51.2%** of Guild revenue (9M-25 to 9M-26), and the 9M operating loss narrowed from **-$92.9M to -$31.5M**. On run-rate alone, FY27 consensus revenue of $682.5M (+25%) looks beatable, and FY27 could be the first GAAP-profitable year (single-analyst consensus EPS is -$0.23). Insiders bought ~$10.5M on the open market in Aug-Nov 2026. Sources: ANGX_bull.md §1-2, §4, §7; resolve_ANGX.md note 4.

**Reconciled view: the growth is real, but it does not carry the stock to 5x, and much of it is already priced.** All 5 analysts rate it Buy, with a mean target of $8.2 (1.77x P0). Absolute net adds are **shrinking YoY**: 939K in 9M-26 vs 1,030K in 9M-25, and Q3's 335K was below Q2's 390K. S&M intensity is **rising again**: 49.2% → 54.7% → 57.9% of revenue from Q1 to Q3-26. Royalties are a structural **24.1%** of revenue. TTM FCF is **-$13.4M**: 9M OCF leaned on +$29.4M of accrued royalties and +$32.0M of deferred revenue. Shares have compounded at **+18.1%/yr** (resolve_ANGX.md notes 1-4 and §5). The variant view holds only as "upside to a ~1-2x base case", not as a 5-10x thesis.

#### Verified 5x/10x math bridge
**Inputs:** FY26E revenue $545.6M (consensus), YE26 net debt ~$25.7M, and 210.7M TSM diluted shares at P0. Bull-dossier prices are restated to P0 $4.63. "Derived" means arithmetic on file inputs done in this task.

| Case (fiscal year) | Revenue | Op. margin | Net income / FCF | Diluted shares (dilution) | Exit multiple | Net cash (+) / debt (-) | Implied price | x P0 | Source |
|---|---|---|---|---|---|---|---|---|---|
| Bear Y3 (FY29) | $650M | 0% | -$12M / $11M | 250.7M (6%/yr) | 0.7x EV/S | -$33M | $1.68 | 0.36x | ANGX_bull.md §5 bear (resolve has no Y3 bear) |
| Bear Y5 (FY31), P = 0.40 | ~$719M (+15/7/4/2/1%) | ~2% | EBIT ~$14M; NI/FCF not specified | 282M (6%/yr) | 0.6x EV/S (GAIA 0.62x) | -$50M | $1.35 (derived) | 0.29x | resolve_ANGX.md §3 scenario set |
| **Base Y3 (FY29), reconciled** | $886M | 4% | ~$29M / $57M | 240.5M (4.5%/yr) | 1.0x EV/S or 14x EBIT | +$31M | $2.17-$3.81 (derived) | 0.47-0.82x | resolve_ANGX.md §3 |
| **Base Y5 (FY31), reconciled, P = 0.584** | **$1,033M** | **8%** | **~$80M / $106M** | **262.6M (4.5%/yr from 210.7M)** | **14x EV/EBIT = 1.12x EV/S** | **+$220M** | **$5.24** | **1.13x** | resolve_ANGX.md §3 |
| Bull Y3 (FY29) | $1,599M | 15% | $237M / $352M | 244.0M (2%/yr on 229.95M all-in) | 4.5x EV/S (= 30x EBIT) | +$731M | $32.49 | 7.02x | ANGX_bull.md §5 10x-bull |
| Bull Y5 (FY31), 5x threshold, P = 0.016 | >= $1.8B (27% CAGR) | >= 15% | EBIT >= $270M; NI/FCF not specified | ~255M (TSM at 5x price) | >= 20x EBIT (= 3.0x EV/S) | ~+$500M (derived: $5.9B equity - $5.4B EV) | $23.15 | 5.0x | resolve_ANGX.md header and §3 |
| Bull Y5 (FY31), 10x path | $2,799M | 22% | $528M / $709M | 253.9M (2%/yr) | 4.0x EV/S (= 18.2x EBIT) | +$1,955M | $51.79 | 11.19x | ANGX_bull.md §5 (resolve rejects its 2% dilution, 22% margin and 4x EV/S) |

**Cross-checks at P0 $4.63:** the bull base ($8.72 = 1.88x) and the red-team base ($4.11 = 0.89x) bracket the reconciled 1.13x. The bull's own inputs, run through the reconciled cash mechanics, give only **1.96x** (resolve_ANGX.md §3).

**What must be true for 5x:** ~$5.9B of equity on ~255M shares. That needs FY31 revenue >= $1.8B (27% CAGR; ~7-8M members vs 2.94M today), an operating margin >= 15% with royalties still ~24% (S&M falling from ~54% to well under 40% of revenue), >= 20x EBIT, and dilution <= ~3%/yr. None of this is in consensus (ANGX_bull.md §5; resolve_ANGX.md §3).

**What must be true for 10x:** ~$11.8B of equity (derived: $46.30 x ~254M shares). That needs FY31 revenue >= $2.5-2.8B (~36-39% CAGR; ~12M+ members, so international scale), an operating margin >= 20-22%, >= 4x EV/S, and dilution <= 2%/yr against an 18.1%/yr history (ANGX_bull.md §5).

#### Key bear counterarguments
1. **Cash flow is mostly working capital.** 9M-26 FCF excluding working-capital changes was **-$22.5M**; TTM FCF was -$13.4M. Accrued royalties owed to filmmakers rose from $35.7M to $65.1M in nine months and must normalize (ANGX_bear.md §1; resolve_ANGX.md note 1).
2. **Dilution is built into the capital structure.** Shares have grown +18.1%/yr since 12/31/24. ~$149M of the ATM is unused, and equity was sold at **$2.10** in Apr-2026. The lender's tranches are conditioned on new equity, the equity plan has a 3% evergreen, and the Homestead (~4.6M shares) and HB LLC (~1.4M) related-party roll-ups are pending (ANGX_bear.md §2; resolve_ANGX.md note 2).
3. **Margins are structurally capped.** Royalties take 24.1% and S&M 54.4% of 9M-26 revenue. The best GAAP operating margin ever is -2.3% (Q1-26). 12% would need S&M at ~38% of revenue, with no trend toward it (resolve_ANGX.md note 3).
4. **The niche is hit-dependent and contested.** FY24 revenue fell **-52%** after Angel lost *The Chosen*. Amazon-distributed Wonder Project charges $8.99/mo vs Angel's $13.73 ARPU. Churn and CAC have never been disclosed (ANGX_bear.md §3).
5. **Governance and the balance sheet are weak.** The 10-vote founder Class B shares also block a takeover premium. An insider-owned P&A lender charges 10-15% per 80-120-day draw. $31.5M of goodwill came from buying insider-linked suppliers. $45.6M of cash sits against a $30M covenant, and amortization starts Nov-2027 (ANGX_bear.md §1-2).

**Where the red-team overstated** (resolve_ANGX.md §2): theatrical was **+$2.9M** before royalties, not negative. The $41.7M of 2028 royalty minimums are a guarantee offset by earned royalties, so only a shortfall costs cash.

**Does the upside justify the risk? Not at the CIO bar** (4.7% vs >50%). **At a 2x bar ($9.26), still no:**
- **Fundamentals:** the base case reaches 1.13x at Y5 (0.89x probability-weighted), and the bull's own inputs reach 1.96x. Sell-side mean and median targets ($8.2 / $9.0) equal 1.77x / 1.94x.
- **Mechanical bound:** a risk-neutral GBM (r = 4%, 5 years; the same method reproduces the red-team's 13.9% 5x-touch bound; computed in this task) gives P(touch >= 2x) of **46% at the red-team's 70.5% IV** (41% at 50% vol) and P(terminal >= 2x) of 14-16%. These are ceilings: the empirical 5x-touch anchor (5.8%) is under half the GBM 5x figure.
- **Conclusion:** a 2x touch is plausible but below even odds. It becomes interesting only if the revisit trigger fires: 2 straight quarters of GAAP operating income > 0, Guild S&M < 45%, and no equity issued below $5 (resolve_ANGX.md §5).

#### Three falsifiable kill criteria
Adopted from the red-team's K1-K3 (ANGX_bear.md §7), consistent with resolve_ANGX.md. Any trip confirms the Kill.

| # | KPI (filing source) | Kill threshold | Window |
|---|---|---|---|
| K1 | Paying Angel Guild members (quarterly release, 10-K/10-Q) | < **3.15M at 12/31/26** (Q4 net adds < ~210K vs ~421K in Q4-25), or < **3.50M at 6/30/27** | Q4-26 release (~Mar-2027) and Q2-27 release (~Aug-2027) |
| K2 | GAAP operating income; Guild S&M as % of Guild revenue (Ex-99.1) | **No quarter of GAAP operating income > 0 in Q1-Q3 2027, AND Guild S&M >= 50% in >= 2 of those 3 quarters.** Early fail: FY26 adjusted EBITDA loss > $25M (worse than guide). | FY26 release through the Q3-27 10-Q (~Nov-2027), 4 quarters |
| K3 | Dilution and liquidity (10-Q/10-K cover, equity note, balance sheet, guarantee note) | Any one of:<br>- basic shares > **212.0M** on any cover (excluding Homestead merger shares)<br>- any ATM or underwritten sale priced < **$5.00**<br>- quarter-end cash < **$35M**<br>- any accrued minimum-royalty shortfall or Angel Backstop cash payment | Next 4 quarterly filings (Q4-26 to Q3-27) |

#### Catalyst calendar
| Date | Event | KPI to watch |
|---|---|---|
| 2026-12-31 | Trinity tranche 3 ($20M) deadline; conditional on minimum ARR plus new equity (10-Q Note 5) | Drawn or lapsed; any equity issued to qualify (K3) |
| Dec-2026 to Jan-2027 | Holiday slate. *Drummer Boy* was at $20.9M domestic through 12/08. *Hershey* and *Zero A.D.* dates are UNVERIFIED. | Q4 Guild net adds vs ~421K in Q4-25 (K1) |
| Feb-2027 | Angel P&A LLC (insider lender) commitment ends | Replacement P&A funding terms |
| 2027-03-11 (yfinance estimate, not company-confirmed: UNVERIFIED) | Q4/FY26 results and FY26 10-K; first SOX 404(b) auditor attestation | Members >= 3.15M; FY26 adjusted EBITDA loss < $25M; Q4 revenue vs $159.7M consensus; control findings |
| Apr-2027 (UNVERIFIED) | CinemaCon 2027 slate (<= 12 releases; *FING!*, *Fablehaven*) | Slate size and tentpole quality |
| 2027-05-01 | $6.18M convertible matures (converts at $6.13; holder controlled by director Sarowitz) | Cash vs share settlement |
| ~May-2027 (UNVERIFIED) | Q1-27 10-Q | First positive GAAP operating income? Guild S&M % (K2) |
| 2027-06-30 | Trinity tranche 4 ($20M) deadline; K1 checkpoint | Members >= 3.50M; equity raised |
| Date UNVERIFIED | Homestead / HB LLC closing: ~4.6M + ~1.4M related-party shares, Homestead's at a $6.13 reference price | Pricing vs market; share count vs K3 |
| Nov-2027 | Trinity amortization begins (~$1.7M/mo); Q3-27 10-Q (~Nov, UNVERIFIED) | Cash vs the $30M covenant and the $35M K3 floor; ATM use |
| 2028 | $41.7M of minimum royalty guarantees fall due | Shortfall accrual ("reasonably possible", not currently estimable) |

#### Probability
Bull **P5_touch 8% / P5_terminal 3% / P10_touch 2%** (ANGX_bull.md §6; the 2% was rounded up from 1.6%) | Red-team **4.0% / 1.3% / 0.7%** (ANGX_bear.md §8) | **Reconciled 4.7% / 1.6% / 0.8%** (resolve_ANGX.md §4).

**Reconciled P5_touch chain** (resolve_ANGX.md §4): anchor 5.83% (base_rates.json median; survivors-only, so biased up) → x0.80 survivor bias and de-SPAC = 4.66% → x1.30 volatility (52-week range $2.045-$5.75) = 6.06% → x1.30 recurring hypergrowth (TTM revenue +104%) = 7.88% → x1.10 insider buying (~$10.5M) = 8.67% → x0.75 dilution (shares +18.1%/yr) = 6.50% → x0.80 margin cap (royalties 24.1%, S&M 54.4%) = 5.20% → x0.90 governance (10-vote Class B) = **4.68%**.

**Consistency checks:** P5_terminal (1.6%) = P(bull) (1.6%); P10_touch (0.8%) <= P5_touch; fails the >50% bar by ~10x.
