"""Plot observed metadata on existing Fable UMAP coordinates without refitting."""
import sys,json,html,datetime
from pathlib import Path
import numpy as np,pandas as pd
from sex_labels import harmonise_sex
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
ROOT=Path(sys.argv[1]);OUT=Path(sys.argv[2]);OUT.mkdir(exist_ok=False)
META=ROOT/'objects/06_annotation/06_final_annotated_metadata.csv';UMAP=ROOT/'objects/06_annotation/06_final_annotated_umap_integrated.csv'
categories={'study':'Study','diagnosis':'Diagnosis','ad_pathology_stage':'AD pathology stage','disease_subtype':'Disease subtype','tissue_region':'Brain region','region_group':'Broad brain region','cell_type_coarse':'Broad cell type','cell_type':'Detailed cell type','sex':'Reported sex','apoe_genotype':'APOE genotype','trem2_genotype':'TREM2 genotype','amyloid_tau_status':'Amyloid / tau status','chemistry':'Chemistry','enrichment':'Nuclei enrichment','donor_pooled':'Pooled donors'}
numeric={'age_at_death':('Age at death','years'),'pmi_hours':('Post-mortem interval','hours'),'total_counts':('Total counts','log10(count + 1)'),'n_genes_by_counts':('Detected genes','genes'),'pct_counts_mt':('Mitochondrial counts','%'),'decontX_contamination':('Estimated contamination','fraction'),'knn_same_study_frac_unint':('Same-study neighbours: before integration','fraction'),'knn_same_study_frac_int':('Same-study neighbours: after integration','fraction')}
cols=['cell_id','sample','donor_id']+list(categories)+list(numeric)
m=pd.read_csv(META,usecols=lambda c:c in cols,low_memory=False,dtype={'cell_id':str})
u=pd.read_csv(UMAP);assert m.cell_id.is_unique and u.cell_id.is_unique
assert set(m.cell_id)==set(u.cell_id),'Metadata and embedding IDs differ'
d=m.merge(u,on='cell_id',validate='one_to_one');assert np.isfinite(d[['UMAP_1','UMAP_2']].to_numpy()).all()
d['sex_reported_raw']=d['sex'].copy()
for c in categories:
    d[c]=d[c].astype('string').str.strip().replace({'':'Missing','nan':'Missing','None':'Missing','NA':'Missing','N/A':'Missing','not stated':'Missing','unknown':'Missing','Unknown':'Missing'}).fillna('Missing')
d['sex']=harmonise_sex(d['sex_reported_raw'])
excluded=['DLB','PDD','PSP','PiD','CBD']
input_cells=len(d)
d.groupby('diagnosis').size().rename('cells_before_filter').to_csv(OUT/'diagnosis_before_filter.csv')
excluded_counts=d.loc[d.diagnosis.isin(excluded),'diagnosis'].value_counts().to_dict()
d=d.loc[~d.diagnosis.isin(excluded)].copy()
assert not d.diagnosis.eq('Missing').any(), 'Unclassified diagnoses require review before AD restriction'
assert set(d.diagnosis.unique()) <= {'AD','Control','DSAD','EOAD','Pathological aging (amyloid only)','Preclinical AD neuropathology'}
# Random display order prevents the last study in the source table dominating overlap.
d=d.sample(frac=1,random_state=20261113).reset_index(drop=True)
x=d.UMAP_1.to_numpy();y=d.UMAP_2.to_numpy();bounds=(x.min()-1,x.max()+1,y.min()-1,y.max()+1)
coverage=[];files=[]
def base(ax,title):
    ax.set_title(title,loc='left',fontsize=15,fontweight='bold',pad=12);ax.set_xlim(bounds[:2]);ax.set_ylim(bounds[2:]);ax.set_aspect('equal');ax.set_xticks([]);ax.set_yticks([]);ax.set_xlabel('UMAP 1');ax.set_ylabel('UMAP 2')
    ax.spines[['top','right']].set_visible(False)
def cat(ax,c,small=False):
    values=d[c];levels=sorted(v for v in values.unique() if v!='Missing');palette=plt.get_cmap('tab20' if len(levels)<=20 else 'gist_ncar')
    colors={v:palette(i/max(len(levels)-1,1)) for i,v in enumerate(levels)};colors['Missing']='#c7c7c7'
    ax.scatter(x,y,c=[colors[v] for v in values],s=.22 if small else .35,linewidths=0,alpha=.65,rasterized=True)
    shown=levels+(['Missing'] if values.eq('Missing').any() else [])
    handles=[Line2D([0],[0],marker='o',color='none',markerfacecolor=colors[v],markersize=5,label=f'{v} ({int(values.eq(v).sum()):,})') for v in shown]
    ax.legend(handles=handles,loc='center left',bbox_to_anchor=(1.01,.5),frameon=False,fontsize=7 if small else 9)
    base(ax,categories[c])
for c,title in categories.items():
    nmiss=int(d[c].eq('Missing').sum());coverage.append({'field':c,'known_cells':len(d)-nmiss,'missing_cells':nmiss,'known_percent':100*(len(d)-nmiss)/len(d),'levels':int(d[c].nunique())})
    fig,ax=plt.subplots(figsize=(13,8));fig.subplots_adjust(left=.06,right=.62,bottom=.09,top=.90);cat(ax,c)
    fig.suptitle(f'Fable AD-related + controls | {len(d):,} nuclei',x=.06,ha='left',fontsize=12,color='#555555')
    name=f'categorical_{c}.png';fig.savefig(OUT/name,dpi=160);plt.close(fig);files.append((title,name))
