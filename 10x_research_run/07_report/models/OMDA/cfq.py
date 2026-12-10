import json,sys
cf=json.load(open('cf.json'))
g=cf['facts']['us-gaap']
def inst(tag):
    if tag not in g: return {}
    out={}
    for u,arr in g[tag]['units'].items():
        for a in arr:
            if 'start' not in a:
                out[a['end']]=(a['val'],a['form'],a['accn'])
    return out
def dur(tag,qonly=False):
    if tag not in g: return {}
    out={}
    for u,arr in g[tag]['units'].items():
        for a in arr:
            if 'start' in a:
                from datetime import date
                s=date.fromisoformat(a['start']);e=date.fromisoformat(a['end'])
                d=(e-s).days
                out[(a['start'],a['end'])]=(a['val'],d,a['form'],a['accn'])
    return out
tags_i=['AccountsReceivableNetCurrent','AccountsReceivableGrossCurrent','UnbilledReceivablesCurrent','AllowanceForDoubtfulAccountsReceivableCurrent','ContractWithCustomerAssetNet','ContractWithCustomerAssetNetCurrent','ContractWithCustomerAssetNetNoncurrent','ContractWithCustomerLiabilityCurrent','InventoryNet','PrepaidExpenseAndOtherAssetsCurrent','OtherAssetsNoncurrent','OtherAssetsCurrent','DepositsAssetsCurrent','Goodwill','IntangibleAssetsNetExcludingGoodwill','PropertyPlantAndEquipmentNet','OperatingLeaseRightOfUseAsset','OperatingLeaseLiabilityCurrent','OtherLiabilitiesNoncurrent','LiabilitiesCurrent','Liabilities','AccruedLiabilitiesCurrent','EmployeeRelatedLiabilitiesCurrent','Assets','StockholdersEquity','CashAndCashEquivalentsAtCarryingValue','LongTermDebt','DebtInstrumentCarryingAmount','RecordedUnconditionalPurchaseObligation','ShareBasedCompensationArrangementByShareBasedPaymentAwardOptionsOutstandingNumber','ShareBasedCompensationArrangementByShareBasedPaymentAwardOptionsOutstandingWeightedAverageExercisePrice','CommonStockCapitalSharesReservedForFutureIssuance','CommonStockSharesOutstanding','WarrantsAndRightsOutstanding','ClassOfWarrantOrRightOutstanding','DeferredTaxAssetsOperatingLossCarryforwards','DeferredTaxAssetsValuationAllowance','EmployeeServiceShareBasedCompensationNonvestedAwardsTotalCompensationCostNotYetRecognizedStockOptions']
for t in tags_i:
    d=inst(t)
    ks=sorted(d)[-8:]
    print(t, [(k,d[k][0]) for k in ks])
