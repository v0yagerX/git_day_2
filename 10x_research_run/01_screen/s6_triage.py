"""Step 6 (programmatic half): for each triage candidate, pull the latest earnings press release (8-K Item 2.02,
Exhibit 99.1) from EDGAR and extract catalyst / guidance / backlog / risk sentences. Writes data/triage/{T}.json.
The web-search half of triage is performed by the orchestrator and recorded in data/triage/web_notes.json."""
import json, re, html
import pandas as pd
from bs4 import BeautifulSoup
from common import *

TRI = DATA / "triage"; TRI.mkdir(exist_ok=True)
KW = {
    "guidance": r"\b(guidance|outlook|expects?|anticipat\w+|raising|raised|reaffirm\w*)\b",
    "backlog": r"\b(backlog|remaining performance obligations?|RPO|bookings|book-to-bill|order(s| intake)|awards?|pipeline)\b",
    "capacity": r"\b(capacity|facility|factory|plant|commission\w*|ramp\w*|expansion|production line|fab)\b",
    "contract": r"\b(contract|agreement|partnership|customer win|selected|purchase order|multi-year)\b",
    "margin": r"\b(gross margin|operating margin|EBITDA margin|record)\b",
    "risk": r"\b(tariff|impairment|restructur\w*|headwind|delay\w*|investigation|subpoena|going concern|covenant|material weakness)\b",
}

def exhibit_991(cik, acc):
    nod = acc.replace("-", "")
    idx = sec_text(f"https://www.sec.gov/Archives/edgar/data/{cik}/{nod}/{acc}-index.htm")
    if not idx: return None, None
    soup = BeautifulSoup(idx, "lxml")
    for tr in soup.find_all("tr"):
        tds = tr.find_all("td")
        if len(tds) >= 4 and tds[3].get_text(strip=True).upper().startswith("EX-99"):
            a = tds[2].find("a")
            if a and a.get("href"):
                href = a["href"]
                if "ix?doc=" in href: href = href.split("ix?doc=")[1]
                url = "https://www.sec.gov" + href
                return url, sec_text(url)
    return None, None

def sentences(text):
    text = re.sub(r"\s+", " ", text)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", text) if 40 < len(s) < 600]

def triage(sym, cik, k8):
    out = {"ticker": sym, "fetched_utc": now(), "press_releases": []}
    for fdate, acc, _ in (k8 or [])[:2]:
        url, raw = exhibit_991(int(cik), acc)
        if not raw: continue
        txt = BeautifulSoup(raw, "lxml").get_text(" ")
        txt = html.unescape(txt)
        sents = sentences(txt)
        hits = {k: [] for k in KW}
        for s_ in sents:
            for k, rx in KW.items():
                if re.search(rx, s_, re.I) and len(hits[k]) < 6: hits[k].append(s_[:400])
        out["press_releases"].append({"filed": fdate, "url": url, "chars": len(txt), "hits": hits})
    (TRI / f"{sym}.json").write_text(json.dumps(out, indent=1))
    return out

def main():
    tri = pd.read_csv(DATA / "triage_candidates.csv")
    for _, r in tri.iterrows():
        rec = json.loads((DATA / "enriched" / f"{r['symbol']}.json").read_text())
        o = triage(r["symbol"], r["cik"], rec.get("k8_earnings"))
        n = sum(len(v) for p in o["press_releases"] for v in p["hits"].values())
        print(r["symbol"], len(o["press_releases"]), "PRs", n, "snippets", flush=True)
    funnel("s6_triage_programmatic", candidates=len(tri), source="SEC EDGAR 8-K Item 2.02 Exhibit 99.1 press releases")

if __name__ == "__main__":
    main()
