"""Step 2: loose, recall-oriented archetype membership via server-side screener filters (Yahoo / S&P data).
Thresholds are re-enforced later on SEC as-reported data (Step 3/4). Output: data/prefiltered.csv"""
import pandas as pd
from yfinance import EquityQuery as Q
from common import *

mc = lambda lo, hi: Q("btwn", ["intradaymarketcap", lo, hi])
GROWTH25 = Q("or", [Q("gt", ["totalrevenues1yrgrowth.lasttwelvemonths", 25]), Q("gt", ["quarterlyrevenuegrowth.quarterly", 25])])
GROWTH15 = Q("or", [Q("gt", ["totalrevenues1yrgrowth.lasttwelvemonths", 15]), Q("gt", ["quarterlyrevenuegrowth.quarterly", 20])])
C_INDUSTRIES = [
    # power / grid / energy transition
    "Electrical Equipment & Parts", "Utilities—Independent Power Producers", "Utilities—Renewable", "Uranium", "Solar",
    "Oil & Gas Equipment & Services",
    # compute / semis / networking
    "Semiconductors", "Semiconductor Equipment & Materials", "Communication Equipment", "Electronic Components",
    "Computer Hardware", "Scientific & Technical Instruments",
    # aerospace / defense / industrial automation / build-out
    "Aerospace & Defense", "Specialty Industrial Machinery", "Engineering & Construction", "Metal Fabrication",
    "Building Products & Equipment", "Pollution & Treatment Controls", "Infrastructure Operations", "Security & Protection Services",
    "Industrial Distribution",
    # materials bottlenecks
    "Copper", "Other Industrial Metals & Mining", "Specialty Chemicals",
]
QUERIES = {
    "A_core":   [mc(200e6, 5e9), GROWTH25, Q("gt", ["grossprofitmargin.lasttwelvemonths", 45]), Q("gt", ["totalrevenues.lasttwelvemonths", 30e6])],
    "A_gmexp":  [mc(200e6, 5e9), GROWTH25, Q("btwn", ["grossprofitmargin.lasttwelvemonths", 30, 45]), Q("gt", ["totalrevenues.lasttwelvemonths", 30e6])],
    "B_cheap":  [mc(150e6, 5e9), Q("gt", ["ebitda.lasttwelvemonths", 0]),
                 Q("or", [Q("lt", ["lastclosetevebitda.lasttwelvemonths", 7]), Q("lt", ["lastclosetevtotalrevenue.lasttwelvemonths", 0.8])])],
    "OCF_pos":  [mc(150e6, 5e9), Q("gt", ["cashfromoperations.lasttwelvemonths", 0])],
    "C_core":   [mc(150e6, 10e9), Q("is-in", ["industry", *C_INDUSTRIES]), GROWTH15],
    "INS10":    [mc(150e6, 10e9), Q("gt", ["pctheldinsider", 10])],
    "INS25":    [mc(150e6, 10e9), Q("gt", ["pctheldinsider", 25])],
}

def main():
    uni = pd.read_csv(DATA / "universe_clean.csv")
    sets, totals = {}, {}
    for k, ex in QUERIES.items():
        qs, tot = yf_screen_all(ex, label=k)
        sets[k] = {x["symbol"] for x in qs}; totals[k] = tot
        print(k, tot, len(sets[k]), flush=True)
    for k, s in sets.items():
        uni[k] = uni["symbol"].isin(s)
    uni["dd_from_52wh"] = 1 - uni["regularMarketPrice"] / uni["fiftyTwoWeekHigh"]
    uni["B_drawdown"] = uni["OCF_pos"] & (uni["dd_from_52wh"] >= 0.5) & uni["marketCap"].between(150e6, 5e9)
    uni["pre_A"] = uni["A_core"] | uni["A_gmexp"]
    uni["pre_B"] = uni["B_cheap"] | uni["B_drawdown"]
    uni["pre_C"] = uni["C_core"]
    pre = uni[uni["pre_A"] | uni["pre_B"] | uni["pre_C"]].copy()
    pre["prefilter_utc"] = now()
    pre.to_csv(DATA / "prefiltered.csv", index=False)
    funnel("s2_prefilter", server_side_totals=totals,
           in_clean_universe={k: int(uni[k].sum()) for k in ["A_core", "A_gmexp", "B_cheap", "B_drawdown", "C_core", "INS10"]},
           pre_A=int(uni.pre_A.sum()), pre_B=int(uni.pre_B.sum()), pre_C=int(uni.pre_C.sum()), union=len(pre),
           c_industries=C_INDUSTRIES, source="yfinance screener (Yahoo / S&P Capital IQ fundamentals)")
    print("union", len(pre), "A", int(uni.pre_A.sum()), "B", int(uni.pre_B.sum()), "C", int(uni.pre_C.sum()))

if __name__ == "__main__":
    main()
