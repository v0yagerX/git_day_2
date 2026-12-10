import yfinance as yf, json, time
tk = "AVAV KTOS RKLB ASTS BKSY SPIR PDYN DPRO SPAI BYRN AIRO CVU AIRI OPXS BBAI CTM SIDU MNTS DRS LOAR MOG-A CW ESLT TDY AXON HII ATI CRS ERJ NOC PSN SAIC CACI LDOS KBR BAH TXT HXL WWD TGI SPR ASLE ISSC IA DFLI AERO MYNA NUBU LASR COHR POWL ESE AOS VSAT IRDM GSAT SATS LLAP TSAT VOYG FLY KRMN NPK AMTM AAPG ARQQ TRNS UAVS AGEAG ZENA MOB SLDP DRSHF LHX GD KAMN TATT CODA ADTN HWM PLTR OUST QS MVIS LUMN".split()
out={}
for t in tk:
    try:
        fi=yf.Ticker(t).fast_info
        out[t]=dict(px=fi.get('lastPrice'), cap=fi.get('marketCap'), hi=fi.get('yearHigh'), lo=fi.get('yearLow'), exch=fi.get('exchange'))
    except Exception as e:
        out[t]=str(e)[:80]
    time.sleep(0.15)
json.dump(out,open('extra.json','w'),indent=1,default=str)
for k,v in out.items():
    if isinstance(v,dict) and v['cap']:
        print(k, round(v['cap']/1e6), v['px'] and round(v['px'],2), v['hi'] and round(v['hi'],2), v['lo'] and round(v['lo'],2), v['exch'])
    else: print(k, v)
