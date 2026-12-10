import json, time, sys
import yfinance as yf
from concurrent.futures import ThreadPoolExecutor
g = json.load(open('hc_growth.json'))
ideas = """AXSM ARDX MIRM KRYS SPRY AQST VERA ALT DAWN RYTM ADMA MDXG PRCT ATEC SIBN AXGN LUNG TNDM LQDA ESPR GERN APLS MIST DERM TNXP SLNO CRNX KNSA AUPH AKBA KALV LENZ RXST CVRX NYXH LUCD NPCE ECOR SGHT CSTL TCMD CLPT STIM HYPR AMLX RIGL CPRX DVAX HRTX VCEL ORGO OCUL TRVI ALDX NVCR IRTC INSP GRAL ELMD OM TMCI ARAY INGN SMLR NNOX SRDX BVS SERA VMD ZYXI TGTX IRWD INVA EOLS OCS ACRS ANIP ASRT PCRX SUPN COLL HRMY EBS AMRX DYN EYPT ACLX ARCT RCKT VRDN SRRK CAPR ARWR INMD LMAT ATRC AORT TELA PDEX BSGM STXS NEOG AVNS NTLA BLFS PAHC CERS ANGO LIVN AXNX CDMO IRMD UFPT KIDS OFIX ZIMV VREX SKIN BTMD ACHC FNA NARI SILK RDNT GKOS QDEL TXG ICUI MYGN NTRA GH VCYT TWST PACB BLLN AVDL OPTN CDTX CMRX MLYS SNDX IMCR AGIO NUVB PGEN URGN ZVRA XERS IOVA DCTH ETON HROW MNKD TARS ARQT PROF TMDX CBLL KMTS HTFL CARL BBNX BWAY CLPT ESTA BFLY ALHC MESO TLX""".split()
syms = sorted(set(g) | set(ideas))
excl = set(json.load(open('/home/user/git_day_2/10x_research_run/06_search/seen_r1.json'))) | {"RLX"}
syms = [s for s in syms if s not in excl]
keys = ["shortName","country","industry","exchange","quoteType","currentPrice","marketCap","totalRevenue","revenueGrowth","grossMargins","operatingMargins","ebitdaMargins","profitMargins","totalCash","totalDebt","sharesOutstanding","fiftyTwoWeekHigh","fiftyTwoWeekLow","freeCashflow","operatingCashflow","averageVolume","enterpriseValue"]
def get(s):
    for a in range(3):
        try:
            i = yf.Ticker(s).info
            return s, {k:i.get(k) for k in keys}
        except Exception as e:
            time.sleep(3*(a+1))
    return s, None
with ThreadPoolExecutor(6) as ex:
    res = dict(ex.map(get, syms))
json.dump(res, open('enriched.json','w'), default=str, indent=0)
print(len(res), sum(1 for v in res.values() if v))
