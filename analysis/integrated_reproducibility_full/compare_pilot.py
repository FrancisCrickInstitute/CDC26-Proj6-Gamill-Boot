"""Compare matching model estimates between the pilot and the full-data run."""
import json,sys
from pathlib import Path
import numpy as np,pandas as pd
KEY=['study','region','cell_type','case','control','model','unit']
def run(pilot,full,out):
    pilot,full,out=map(Path,(pilot,full,out));out.mkdir(exist_ok=False)
    for d in (pilot,full):assert (d/'COMPLETE.json').exists()
    ps=pd.read_csv(pilot/'status.csv',dtype={'id':str});fs=pd.read_csv(full/'status.csv',dtype={'id':str})
    match=ps.merge(fs,on=KEY,suffixes=('_pilot','_full'),how='outer',validate='one_to_one')
    match.to_csv(out/'model_comparison.csv',index=False)
    rows=[];anchors=[]
    for _,r in match.iterrows():
        if r.state_pilot!='complete' or r.state_full!='complete':continue
        a=pd.read_csv(pilot/'de'/f'{r.id_pilot}.csv.gz');b=pd.read_csv(full/'de'/f'{r.id_full}.csv.gz')
        z=a[['gene','logFC','adj.P.Val']].merge(b[['gene','logFC','adj.P.Val']],on='gene',suffixes=('_pilot','_full'),validate='one_to_one')
        same=np.sign(z.logFC_pilot)==np.sign(z.logFC_full)
        row={k:r[k] for k in KEY};row.update(n_genes_pilot=len(a),n_genes_full=len(b),n_common=len(z),spearman=z.logFC_pilot.corr(z.logFC_full,method='spearman'),direction_agreement=same.mean(),pilot_FDR05=int((a['adj.P.Val']<.05).sum()),full_FDR05=int((b['adj.P.Val']<.05).sum()),median_absolute_effect_change=(z.logFC_full-z.logFC_pilot).abs().median())
        rows.append(row)
        hit=z[z.gene.isin(['CD163','KCNIP4','APOE','TREM2','MSR1','HSPA1A','BIN1','RELN','CX3CR1','P2RY12'])].copy()
        for k in KEY:hit[k]=r[k]
        anchors.append(hit)
    table=pd.DataFrame(rows);table.to_csv(out/'effect_stability.csv',index=False)
    if anchors:pd.concat(anchors,ignore_index=True).to_csv(out/'anchor_stability.csv',index=False)
    summary={'matched_complete_models':len(rows),'newly_testable_models':int(((match.state_pilot=='untestable')&(match.state_full=='complete')).sum()),'newly_untestable_models':int(((match.state_pilot=='complete')&(match.state_full=='untestable')).sum()),'median_spearman':float(table.spearman.median()) if len(table) else None,'minimum_spearman':float(table.spearman.min()) if len(table) else None,'median_direction_agreement':float(table.direction_agreement.median()) if len(table) else None,'scope':'sampling sensitivity; pilot is a subset of full data, not independent replication'}
    (out/'COMPLETE.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
if __name__=='__main__':run(*sys.argv[1:])
