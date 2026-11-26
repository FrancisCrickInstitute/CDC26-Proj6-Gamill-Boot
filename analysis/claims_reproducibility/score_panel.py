"""Score each claim once per method; keep adaptations separate from paper verdicts."""
import argparse,datetime,json
from pathlib import Path
import numpy as np,pandas as pd

def score(row):
 if row.get('analysis')=='archive_normalized_mean_default':return 'untestable','Archived default coefficient does not compare disease with control.'
 if row.get('gene')=='C3' and row.get('paper')=='grubman2019':return 'untestable','Paper reference population for a2 is ambiguous; within-a2 contrast is exploratory.'
 fc=row.get('logFC',np.nan);p=row.get('padj',np.nan);alpha=float(row['alpha']);threshold=float(row['min_abs_logfc']);reason=''
 if row.get('paper')=='chia2025' and row.get('analysis')=='Methods_raw_sum_sex':p=row.get('pval',np.nan);alpha=.05;threshold=0;reason='Published pseudobulk criterion uses nominal P<.05; retained author-labelled nuclei.'
 if row.get('paper')=='chia2025' and str(row.get('analysis','')).startswith('pseudobulk'):alpha=.05;threshold=0;reason='Donor robustness test; BH FDR<.05.'
 if row.get('paper')=='rodriguez2025' and row.get('gene')=='RELN' and row.get('cell_type')=='Inhibitory neuron':p=row.get('pval',np.nan);reason='Reproduction uses the paper\'s nominal P criterion; FDR is shown separately.'
 if not np.isfinite(fc):return 'untestable','Gene absent, filtered, or model estimate unavailable.'
 same=fc>0 if row['direction']=='up' else fc<0
 sig=np.isfinite(p) and p<alpha and abs(fc)>threshold
 verdict=('reproduced' if sig else 'direction_only') if same else ('contradicted' if sig else 'not_reproduced')
 if not np.isfinite(p):reason+=' Adjusted P is unavailable; no significant call.'
 if verdict=='contradicted':reason+=' Significant effect has the opposite direction; inspect method and population differences.'
 return verdict,reason.strip()

def run(claimfile,inputs,out):
 out.mkdir(exist_ok=True,parents=True);cl=pd.read_csv(claimfile).fillna('');frames=[]
 for d in inputs.iterdir():
  if not d.is_dir() or d.name in ['GSE243292','GSE287652_deposited']:continue
  p=d/'claim_estimates.csv'
  if not p.exists() or not (d/'COMPLETE').exists():continue
  t=pd.read_csv(p);t['result_set']=d.name
  if 'analysis' not in t:t['analysis']='paper_Wilcoxon'
  if 'route' not in t:t['route']='unknown'
  v=t.apply(lambda r:score(r),axis=1);t['verdict']=[x[0] for x in v];t['reason']=[x[1] for x in v];frames.append(t)
 all=pd.concat(frames,ignore_index=True) if frames else pd.DataFrame()
 all.to_csv(out/'all_method_verdicts.csv',index=False)
 primary=[]
 selectors={'nguyen2020':('GSE243292_v2','deposited','paper_Wilcoxon'),'grubman2019':('GSE138852_deposited','deposited_author','paper_edgeR'),'rodriguez2025':('GSE287652_deposited_v2','deposited_author','paper_DESeq2'),'chia2025':('GSE303823_methods','retained_author','Methods_raw_sum_sex')}
 for _,c in cl.iterrows():
  row=c.to_dict();row.update(verdict='pending',reason='Analysis has not produced a verified final receipt.',logFC=np.nan,pval=np.nan,padj=np.nan)
  if c.paper in selectors and not all.empty:
   name,route,analysis=selectors[c.paper];sel=all[(all.claim_id==c.claim_id)&(all.result_set==name)&(all.route==route)&(all.analysis==analysis)]
   if len(sel)==1:row.update(sel.iloc[0].to_dict())
  if c.paper=='farrell2025':row.update(verdict='untestable',reason='Exact published subtypes are unavailable. Broad Fable cell tests are adaptations.')
  if c.paper=='estrella2026':row.update(verdict='untestable',reason='Published fixed-donor MAST design confounds donor and disease. Separate donor tests are available.')
  if c.paper=='dharshini2026':row.update(verdict='pending',reason='Full MAST and published consensus not yet resolved. Donor-level and archived-code estimates are separate.')
  if c.paper=='grubman2019' and c.gene in ['APOE','C3']:row.update(verdict='untestable',reason='Exact subtype reference comparison is unspecified or ambiguous; do not substitute a broad or within-subtype contrast.')
  primary.append(row)
 primary=pd.DataFrame(primary);primary.to_csv(out/'verdicts.csv',index=False)
 summary=pd.crosstab(primary.paper,primary.verdict).reindex(columns=['reproduced','direction_only','not_reproduced','contradicted','untestable','pending'],fill_value=0);summary.to_csv(out/'summary_counts.csv')
 now=datetime.datetime.now(datetime.timezone.utc).isoformat()
 text='# Claims-to-code results\n\nGenerated '+now+'. This is a within-study reproduction assessment of 81 claims across seven papers. It does not establish independent cross-study replication.\n\n'+summary.to_markdown()+'\n\n'
 text+='Reproduced means the stated direction passes the paper-specific threshold in the identified route. Read each provenance file: software versions, preprocessing and source-code ambiguities prevent treating every reconstruction as a literal rerun. Chia uses retained author-labelled nuclei; Nguyen, Grubman and Rodriguez use deposited data.\n\n'
 text+='Farrell lacks the exact subtypes. Estrella\'s fixed-donor disease model is not identifiable. These are untestable, not failed biological claims. Dharshini consensus remains pending; do not infer its verdict from the donor adaptation alone. Grubman\'s six pooled libraries contain pairs of donors and are not 12 resolved donor profiles.\n\n'
 text+='## Claim estimates\n\n'+primary[['paper','gene','cell_type','comparison','brain_region','logFC','padj','verdict','reason']].to_markdown(index=False)+'\n'
 (out/'summary.md').write_text(text)
 for paper in cl.paper.unique():
  d=out/paper;d.mkdir(exist_ok=True);primary[primary.paper==paper].to_csv(d/'verdicts.csv',index=False)
  if not all.empty:all[all.paper==paper].to_csv(d/'all_method_verdicts.csv',index=False)
 (out/'report.html').write_text('<!doctype html><html><head><meta charset="utf-8"><title>Claims-to-code reproduction</title><style>body{font:15px system-ui;margin:35px;max-width:1500px;color:#17232b}table{border-collapse:collapse;font-size:13px}td,th{padding:8px;border-bottom:1px solid #ddd;text-align:left}th{background:#eef3f5;position:sticky;top:0}p{max-width:1000px}</style></head><body><h1>Claims-to-code reproduction</h1><p>81 claims · 7 papers · '+now+'</p><p>Within-study results. Paper-method reconstruction, retained-cell checks, and donor robustness are separate. Untestable means the required label, contrast, or identifiable model is unavailable. Pending results are not scored.</p>'+summary.to_html()+'<h2>Claim table</h2>'+primary[['paper','gene','cell_type','comparison','brain_region','logFC','padj','verdict','reason']].to_html(index=False,na_rep='—',float_format=lambda x:f'{x:.3g}')+'</body></html>')
 print(summary.to_string())
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--claims',type=Path,required=True);p.add_argument('--inputs',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();run(a.claims,a.inputs,a.out)
