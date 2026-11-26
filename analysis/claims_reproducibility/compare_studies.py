#!/usr/bin/env python3
"""Compare study-specific cortical AD effects without pooling donors or disease subtypes."""
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd


def main(a):
    if not (a.input/'COMPLETE.json').exists():
        raise RuntimeError('Analysis completion receipt missing')
    a.outdir.mkdir(exist_ok=False)
    if (a.input/'claims.csv').exists():
        claims=pd.read_csv(a.input/'claims.csv')
        eligible=claims.analysis_id.str.endswith('|intermediate_vs_low') & (
            claims.analysis_id.str.contains('Prefrontal cortex (BA9)',regex=False) |
            claims.analysis_id.str.contains('Primary visual cortex (BA17)',regex=False))
        claims[eligible].to_csv(a.outdir/'source_KCNIP4_claims.csv',index=False)
        # Other stages and regions are exploratory estimates, not the early-stage claim.
        exploratory=claims[~eligible].drop(columns=['verdict'],errors='ignore')
        exploratory.to_csv(a.outdir/'exploratory_KCNIP4_estimates.csv',index=False)
    rows=[]; support=[]; anchors=[]
    for f in sorted((a.input/'de').glob('*__unadjusted.csv.gz')):
        d=pd.read_csv(f)
        if d.empty:continue
        level,study,region,celltype,contrast=d.analysis_id.iloc[0].split('|')
        if level!='coarse':continue
        for gene in ['CD163','KCNIP4','APOE','TREM2','MSR1']:
            hit=d[d.gene==gene].copy()
            if len(hit):
                hit['scope']='broad-cell disease contrast; not the subtype-specific paper claim'
                anchors.append(hit)
        # Use one frontal region per study. Keep DS-AD and EOAD as separate outputs.
        if contrast!='AD_vs_Control':continue
        if study=='GSE263468' and region!='Prefrontal cortex (BA9)':continue
        d=d[['gene_id','gene','logFC','SE','adj.P.Val','n_ref','n_case']].copy()
        d['study']=study;d['region']=region;d['cell_type']=celltype
        rows.append(d)
        support.append(dict(study=study,region=region,cell_type=celltype,
                            n_ref=int(d.n_ref.iloc[0]),n_case=int(d.n_case.iloc[0]),genes_tested=len(d)))
    if rows:
        all_results=pd.concat(rows,ignore_index=True)
        all_results.to_csv(a.outdir/'study_effects.csv.gz',index=False)
        pairs=[];summaries=[]
        for ct,d in all_results.groupby('cell_type'):
            lfc=d.pivot(index='gene_id',columns='study',values='logFC')
            fdr=d.pivot(index='gene_id',columns='study',values='adj.P.Val').reindex_like(lfc)
            summary=pd.DataFrame({'cell_type':ct,'gene_id':lfc.index,
                'n_studies_tested':lfc.notna().sum(axis=1).values,
                'n_positive':(lfc>0).sum(axis=1).values,'n_negative':(lfc<0).sum(axis=1).values,
                'n_positive_FDR05':((lfc>0)&(fdr<.05)).sum(axis=1).values,
                'n_negative_FDR05':((lfc<0)&(fdr<.05)).sum(axis=1).values})
            summary['all_tested_studies_same_direction']=(summary.n_studies_tested>=2)&(
                (summary.n_positive==summary.n_studies_tested)|(summary.n_negative==summary.n_studies_tested))
            summary['all_tested_studies_significant_same_direction']=(summary.n_studies_tested>=2)&(
                (summary.n_positive_FDR05==summary.n_studies_tested)|(summary.n_negative_FDR05==summary.n_studies_tested))
            summary['n_available_studies']=len(lfc.columns)
            summary['tested_in_every_available_study']=summary.n_studies_tested==len(lfc.columns)
            summaries.append(summary)
            for i,left in enumerate(lfc.columns):
                for right in lfc.columns[i+1:]:
                    both=lfc[[left,right]].dropna()
                    pairs.append(dict(cell_type=ct,left=left,right=right,n_genes=len(both),
                        spearman=both.corr(method='spearman').iloc[0,1],
                        direction_agreement=float((np.sign(both[left])==np.sign(both[right])).mean())))
        pd.concat(summaries).to_csv(a.outdir/'gene_direction_support.csv.gz',index=False)
        pd.DataFrame(pairs).to_csv(a.outdir/'pairwise_concordance.csv',index=False)
    pd.DataFrame(support).to_csv(a.outdir/'study_support.csv',index=False)
    if anchors:pd.concat(anchors).to_csv(a.outdir/'anchor_context.csv',index=False)
    # An absent matching subtype or contrast is a coverage gap, not failed replication.
    gaps=[]
    for claim in ['CD163_ARM_vs_homeostatic','KCNIP4_Ex5_intermediate_vs_low']:
        for study in ['GSE243292','GSE263468','GSE303823','GSE284141']:
            source=(claim.startswith('CD163') and study=='GSE243292') or (claim.startswith('KCNIP4') and study=='GSE263468')
            if not source:gaps.append(dict(claim=claim,study=study,status='untestable_with_current_mapping',
                reason='No validated matching subtype and pathology contrast in the current agent annotations'))
    pd.DataFrame(gaps).to_csv(a.outdir/'claim_replication_coverage.csv',index=False)
    (a.outdir/'limitations.txt').write_text(
        'These comparisons use broad cell types and study-specific AD versus control definitions.\n'
        'GSE263468 uses BA9 only in the primary cross-study table. Other regions remain in DE outputs.\n'
        'DS-AD and EOAD estimates remain separate. Cohort overlap needs verification before meta-analysis.\n'
        'Direction agreement is not proof of replication; effect sizes and uncertainty remain essential.\n'
        'Broad-cell anchor results do not test the original Ex5 or ARM claims.\n')
    (a.outdir/'COMPLETE.json').write_text(json.dumps({'comparison_tables':len(rows),'meta_analysis_performed':False},indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,required=True)
    p.add_argument('--outdir',type=Path,required=True);main(p.parse_args())
