import sys, json, time
from concurrent.futures import ThreadPoolExecutor
import yfinance as yf
d = json.load(open("industry_universe.json"))
extra = """AAOI POET AXTI LPTH LASR IPGP CLFD OPTX LWLG ALMU COHR LITE FN CIEN SMTC MTSI CRDO ALAB NVTS AOSL POWI WOLF VICR DIOD VSH BELFB
PSIX BW AMSC PLPC MEI ALNT VPG IPWR PPSI POLA NVEE ESP KE FCEL BE EOSE MOD AAON SPXC THR LMB CECO LIQT CPSH ROG AEHR COHU FORM ACLS VECO UCTT ICHR
ASYS INTT CAMT PLAB AMKR TTMI PDFS ACMR SILC CRNT AVNW EXTR DGII ADTN MXL INDI AIP CEVA GSIT QUIK MRAM NVEC PENG OSS QMCO APLD WULF CIFR IREN HUT GLXY
CLSK BITF HIVE SITM RMBS AEIS POWL IESC ATKR NVT ENS TSSI SKYT ATOM PXLW KOPN MPTI RELL TGEN SMCI NTAP DAKT CTS KN BHE OLED SYNA SIMO HIMX IMOS NN
LUNA EMKR INFN SODI DZSI AIRG CMBM ITRN NOVT LYTS PRIM MYRG AGX ECG ORN MTRX GRNQ SPCB ATOMERA ARQQ VIAV CALX INSG AMPG BKSY CRNC LUMN IONQ
NBIS CRWV ALGM PI CRUS SLAB LSCC MCHP ON QRVO SWKS WOLF ESE HUBB ETN VRT GEV FTAI TLN VST CEG OKLO NNE SMR LEU BWXT ASPI XE""".split()
syms = sorted(set(list(d.keys()) + extra))
def get(s):
    for a in range(3):
        try:
            i = yf.Ticker(s).info
            if i and (i.get("marketCap") or i.get("regularMarketPrice")):
                keep = {k: i.get(k) for k in ["longName","country","exchange","quoteType","industry","sector","marketCap","currentPrice","regularMarketPrice","regularMarketTime",
                    "totalRevenue","revenueGrowth","grossMargins","operatingMargins","ebitdaMargins","profitMargins","totalCash","totalDebt","sharesOutstanding",
                    "fiftyTwoWeekHigh","fiftyTwoWeekLow","forwardPE","trailingPE","enterpriseValue","enterpriseToRevenue","freeCashflow","operatingCashflow","averageDailyVolume3Month","longBusinessSummary"]}
                keep["sym"] = s
                return keep
            return {"sym": s, "missing": True}
        except Exception as e:
            time.sleep(2 + 3*a)
    return {"sym": s, "error": True}
with ThreadPoolExecutor(8) as ex:
    res = list(ex.map(get, syms))
json.dump(res, open("enriched.json","w"))
print(len(res), sum(1 for r in res if r.get("missing") or r.get("error")))
