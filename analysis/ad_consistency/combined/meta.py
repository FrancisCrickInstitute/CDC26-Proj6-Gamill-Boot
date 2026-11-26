"""REML meta-analysis with modified Hartung-Knapp intervals and study exclusions."""
from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar
from scipy.stats import t,chi2
ROOT=Path(__file__).resolve().parents[1]

def estimate(y,se):
 y=np.asarray(y,float);v=np.asarray(se,float)**2;k=len(y)
 if k<2 or not np.all(np.isfinite(y)) or not np.all(np.isfinite(v)&(v>0)):raise ValueError('Need two finite independent estimates and positive variances')
 def objective(tau):
  w=1/(v+tau);mu=np.sum(w*y)/w.sum()
  return .5*(np.log(v+tau).sum()+np.log(w.sum())+np.sum(w*(y-mu)**2))
 upper=max(float(np.var(y,ddof=1)*10),float(v.max()*10),1.)
 while objective(upper)<objective(upper/2):upper*=2
 opt=minimize_scalar(objective,bounds=(0,upper),method='bounded',options={'xatol':1e-12})
 if not opt.success:raise RuntimeError(opt.message)
 tau=0. if objective(0)<=opt.fun else float(opt.x)
 w=1/(v+tau);mu=float(np.sum(w*y)/w.sum())
 scale=max(1.,float(np.sum(w*(y-mu)**2)/(k-1)))
 sem=float(np.sqrt(scale/w.sum()));crit=t.ppf(.975,k-1)
 fw=1/v;fm=np.sum(fw*y)/fw.sum();q=float(np.sum(fw*(y-fm)**2))
 return dict(k=k,logFC=mu,SE=sem,CI_low=mu-crit*sem,CI_high=mu+crit*sem,P=float(2*t.sf(abs(mu/sem),k-1)),tau2=tau,Q=q,Q_P=float(chi2.sf(q,k-1)),I2=max(0.,(q-k+1)/q)*100 if q>0 else 0.,HK_scale=scale,df=k-1),w/w.sum()

def bh(p):
 p=np.asarray(p);order=np.argsort(p);out=np.empty(len(p));out[order]=np.minimum(1,np.minimum.accumulate((p[order]*len(p)/np.arange(1,len(p)+1))[::-1])[::-1]);return out

def main():
 src=ROOT/'results/claim_effects.csv';receipt=json.loads((ROOT/'results/COMPLETE.json').read_text())
 assert hashlib.sha256(src.read_bytes()).hexdigest()==receipt['outputs'][src.name]
 data=pd.read_csv(src);data=data[data.model.eq('unadjusted')];claims=pd.read_csv(ROOT/'claims.csv')
 rows=[];loo=[];weights=[]
 for _,c in claims.iterrows():
  z=data[data.claim_id.eq(c.claim_id)]
  if z.study.duplicated().any():raise ValueError('Repeated study needs a multilevel model')
  base=dict(claim_id=c.claim_id,gene=c.gene,cell_type=c.evaluation_cell_type,expected_direction=c.direction)
  if len(z)<2:
   rows.append(dict(**base,k=len(z),state='insufficient_studies'));continue
  r,w=estimate(z.logFC,z.SE);rows.append(dict(**base,**r,state='estimated'))
  for (_,s),weight in zip(z.iterrows(),w):
   weights.append(dict(**base,study=s.study,weight=weight))
   remaining=z[z.study.ne(s.study)]
   if len(remaining)>=2:
    rr,_=estimate(remaining.logFC,remaining.SE);loo.append(dict(**base,omitted=s.study,**rr,state='meta_estimated'))
   else:
    rr=remaining.iloc[0];loo.append(dict(**base,omitted=s.study,k=1,logFC=rr.logFC,CI_low=rr.CI_low,CI_high=rr.CI_high,state='single_study_only'))
 result=pd.DataFrame(rows);mask=result.state.eq('estimated');result.loc[mask,'BH_FDR_six_claims']=bh(result.loc[mask,'P'])
 out=ROOT/'combined/results';out.mkdir(exist_ok=True)
 result.to_csv(out/'meta_effects.csv',index=False);pd.DataFrame(loo).to_csv(out/'meta_leave_one_out.csv',index=False);pd.DataFrame(weights).to_csv(out/'meta_weights.csv',index=False)
 meta={'method':'REML; modified Hartung-Knapp scale >= 1; t intervals with k-1 df','source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'assumption':'Study estimates independent; cohort overlap unresolved','outputs':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in out.glob('meta_*.csv')}}
 (out/'META_RECEIPT.json').write_text(json.dumps(meta,indent=2));print(result[mask].to_string(index=False))
if __name__=='__main__':main()
