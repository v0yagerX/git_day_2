# Stage-4 judge resolved base case for CAL. Inputs cited in resolve_CAL.md.
import json
P0=8.90
def run(rev_path, m_path, mult, bb_per_yr, px_path, da=55.0, capex=52.0, dwc=12.0, sbc=13.2, div=0.28, nd0=229.7, sh0=35.44, rate=0.06, fees=1.5, tax=0.26):
    nd=nd0; sh=sh0; out=[]
    for y,(rev,m,px) in enumerate(zip(rev_path,m_path,px_path),start=1):
        ebit=rev*m; intexp=nd*rate+fees; ni=(ebit-intexp)*(1-tax)
        fcf=ni+da-capex-dwc
        gross_iss=sbc/px            # shares issued for SBC at that year's price
        bb_sh=bb_per_yr/px
        divs=div*sh
        nd=nd-fcf+divs+bb_per_yr
        sh=sh+gross_iss-bb_sh
        out.append(dict(year=y,rev=rev,margin=m,ebit=round(ebit,1),interest=round(intexp,1),ni=round(ni,1),fcf=round(fcf,1),net_debt=round(nd,1),shares=round(sh,2)))
    last=out[-1]; ev=mult*last['ebit']; eq=ev-last['net_debt']; price=eq/last['shares']
    return out, dict(ev=round(ev,1),equity=round(eq,1),price=round(price,2),x=round(price/P0,2))
rev=[2870,2885,2900,2915,2930]
base_m=[0.030,0.033,0.035,0.035,0.035]
px=[10,11.5,13,14.5,16]
b,bp=run(rev,base_m,6.5,12.0,px)
s1=run(rev,base_m,8.0,12.0,px)[1]
s2=run(rev,[0.03,0.035,0.04,0.04,0.04],6.5,12.0,px)[1]
s3=run(rev,[0.03,0.032,0.0325,0.0325,0.0325],6.0,12.0,px)[1]
res=dict(base=b,base_price=bp,sens_mult8=s1,sens_margin4=s2,sens_bear_inputs=s3)
# what 5x needs at year 5 with base net debt/shares
nd=b[-1]['net_debt']; sh=b[-1]['shares']
need=[(m,round((5*P0*sh+nd)/m,0)) for m in (6.5,7.5,8.0,10.0,11.0)]
res['ebit_needed_for_5x']=need
res['ebit_needed_for_10x']=[(m,round((10*P0*sh+nd)/m,0)) for m in (8.0,10.0,11.0)]
print(json.dumps(res,indent=1))
json.dump(res,open('judge_model_out.json','w'),indent=1)
