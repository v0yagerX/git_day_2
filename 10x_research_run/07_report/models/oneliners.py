import json
d = {
 "AAOI": ("5x ($179.45) on ~120-126M diluted shares needs ~$21.5-22.6B market cap, ~1.2x the May-2026 bubble peak, and ~$8-13B revenue vs $747M TTM; red flag: $929M open capex commitments make the $550M ATM near the lows close to a requirement.", 0.12),
 "UPST": ("5x ($85.20) needs ~$10.2-11.1B equity: ~25% revenue CAGR, 3.7x GAAP net-margin expansion from 4.9% and a premium P/E, vs a Q4-26 guide of +3.5% YoY (-17% QoQ); red flag: modest founder buying offset by President/CFO/CLO selling.", 0.11),
 "MRAM": ("5x ($57.55) needs $1.64-1.73B equity, ~1.6x the closing-peak cap, or ~$255M revenue at a never-achieved 25% op margin, vs $69M TTM and -23% GAAP op margin; red flag: growth flattered by a non-recurring $40M government subcontract ending Nov-2028.", 0.10),
 "GLXY": ("5x ($52.25, 22% above the $42.86 all-time closing high) needs ~$21.7B equity (~$27-28B EV) and every bull input, including a second lease on uncontracted 830 MW; conservative case ~1.4x; red flag: single-tenant CoreWeave ($47.5B debt, $11B due 2027).", 0.10),
 "INOD": ("5x ($156.3) needs ~$6.4B equity: $1.57B revenue (34% CAGR) at 15% EBIT margin and 25x EBIT, vs $350M TTM revenue; red flag: FY26 guide implies Q4-26 revenue -17% QoQ and ~+10% YoY, with Q1-27 consensus +2.6%.", 0.10),
 "OSS": ("5x ($25.13) sits 20% above the euphoric June-2026 ATH, needing $750-880M equity and ~34-49% revenue CAGR for 5 years from FY26E $45.1M; red flag: $50M ATM (~40% of market cap) amid -$13.1M TTM operating cash flow.", 0.10),
 "APPS": ("5x ($37) needs $5.3-6.0B EV, i.e. FY31 adj. EBITDA ~$355-499M (2.4-3.3x the $150M FY27 guide midpoint) plus a 12-15x multiple; red flag: Nov-2026 revenue-only guide raise implies H2 FY27 adj. EBITDA -8% to +7% YoY; stock fell 36%.", 0.09),
 "FLNC": ("5x ($27.35) needs ~$5.17B equity, i.e. bull-case FY29 ~$420M EBITDA on $5.5B revenue at 14% GM or a mania multiple, vs FY26 2.8% GM and -$203M adj. EBITDA; red flag: leverage covenant from 2027-01-01 and revolver maturity 2027-11-22.", 0.09),
 "NNE": ("5x ($37.90) needs ~$2.35-2.65B equity, about the Oct-2025 nuclear-mania peak, with no commercial revenue before the early 2030s (FY26 revenue $1.2M); red flag: ~$550M net cash earmarked for $300-350M UIUC reactor capex, plus $373M unused ATM.", 0.09),
 "QVCG": ("5x ($41.50) needs ~$2.08B equity: revenue stabilising by 2028 or a >=5.6x EV/OIBDA re-rating while shrinking ~10%/yr, vs decline accelerating to -12.8% (Q3 ex-CBI); red flag: SVP and GoldenTree control 51.6%, capping upside.", 0.08),
 "URGN": ("5x ($143.55) needs ~$8.6B equity, i.e. ~$1.3-1.45B revenue by 2030 (~45% CAGR) vs $250M TTM, while ZUSDURI QoQ dollar adds shrink (+$21.2M, then +$17.6M); red flag: composition patents expire 2031, exclusivity June 2028.", 0.07),
 "UCTT": ("5x ($180.75), 27% above the June-2026 mania ATH, needs ~$10.75B equity: $5-7.5B revenue (2-3x TTM $2.44B) plus a 20-25x peak multiple on a 16% GM business; red flag: Q4 guide flat QoQ on a 13-week basis amid a sector-wide crash.", 0.07),
 "BW": ("5x ($21.15) needs ~$323-429M adj. EBITDA at 10-12x, 2.4-3.2x the FY-27 target and 4.5-6.0x TTM $71.9M; red flag: ~88% of $2.5B backlog is pre-revenue Base Electron, whose COD slipped 2028->2030 and receivable doubled.", 0.07),
 "RH": ("5x ($452.50) needs ~$9.66B equity, i.e. ~$1.0-1.2B adj. EBITDA at 12x/10x, at or above the FY2021 all-time peak (~$1.02B), vs ~$485M normalized TTM; red flag: 4.7x leverage with all $2.39B term loans due 2028-10-20.", 0.07),
 "FUN": ("5x ($55.10, above the $49.64 24m high) needs ~$10.5B EV, i.e. $1.05-1.165B adj. EBITDA at 10x/9x vs FY26E ~$758M with flat attendance; red flag: $5.25B adjusted net claims (6.9x EBITDA) against ~$100M FCF to common.", 0.06),
 "PGEN": ("5x ($23.48) needs ~$10.3B equity, i.e. ~$1.1-1.35B revenue vs $156.9M TTM (3,100-3,900 courses/yr vs ~830 run-rate) from one rare-disease product in a 27k depleting pool; red flag: VOCERYQ competitor launches Q1-2027 as QoQ growth slows to +37%.", 0.055),
}
out = {k: {"why_rejected": v[0], "p5_touch_skeptic": v[1]} for k, v in d.items()}
for k, v in d.items():
    n = len(v[0].split())
    print(k, n, "OVER" if n > 40 else "")
with open("/home/user/git_day_2/10x_research_run/06_search/skeptic_oneliners.json", "w") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
    f.write("\n")
