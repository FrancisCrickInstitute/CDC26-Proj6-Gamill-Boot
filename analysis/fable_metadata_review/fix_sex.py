"""Regenerate reported-sex outputs from an explicit label mapping."""
import sys,json,datetime
from pathlib import Path
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from sex_labels import harmonise_sex
root,old,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=False)
source=root/'objects/06_annotation'
m=pd.read_csv(source/'06_final_annotated_metadata.csv',usecols=['cell_id','study','donor_id','diagnosis','sex'],dtype={'sex':'string'})
u=pd.read_csv(source/'06_final_annotated_umap_integrated.csv');assert m.cell_id.is_unique and u.cell_id.is_unique and set(m.cell_id)==set(u.cell_id)
m=m[~m.diagnosis.isin(['DLB','PDD','PSP','PiD','CBD'])].copy();m['sex_reported_raw']=m.sex;m['sex_harmonised']=harmonise_sex(m.sex)
assert len(m)==347109
assert m.sex_harmonised.eq('Missing').sum()==m.sex.isna().sum()
check=m.groupby(['study','donor_id']).sex_harmonised.nunique();assert (check==1).all(),'Conflicting reported sex within donor'
audit=m.groupby(['sex_reported_raw','sex_harmonised'],dropna=False).size().rename('cells').reset_index();audit.to_csv(out/'sex_mapping_audit.csv',index=False)
m[['cell_id','study','donor_id','sex_reported_raw','sex_harmonised']].to_csv(out/'sex_metadata_harmonised.csv.gz',index=False)
pd.crosstab(m.study,m.sex_harmonised).to_csv(out/'study_by_sex.csv')
donors=pd.read_csv(old/'donor_metadata.csv');donors['sex_reported_raw']=donors.sex;donors['sex']=harmonise_sex(donors.sex);donors.to_csv(out/'donor_metadata.csv',index=False)
coverage=pd.read_csv(old/'metadata_coverage.csv');coverage.loc[coverage.field.eq('sex'),'levels']=m.sex_harmonised.nunique();coverage.to_csv(out/'metadata_coverage.csv',index=False)
d=m.merge(u,on='cell_id',validate='one_to_one').sample(frac=1,random_state=20261113)
colors={'Female':'#7b3294','Male':'#0082a0','Missing':'#c7c7c7'}
fig,ax=plt.subplots(figsize=(13,8));fig.subplots_adjust(left=.06,right=.62,bottom=.09,top=.90)
ax.scatter(d.UMAP_1,d.UMAP_2,c=d.sex_harmonised.map(colors),s=.35,linewidths=0,alpha=.65,rasterized=True)
ax.set_title('Reported sex — harmonised labels',loc='left',fontsize=15,fontweight='bold',pad=12)
ax.set_xlim(d.UMAP_1.min()-1,d.UMAP_1.max()+1);ax.set_ylim(d.UMAP_2.min()-1,d.UMAP_2.max()+1);ax.set_aspect('equal');ax.set_xticks([]);ax.set_yticks([]);ax.set_xlabel('UMAP 1');ax.set_ylabel('UMAP 2');ax.spines[['top','right']].set_visible(False)
counts=d.sex_harmonised.value_counts().to_dict()
ax.legend(handles=[Line2D([0],[0],marker='o',color='none',markerfacecolor=colors[v],markersize=5,label=f'{v} ({counts[v]:,})') for v in colors],loc='center left',bbox_to_anchor=(1.01,.5),frameon=False,fontsize=11)
fig.suptitle(f'Fable AD-related + controls | {len(d):,} nuclei | missing values retained',x=.06,ha='left',fontsize=12,color='#555555');fig.savefig(out/'categorical_sex.png',dpi=160);plt.close(fig)
(out/'COMPLETE.json').write_text(json.dumps({'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'mapping':{'F':'Female','Female':'Female','M':'Male','Male':'Male'},'counts':counts,'cells':len(d),'source_modified':False,'missing_values_inferred':False,'donor_consistency_checked':True},indent=2));print(json.dumps(counts),flush=True)
