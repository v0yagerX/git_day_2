import sys, json, gzip, pathlib
sys.path.insert(0, "/home/user/git_day_2/10x_research_run/01_screen")
from common import sec_json
D = pathlib.Path("/tmp/claude-0/s/834364320345/scratchpad/search/intl")
tk = json.loads((D/"tickers_exchange.json").read_text())
M = {r[2]: r[0] for r in tk["data"]}
def facts(sym):
    cik = M[sym]
    p = D/"cf"/f"{cik}.json.gz"
    if p.exists(): return json.loads(gzip.decompress(p.read_bytes()))
    js = sec_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{int(cik):010d}.json")
    if js: p.write_bytes(gzip.compress(json.dumps(js).encode()))
    return js
def series(js, names, unit=None, forms=None):
    out = []
    for tax in ("us-gaap", "ifrs-full", "dei"):
        for n in names:
            f = js.get("facts", {}).get(tax, {}).get(n)
            if not f: continue
            for u, vals in f["units"].items():
                if unit and u != unit: continue
                for v in vals:
                    if forms and v.get("form") not in forms: continue
                    out.append((tax, n, u, v.get("start"), v["end"], v["val"], v.get("form"), v.get("filed"), v.get("fp"), v.get("accn")))
    return out
def show(sym, names, last=12, unit=None):
    js = facts(sym)
    s = series(js, names, unit)
    # dedupe by (start,end,unit) keep latest filed
    d = {}
    for r in s:
        k = (r[1], r[2], r[3], r[4])
        if k not in d or r[7] > d[k][7]: d[k] = r
    rows = sorted(d.values(), key=lambda r: (r[4], r[3] or ""))
    for r in rows[-last:]:
        print(f"  {r[1][:45]:45s} {r[2]:6s} {str(r[3]):10s} {r[4]} {r[5]:>18,.0f} {r[6]} filed {r[7]}")
if __name__ == "__main__":
    sym = sys.argv[1]; names = sys.argv[2].split(","); last = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    print(sym, M.get(sym)); show(sym, names, last)
