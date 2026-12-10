import sys
sys.path.insert(0, "/tmp/claude-0/s/834364320345/scratchpad/search/intl")
from secfacts import facts, series, M
C = {
 "rev": ["Revenues","RevenueFromContractWithCustomerExcludingAssessedTax","Revenue","RevenueFromContractsWithCustomers","SalesRevenueNet"],
 "gp": ["GrossProfit"],
 "oi": ["OperatingIncomeLoss","ProfitLossFromOperatingActivities"],
 "ni": ["NetIncomeLoss","ProfitLoss","ProfitLossAttributableToOwnersOfParent"],
 "cash": ["CashAndCashEquivalentsAtCarryingValue","CashAndCashEquivalents","CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"],
 "debt": ["LongTermDebt","LongTermDebtNoncurrent","Borrowings","NoncurrentPortionOfNoncurrentBorrowings","LongTermDebtAndCapitalLeaseObligations","ConvertibleNotesPayable","NoncurrentBorrowings"],
 "shares": ["EntityCommonStockSharesOutstanding","WeightedAverageNumberOfDilutedSharesOutstanding","WeightedAverageShares","AdjustedWeightedAverageShares"],
 "ocf": ["NetCashProvidedByUsedInOperatingActivities","CashFlowsFromUsedInOperatingActivities"],
}
def run(sym, keys=None, last=8):
    js = facts(sym)
    if not js: print(sym, "NO FACTS"); return
    print("=====", sym, M.get(sym), js.get("entityName"))
    for k, names in C.items():
        if keys and k not in keys: continue
        s = series(js, names)
        d = {}
        for r in s:
            kk = (r[1], r[2], r[3], r[4])
            if kk not in d or r[7] > d[kk][7]: d[kk] = r
        rows = sorted(d.values(), key=lambda r: (r[4], r[3] or ""))
        # keep only most recent concept name used
        if not rows: print(" ", k, "none"); continue
        latest_name = rows[-1][1]
        rows = [r for r in rows if r[1] == latest_name]
        print(" ", k, latest_name, rows[-1][2])
        for r in rows[-last:]:
            dur = ""
            if r[3]:
                import datetime as dt
                dd = (dt.date.fromisoformat(r[4]) - dt.date.fromisoformat(r[3])).days
                dur = f"{dd}d"
            print(f"     {str(r[3]):10s} {r[4]} {dur:5s} {r[5]:>18,.0f} {r[6]} {r[7]}")
if __name__ == "__main__":
    last = 8
    for s in sys.argv[1:]:
        try: run(s, last=last)
        except Exception as e: print(s, "ERR", e)
