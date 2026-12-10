# Fact-check disposition (applied 2026-12-10)

Source: `05_calibration/runs/factcheck.json` (65 issues), detailed in `07_report/factcheck_*.md`. The report was rebuilt from the corrected template, builder and memos.

Items without a specific note were applied as proposed. For template items, the fix is the checker's proposed wording, sometimes lightly edited; for memo items, it is the memo-file edit. Numbers in the new wording are read from data files where a token exists.

| # | Sev. | Where | Disposition |
|---|---|---|---|
| 0 | major | 0 Bottom line | Applied as proposed (template). |
| 1 | major | 0 Bottom line (why fell apart) | Applied as proposed (template). |
| 2 | major | 0 Bottom line (why fell apart) | Applied as proposed (template). |
| 3 | major | 0 Bottom line (why fell apart) | Applied as proposed (template). |
| 4 | major | 1 Executive summary table (MBUU row, Primary risk) | Applied: the Primary-risk column now shows the reconciliation judge's kill reason, which supersedes the red-team's text (builder). |
| 5 | major | 0 Bottom line (options) | Applied as proposed (template). |
| 6 | major | 0 Bottom line (why I stopped, line 3) and 5.3 | Applied. 5.3 also says the null reproduces only ~55-60% of the observed rate and that the crude estimate could be materially higher. |
| 7 | major | 0 Bottom line (why I stopped, line 3) | Applied as proposed (template). |
| 8 | major | 0 Bottom line and 5.2 | Applied in the template. conditional_rates.py docstring corrected and the script re-run (identical results; it now records n_cells_nonempty = 1,025 and the effective start range). |
| 9 | minor | 0 Bottom line (why I stopped) | Applied as proposed (template). |
| 10 | minor | 0 Bottom line (why I stopped, line 1) | Applied as proposed (template). |
| 11 | minor | 0 Bottom line (why I stopped, line 2) | Applied as proposed (template). |
| 12 | minor | 0 Bottom line and 5.2 | Applied: the non-empty cell count is now computed by conditional_rates.py and read by the builder. |
| 13 | minor | 5.1 | Applied as proposed (template). |
| 14 | minor | 5.3 | Applied as proposed (template). |
| 15 | minor | 1 Executive summary | Applied as proposed (template). |
| 16 | minor | 1 Executive summary and probability tables | Applied: half-up rounding on the stored decimal value; P0 with 2 decimals (3 where needed, e.g. TWI $4.525) (builder). |
| 17 | minor | 1 Probability detail | Applied as proposed (template). |
| 18 | minor | 0 Bottom line (why fell apart) | Applied as proposed (template). |
| 19 | minor | 0 Bottom line (why fell apart) | Applied with different wording. I could not trace the proposed '~3x today's EBIT' to the sources, so the line uses resolve_CAL.md's figures instead: 5x equals the $44.51 all-time high and needs $208-222M of EBIT at 7.5-8x, vs TTM adjusted $62.8M. |
| 20 | minor | 0 Bottom line (why fell apart) | Applied as proposed (template). |
| 21 | minor | 0 Bottom line (why I stopped) | Applied: the claim of a commitment at the start was removed. Both places now say the run stopped after one bounded round because of the Section 5 evidence computed in that round, and that the stopping rule was not recorded in advance. |
| 22 | major | Section 2 intro (line 143) | Applied (template, with the memo base range and the list of higher-base non-memo names computed by the builder). |
| 23 | major | TWI memo, 'At a 2x bar ($9.08)' | Applied as proposed (memo_file). |
| 24 | minor | Section 2 intro and memo headers/kill-criteria lines (ANGX, LEGN, PHAT | Applied as proposed (memo_file). |
| 25 | minor | ANGX memo, 'What must be true for 10x' | Applied as proposed (memo_file). |
| 26 | minor | LEGN memo, consistency checks | Applied as proposed (memo_file). |
| 27 | minor | TWI memo, 'Weighting and earlier stages' | Applied as proposed (memo_file). |
| 28 | minor | TWI memo, risk 4 'Refinancing and dilution' | Applied as proposed (memo_file). |
| 29 | minor | MBUU memo, risk 1 | Applied as proposed (memo_file). |
| 30 | minor | MBUU memo, 'The rough odds of 2x are below 50%' | Applied as proposed (memo_file). |
| 31 | minor | MBUU memo, risk 4 | Applied as proposed (memo_file). |
| 32 | major | 4 (and Appendix B) | Applied: counts are now computed from the rows (318 notes; 282 individually named plus 47 grouped-only tickers, 329 unique). This follows checker C's convention; checker D's 291 counted differently. |
| 33 | major | 6 Appendix B vs 4 | Applied by annotation rather than exclusion: rows for tickers that another lens advanced say so and point to Section 4. |
| 34 | minor | 3 (resolution table header) | Applied: the column header now reads 'Independently re-checked by the judge?', and the Section 3 intro says the flag is self-reported and that some checks used yfinance. |
| 35 | minor | 3 (resolution table) | Applied: evidence cap raised to 3 sentences / 450 characters. |
| 36 | minor | 3 (resolution table) | Applied: evidence cap raised to 3 sentences / 450 characters. Some very long evidence cells still end in '...'; the full text is in resolve_*.md. |
| 37 | minor | 3 (resolution table) | Applied: OMDA margin row shows 'bear (facts); margin split, closer to bear' (builder override, with a comment citing this item). |
| 38 | minor | 3 (errors list) | Applied: heading changed. The ERO model note is listed separately, giving 101 discrepancies plus 1 model note. |
| 39 | minor | 4 (search table) and 6 (graveyard) | Applied as proposed (builder_or_data). |
| 40 | minor | 4 (text and table) | Applied as proposed (template). |
| 41 | minor | 6 (graveyard intro) | Applied as proposed (template). |
| 42 | minor | 6 Appendix B | Applied: reasons now use 2 sentences / 300 characters. |
| 43 | major | 7.4 (also 5.1, Section 0) | Applied after I re-ran 07_report/models/factcheck/D/base_rates_exfin.py and touch_sampling.py. Both reproduce: 7.84% vs 5.83%, and an any-time touch is 1.15-1.22x the month-end rate. |
| 44 | major | 7.4 | Applied as proposed (template). |
| 45 | major | 7.3 / 7.4 (missing limitation) | Applied as proposed (template). |
| 46 | major | 7.4 (missing limitation); Section 3 Re-verified column | Applied as proposed (template). |
| 47 | major | Section 1 ranking; Section 2; LEGN memo | Applied: ranking note added to Section 1 and the Section 2 intro. LEGN memo's '#2 of 12' is qualified. |
| 48 | major | Header; 7.1; TWI memo | Applied: the scratch models and outputs were copied to 07_report/models/ and the pickles are committed. memo_TWI.md now points to the workspace path. Other agent files keep their /tmp citations; a mapping note in 7.1 covers them. Fetched filing text was not kept. |
| 49 | major | 7.4 (missing limitation) | Applied as proposed (template). |
| 50 | major | 7.1 s1 / 7.5 (undisclosed deviation) | Applied as proposed (template). |
| 51 | major | 7.2 | Applied: the agent count is read from factcheck.json and the row wording was updated. |
| 52 | major | 0 | Applied as proposed (template). |
| 53 | major | 0 | Applied as proposed (template). |
| 54 | major | 0 | Applied as proposed (template). |
| 55 | minor | 0 vs 7.5 | Applied as proposed (template). |
| 56 | minor | 7.1 | Applied as proposed (template). |
| 57 | minor | 7.1 | Applied as proposed (template). |
| 58 | minor | 7.3 | Applied as proposed (template). |
| 59 | minor | 7.4 | Applied as proposed (template). |
| 60 | minor | 0 and 3 | Applied: classified automatically into P0-timing restatements and substantive errors. With the ERO model note excluded, the count is 101 = 91 + 10. |
| 61 | minor | 7.2 / header | Applied for every workflow with a run JSON. tenx-skeptic-oneliners has no run JSON, so its count (1) stays typed, with a note. |
| 62 | minor | 4 / Appendix B | Applied: see item 32. |
| 63 | minor | 6 | Applied as proposed (template). |
| 64 | minor | 7.1 / screen_report.md §2 (Stage-1 cross-check) | Not fixed in s8_report.py. Section 7.1 now states that the screen_report exclusion counts overlap and do not sum to the 1,420 removed. |

## Verification round (`tenx-factcheck-verify`, 2 agents)

A second pass checked that each correction above landed in the rebuilt report and looked for new errors. It confirmed 56 of the 65 corrections as correct. It reported 10 remaining problems (1 major): 9 on the other corrections and 1 new error. All are fixed in this version:

| Ref | Problem | Fix |
|---|---|---|
| 19 (major) | The rewritten CAL line called 7.5-8x a "record-level" multiple; CAL traded at 10-12x in 2014-18. | The record is the EBIT ($214.3M, FY22); the line now gives both routes ($208-222M at 7.5-8x or $151-167M at 10-11x). |
| 5 | Section 0 paraphrased the MBUU memo's "a coin flip at best" as "about a coin flip". | Quoted exactly, with the 52.6% empirical-cell figure. |
| 24 | The TWI memo still said "removes TWI from the watchlist". | Now reads "Any trip confirms the Kill". |
| NEW | 5.1 said every chain starts from 5.83%; ERO (9.5%) and TWI (8.4%) do not. | Corrected to 10 of 12, with the two exceptions named. |
| 44 | 7.4 said MBUU's and CAL's anchors are cap-bucketed. | Only their uplift multipliers are; wording fixed. |
| 45 | 7.4 said CRON and KLIC red-teams used SEC/IBKR/yfinance only. | Both fetched the bull's cited URLs (transcripts; for CRON, the Israeli duty decision); wording fixed. |
| 59 | KLIC's "$58.95 close" was IBKR's prior-day close. | Uses the 2026-12-09 regular-session close of $59.28 (yfinance, as in resolve_KLIC.md). |
| 43 | 7.4's "(7.84% vs 5.83% without them)" read inverted. | Reworded. |
| 36 | Three split rulings still dropped one side of the evidence. | Split and unresolved rulings now show the full evidence when short, otherwise the first 2 and last 2 sentences. |
| 48 | Four cited scratch outputs had not been copied. | Copied into `07_report/models/` and named in 7.1. |