for c,(title,unit) in numeric.items():
    vals=pd.to_numeric(d[c],errors='coerce');ok=vals.notna()&np.isfinite(vals)
    coverage.append({'field':c,'known_cells':int(ok.sum()),'missing_cells':int((~ok).sum()),'known_percent':100*ok.mean(),'levels':int(vals.nunique())})
    fig,ax=plt.subplots(figsize=(10,8));fig.subplots_adjust(left=.06,right=.88,bottom=.09,top=.88)
    ax.scatter(x[~ok],y[~ok],s=.3,color='#c7c7c7',linewidths=0,rasterized=True)
    plotted=np.log10(vals[ok]+1) if c=='total_counts' else vals[ok]
    if ok.any():
        points=ax.scatter(x[ok],y[ok],c=plotted,s=.35,cmap='viridis',linewidths=0,alpha=.7,rasterized=True)
        cb=fig.colorbar(points,ax=ax,fraction=.045,pad=.03);cb.set_label(unit)
    base(ax,title);fig.suptitle(f'{int(ok.sum()):,} known / {len(d):,} nuclei; missing values in grey',x=.06,ha='left',fontsize=12,color='#555555')
    name=f'continuous_{c}.png';fig.savefig(OUT/name,dpi=160);plt.close(fig);files.append((title,name))
# Separate diagnosis panels make overlap visible without merging non-AD conditions.
for c in ['study','diagnosis']:
    levels=sorted(v for v in d[c].unique() if v!='Missing');ncol=3;nrow=int(np.ceil(len(levels)/ncol))
    fig,axs=plt.subplots(nrow,ncol,figsize=(15,nrow*4.6),squeeze=False)
    for ax,v in zip(axs.flat,levels):
        mask=d[c].eq(v).to_numpy();ax.scatter(x,y,s=.12,color='#dddddd',linewidths=0,rasterized=True)
        ax.scatter(x[mask],y[mask],s=.3,color='#186A8D',alpha=.7,linewidths=0,rasterized=True);base(ax,f'{v}\nn={mask.sum():,}');ax.title.set_fontsize(11)
    for ax in list(axs.flat)[len(levels):]:ax.set_visible(False)
    fig.suptitle(f'{categories[c]}: highlighted cells on the same full-data UMAP',fontsize=17);fig.tight_layout(rect=[0,0,1,.96])
    name=f'facets_{c}.png';fig.savefig(OUT/name,dpi=150);plt.close(fig);files.append((f'{categories[c]}: separate panels',name))
pd.DataFrame(coverage).to_csv(OUT/'metadata_coverage.csv',index=False)
d.groupby(['study','diagnosis','ad_pathology_stage','tissue_region'],dropna=False).agg(cells=('cell_id','size'),donor_ids=('donor_id','nunique'),samples=('sample','nunique')).reset_index().to_csv(OUT/'study_diagnosis_region_support.csv',index=False)
# Donor-level coverage avoids treating many nuclei as independent metadata observations.
d[['cell_id','sex_reported_raw','sex']].to_csv(OUT/'sex_metadata_harmonised.csv.gz',index=False)
donor=d[['study','donor_id','sample','diagnosis','sex','age_at_death','pmi_hours','apoe_genotype','trem2_genotype','donor_pooled']].drop_duplicates()
donor.to_csv(OUT/'donor_metadata.csv',index=False)
for c in ['diagnosis','sex','apoe_genotype','trem2_genotype','chemistry','enrichment']:
    pd.crosstab(d.study,d[c]).to_csv(OUT/f'study_by_{c}.csv')
sections=''.join(f'<figure><a href="{name}"><img loading="lazy" src="{name}"></a><figcaption>{html.escape(title)}</figcaption></figure>' for title,name in files)
(OUT/'index.html').write_text('<!doctype html><meta charset="utf-8"><title>Fable AD-related metadata UMAPs</title><style>body{font:16px system-ui;margin:32px;background:#f6f7f8;color:#18242c}main{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}figure{margin:0;background:white;padding:12px;border-radius:10px}img{width:100%}figcaption{font-weight:600;padding:10px}p{max-width:1100px;line-height:1.5}</style><h1>Fable AD-related metadata UMAPs</h1><p>DLB, PDD, PSP, Pick’s disease and CBD are excluded. Controls, AD, EOAD, DSAD, preclinical AD pathology and amyloid-only pathological ageing remain.</p><p>New plots from the existing integrated coordinates. All '+f'{len(d):,}'+' nuclei are shown; no embedding was refitted. Missing metadata is grey. Cell order is randomised consistently across panels. Counts in legends are nuclei, not independent donors. Study, region, diagnosis and enrichment can be confounded; UMAP separation does not measure their independent contributions.</p><main>'+sections+'</main>')
(OUT/'COMPLETE.json').write_text(json.dumps({'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'metadata_source':str(META),'coordinate_source':str(UMAP),'cells_before_filter':input_cells,'excluded_diagnoses':excluded_counts,'retained_diagnoses':d.diagnosis.value_counts().to_dict(),'cells':len(d),'plots':len(files),'embedding_refit':False,'downsampled':False,'display_seed':20261113,'coordinate_join':'exact cell IDs, one-to-one, all finite'},indent=2))
print('COMPLETE',len(d),'cells',len(files),'plots',flush=True)
