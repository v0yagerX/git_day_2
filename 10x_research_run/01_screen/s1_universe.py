"""Step 1: universe pull (yfinance screener paged per industry so each name carries sector/industry),
structural exclusions, SEC CIK mapping. Outputs data/universe_raw.csv, data/universe_clean.csv."""
import pandas as pd
from yfinance import EquityQuery as Q
from common import *

MC_LO, MC_HI = 150e6, 10e9
KEEP = ["symbol", "longName", "shortName", "quoteType", "exchange", "marketCap", "regularMarketPrice", "regularMarketTime",
        "averageDailyVolume3Month", "fiftyTwoWeekHigh", "fiftyTwoWeekLow", "sharesOutstanding", "currency", "financialCurrency",
        "firstTradeDateMilliseconds", "epsTrailingTwelveMonths", "trailingPE", "priceToBook"]
EXCL_INDUSTRY = {
    # GM/FCF/EV meaningless or 10x path implausible
    "Asset Management", "Banks—Diversified", "Banks—Regional", "Capital Markets", "Financial Conglomerates",
    "Insurance Brokers", "Insurance—Diversified", "Insurance—Life", "Insurance—Property & Casualty", "Insurance—Reinsurance",
    "Insurance—Specialty", "Mortgage Finance", "Shell Companies",
    "REIT—Diversified", "REIT—Healthcare Facilities", "REIT—Hotel & Motel", "REIT—Industrial", "REIT—Mortgage", "REIT—Office",
    "REIT—Residential", "REIT—Retail", "REIT—Specialty",
}
FLAG_INDUSTRY = {"Credit Services": "FINTECH_LENDER", "Financial Data & Stock Exchanges": "FIN_DATA"}

def main():
    from yfinance import EquityQuery as Q0
    vv = Q0("eq", ["region", "us"]).valid_values["industry"]
    rows = []
    for sector, inds in vv.items():
        for ind in sorted(inds):
            qs, tot = yf_screen_all([Q("btwn", ["intradaymarketcap", MC_LO, MC_HI]), Q("eq", ["industry", ind])], label=ind)
            for x in qs:
                d = {k: x.get(k) for k in KEEP}; d.update(sector=sector, industry=ind); rows.append(d)
            print(f"{sector:24s} {ind:45s} {tot:4d}", flush=True)
    df = pd.DataFrame(rows).drop_duplicates("symbol")
    df["fetched_utc"] = now(); df["src_quote"] = "yfinance screener (Yahoo)"
    # reference total without industry filter, to measure tagging coverage
    import yfinance as yf
    r = yf.screen(Q("and", [Q("eq", ["region", "us"]), Q("is-in", ["exchange", *LISTED]), Q("btwn", ["intradaymarketcap", MC_LO, MC_HI])]), size=1)
    total = r.get("total")
    df.to_csv(DATA / "universe_raw.csv", index=False)

    # SEC CIK map
    tick = sec_json("https://www.sec.gov/files/company_tickers_exchange.json", "company_tickers_exchange", max_age_h=24)
    cmap = {row[2].upper(): (row[0], row[1], row[3]) for row in tick["data"]}
    def cik_for(sym):
        for s in (sym, sym.replace("-", "."), sym.replace(".", "-"), sym.replace("-", "")):
            if s.upper() in cmap: return cmap[s.upper()][0]
        return None
    df["cik"] = df["symbol"].map(cik_for)

    df["adv_usd"] = df["averageDailyVolume3Month"] * df["regularMarketPrice"]
    reasons = []
    for _, r in df.iterrows():
        rs = []
        if r["quoteType"] != "EQUITY": rs.append("not_equity")
        if r["industry"] in EXCL_INDUSTRY: rs.append("excluded_industry")
        if pd.isna(r["adv_usd"]) or r["adv_usd"] < 2e6: rs.append("adv_lt_2m")
        if pd.isna(r["cik"]): rs.append("no_sec_cik")  # not an SEC filer -> cannot verify
        reasons.append(";".join(rs))
    df["excl_reason"] = reasons
    df["flag_industry"] = df["industry"].map(FLAG_INDUSTRY).fillna("")
    clean = df[df["excl_reason"] == ""].copy()
    clean.to_csv(DATA / "universe_clean.csv", index=False)
    counts = df["excl_reason"].str.split(";").explode().value_counts().to_dict()
    funnel("s1_universe", universe_total_reported=total, tagged_rows=len(df), coverage_pct=round(100 * len(df) / max(total, 1), 1),
           exclusion_counts=counts, clean_rows=len(clean),
           source="yfinance screener paged by industry; SEC company_tickers_exchange.json for CIK")
    print("TOTAL reported", total, "tagged", len(df), "clean", len(clean)); print(counts)

if __name__ == "__main__":
    main()
