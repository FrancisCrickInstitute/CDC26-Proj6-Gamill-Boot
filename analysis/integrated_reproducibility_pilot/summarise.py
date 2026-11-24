"""Summarise pilot effects without equating concordance with replication."""
import json,sys,itertools
from pathlib import Path
import numpy as np,pandas as pd

def run(root):
    root=Path(root);out=root/'analysis';assert (out/'COMPLETE.json').exists()
    status=pd.read_csv(out/'status.csv');receipt=json.loads((root/'pseudobulk_v2/COMPLETE.json').read_text())
    tables=[pd.read_csv(f) for f in sorted((out/'de').glob('*.csv.gz'))]
    effects=pd.concat(tables,ignore_index=True) if tables else pd.DataFrame()
    pairs=[]
    if len(effects):
        effects[effects.gene.isin(['CD163','KCNIP4','APOE','TREM2','MSR1','HSPA1A','BIN1','RELN','CX3CR1','P2RY12'])].to_csv(out/'anchor_context.csv',index=False)
        base=effects[effects.model.eq('unadjusted')]
        for (ct,case),d in base.groupby(['cell_type','case']):
            for (left,a),(right,b) in itertools.combinations(d.groupby('study'),2):
                if a.gene.duplicated().any() or b.gene.duplicated().any():raise ValueError('Multiple region estimates must not be pooled')
                z=a.merge(b,on='gene',suffixes=('_left','_right'))
                same_region=a.region.iloc[0]==b.region.iloc[0]
                pairs.append(dict(cell_type=ct,case=case,left=left,right=right,left_region=a.region.iloc[0],right_region=b.region.iloc[0],n_genes=len(z),spearman=z.logFC_left.corr(z.logFC_right,method='spearman'),direction_agreement=(np.sign(z.logFC_left)==np.sign(z.logFC_right)).mean(),both_FDR05_same_direction=((z['adj.P.Val_left']<.05)&(z['adj.P.Val_right']<.05)&(np.sign(z.logFC_left)==np.sign(z.logFC_right))).sum(),scope='same-region exploratory concordance; cohort independence unverified' if same_region else 'cross-region exploratory concordance; not matched replication'))
    pd.DataFrame(pairs).to_csv(out/'pairwise_concordance.csv',index=False)
    totals=status.groupby(['study','state']).size().unstack(fill_value=0)
    lines=['# Integrated reproducibility development pilot','',f"Input: `{receipt['source']}`.",'',f"Selected **{receipt['selected_cells']:,} of {receipt['input_cells']:,} nuclei**, giving **{receipt['pseudobulks']:,} donor/pool–region–cell-type profiles** and **{receipt['genes']:,} genes**.",'','Selection uses seed 20261113 and at most 100 QC-passing nuclei per study, donor/pool, region and curated cell type. All genes are retained before expression filtering. Raw counts come from layers/counts; duplicate gene symbols are summed.','',f"Completed {sum(status.state=='complete')} models; {sum(status.state=='untestable')} untestable models. Unadjusted and adjusted fits are separate models, not independent claim tests.",'','| Study | Complete | Untestable |','|---|---:|---:|']
    for study,row in totals.iterrows():lines.append(f"| {study} | {row.get('complete',0)} | {row.get('untestable',0)} |")
    lines+=['','## Interpretation','', 'This run develops study-specific donor-level disease contrasts using the integrated object’s curated labels. It does not reproduce exact paper methods or establish independent replication. Grubman replicate units are deposited two-donor pools.','', 'AD, EOAD, DSAD, preclinical AD pathology and pathological ageing remain separate. Models require at least 20 selected nuclei per replicate, six replicate units total, two per condition, and three residual degrees of freedom. Age/sex adjustment uses reported sex only and saves an unadjusted estimate on the same complete-case replicates.','',f"The output contains {len(pairs)} exploratory study-pair comparisons. Each records its two regions. Different regions, diagnostic definitions, unresolved cohort overlap and downsampling limit interpretation. No pooled meta-analysis or binary replication verdict is produced.",'','CD163 and KCNIP4 are broad-cell disease-context estimates here. Microglia/PVM is a mixed label and does not identify ARM. Ex5 and the original KCNIP4 pathology contrast are not established; GSE263468 is excluded by design. Exact subtype claims require reviewed mappings.','', 'A gene absent from a study or removed by expression filtering is untested, not a failed replication. Evidence of low power in this pilot must not be treated as absence of an effect.','', 'Files: status.csv (all model outcomes), inclusions.csv (replicate membership), de/*.csv.gz (full gene results and confidence intervals), anchor_context.csv, pairwise_concordance.csv, sessionInfo.txt and completion receipts.']
    (root/'SUMMARY.md').write_text('\n'.join(lines)+'\n')
    print('\n'.join(lines[:18]))
if __name__=='__main__':run(sys.argv[1])
