"""Collect AD-only study effects and verify every completed model output."""
import sys,json,hashlib
from pathlib import Path
import pandas as pd
run=Path(sys.argv[1]);code=run/'ad_code';out=run/'ad_summary';out.mkdir(exist_ok=False)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8388608),b''):h.update(b)
 return h.hexdigest()
claims=pd.read_csv(code/'claims.csv');all_status=[];estimates=[];coverage=[]
studies=['GSE243292','GSE138852','GSE303823','GSE327289','GSE284141','GSE287652']
for study in studies:
 folder=run/'ad_results'/study
 receipt=json.loads((folder/'VERIFIED_OUTPUTS.json').read_text())
 assert receipt['prep_receipt_sha256']==sha(run/'ad_inputs/COMPLETE.json')
 for name,digest in receipt['code_sha256'].items():assert sha(code/name)==digest
 for name,digest in receipt['outputs'].items():assert sha(folder/name)==digest
 status=pd.read_csv(folder/'status.csv').fillna({'reason':''});all_status.append(status)
 for _,s in status.iterrows():
  subset=claims[claims.evaluation_cell_type.eq(s.cell_type)]
  results=pd.read_csv(folder/'de'/f'{int(s.id):03d}.csv.gz') if s.state=='complete' else None
  for _,c in subset.iterrows():
   record={'claim_id':c.claim_id,'gene':c.gene,'cell_type':c.evaluation_cell_type,'expected_direction':c.direction,'origin_study':c.origin_study,'study':study,'region':s.region,'model':s.model,'n_case':s.n_case,'n_control':s.n_control,'n_cells':s.n_cells,'unit':s.unit,'originating_study':study==c.origin_study}
   matched=None if results is None else results[results.gene.eq(c.gene)]
   if matched is None or matched.empty:
    coverage.append({**record,'state':'untested','reason':s.reason if results is None else 'Gene absent, unmeasured or excluded by expression filter'})
   else:
    assert len(matched)==1
    z=matched.iloc[0].to_dict();z.update(record);estimates.append(z);coverage.append({**record,'state':'estimated','reason':''})
effects=pd.DataFrame(estimates);effects.to_csv(out/'claim_effects.csv',index=False)
pd.DataFrame(coverage).to_csv(out/'claim_coverage.csv',index=False)
pd.concat(all_status).to_csv(out/'model_status.csv',index=False)
summary=[]
for _,claim in claims.iterrows():
 z=effects[effects.claim_id.eq(claim.claim_id)&effects.model.eq('unadjusted')]
 same=z.logFC.gt(0) if claim.direction=='up' else z.logFC.lt(0)
 extra=z[~z.originating_study]
 summary.append({'claim_id':claim.claim_id,'gene':claim.gene,'cell_type':claim.evaluation_cell_type,'expected_direction':claim.direction,'studies_estimated':z.study.nunique(),'other_studies_estimated':extra.study.nunique(),'estimates_matching_direction':int(same.sum()),'estimates_opposing_direction':int((~same&z.logFC.ne(0)).sum()),'min_log2FC':z.logFC.min(),'max_log2FC':z.logFC.max(),'regions':'; '.join(sorted(z.region.unique())),'interpretation':'Fewer than two studies; consistency not assessable' if z.study.nunique()<2 else ('Same estimated direction across studies' if same.all() or (~same).all() else 'Mixed estimated directions; inspect intervals')})
pd.DataFrame(summary).to_csv(out/'consistency.csv',index=False)
json.dump({'contrast':'AD vs Control only','source':json.loads((run/'ad_inputs/COMPLETE.json').read_text()),'claims':len(claims),'models':len(pd.concat(all_status)),'complete_models':int(pd.concat(all_status).state.eq('complete').sum()),'effect_rows':len(effects),'studies':studies,'outputs':{p.name:sha(p) for p in out.iterdir() if p.is_file()}},(out/'COMPLETE.json').open('w'),indent=2)
print(pd.DataFrame(summary).to_string(index=False),flush=True)
