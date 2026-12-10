import json
exec(open('judge_model.py').read().split("rev=[2870")[0])
# bear: margins stuck ~1.5%, no buybacks, dividend held 2 yrs then cut (approximated by div=0.11 avg)
bear,bp=run([2800,2760,2720,2690,2650],[0.02,0.018,0.016,0.015,0.015],6.5,0.0,[8,7,6,5.5,5],div=0.11)
# bull: Famous recovers, BP holds ~11%, margin to 7.0% by FY31, buybacks $50M/yr at rising prices, multiple capped 7.5x
bull,bu=run([2950,3050,3150,3250,3350],[0.035,0.045,0.055,0.065,0.07],7.5,50.0,[12,18,26,34,42])
# bull variant: 5.5% margin at a 2014-18-style 10.5x
bull2=run([2950,3050,3150,3250,3350],[0.035,0.045,0.05,0.055,0.055],10.5,50.0,[12,18,26,34,42])[1]
print('bear',bear[-1],bp); print('bull',bull[-1],bu); print('bull 5.5%@10.5x',bull2)
json.dump(dict(bear=bear,bear_px=bp,bull=bull,bull_px=bu,bull_alt=bull2),open('judge_scen_out.json','w'),indent=1)
