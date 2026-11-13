"""Plot independent AD-versus-control study estimates without a pooled verdict."""
from pathlib import Path
import json,math,argparse
import pandas as pd
ROOT=Path(__file__).resolve().parent
STUDIES=[('GSE243292','Nguyen','#547F9F'),('GSE138852','Grubman (pools)','#A87849'),('GSE303823','Chia','#438572'),('GSE327289','Estrella','#8C6C9F')]

def main():
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 from matplotlib.lines import Line2D
 parser=argparse.ArgumentParser();parser.add_argument('--coverage',action='store_true');args=parser.parse_args()
 effects=pd.read_csv(ROOT/'results/claim_effects.csv')
 claims=pd.read_csv(ROOT/'claims.csv');summary=pd.read_csv(ROOT/'results/consistency.csv')
 base=effects[effects.model.eq('unadjusted')]
 panels=claims[claims.evaluation_cell_type.ne('Capillary EC')] if args.coverage else claims[claims.claim_id.isin(summary.loc[summary.studies_estimated>=2,'claim_id'])]
 bound=base[base.cell_type.ne('Capillary EC')][['CI_low','CI_high']].abs().max().max()
 bound=max(1.0,math.ceil(bound*2)/2) if pd.notna(bound) else 1.0
 fig,axes=plt.subplots(4 if args.coverage else 2,3,figsize=(18,15 if args.coverage else 10),sharex=True,facecolor='#FAFBFD')
 fig.subplots_adjust(left=.13,right=.97,bottom=.22,top=.82,hspace=.67,wspace=.42)
 for ax,(_,claim) in zip(axes.flat,panels.iterrows()):
  ax.set_facecolor('#FAFBFD');ax.axvline(0,color='#9AA6B1',ls='--',lw=1)
  ax.set_xlim(-bound,bound);ax.set_ylim(-.7,3.7)
  ax.set_yticks([3,2,1,0],[s[1] for s in STUDIES],fontsize=9)
  ax.set_title(claim.gene+' · '+claim.evaluation_cell_type+'\nPublished direction: '+claim.direction,fontsize=11,loc='left',weight='bold')
  ax.grid(axis='x',color='#E4E9EE',lw=.7)
  for side in ['top','right','left']:ax.spines[side].set_visible(False)
  ax.tick_params(axis='y',length=0)
  z=base[base.claim_id.eq(claim.claim_id)]
  for y,(study,label,color) in zip([3,2,1,0],STUDIES):
   row=z[z.study.eq(study)]
   if row.empty:
    ax.text(.03,y,'not estimated',transform=ax.get_yaxis_transform(),va='center',fontsize=8,color='#9AA6B1');continue
   if len(row)!=1:raise ValueError('Multiple regions require a separate region figure')
   row=row.iloc[0];marker='s' if study==claim.origin_study else 'o'
   ax.errorbar(row.logFC,y,xerr=[[row.logFC-row.CI_low],[row.CI_high-row.logFC]],fmt=marker,color=color,markersize=6,capsize=3,lw=1.8,zorder=3)
  ax.set_xlabel('AD vs control: log₂ fold change',fontsize=9)
 fig.text(.045,.95,'Do AD effects agree across studies?',fontsize=26,weight='bold',color='#24364A')
 fig.text(.045,.912,'Same standardized donor-level model, fitted separately in each study · all eligible cells · no DLB or PDD',fontsize=13,color='#526375')
 fig.text(.045,.875,('All 12 broad-cell claims, including missing estimates. Points = effects; bars = 95% intervals.' if args.coverage else '6 of 26 claims have estimates in at least two studies. Points = effects; bars = 95% intervals.'),fontsize=13,color='#24364A')
 fig.legend(handles=[Line2D([0],[0],marker='s',color='#526375',linestyle='none',label='Originating study'),Line2D([0],[0],marker='o',color='#526375',linestyle='none',label='Other study')],loc='lower left',bbox_to_anchor=(.04,.105),ncol=2,frameon=False,fontsize=11)
 fig.text(.045,.084,'Regions differ: Nguyen, dorsolateral prefrontal; Grubman, entorhinal; Chia, prefrontal; Estrella, inferior temporal cortex.',fontsize=11,color='#526375')
 fig.text(.045,.045,'Primary estimates are unadjusted; age/sex sensitivity is saved separately where identifiable. Grubman uses deposited donor pools.\nOverlapping intervals do not prove agreement. Missing estimates are not failed replication; unknown cohort overlap limits independence claims.',fontsize=10.5,color='#526375',linespacing=1.6)
 out=ROOT/'results'
 stem='ad_claim_coverage_forest' if args.coverage else 'ad_cross_study_forest'
 for ext in ['png','pdf','svg']:fig.savefig(out/f'{stem}.{ext}',dpi=170,facecolor=fig.get_facecolor())
 svg=out/f'{stem}.svg';svg.write_text('\n'.join(s.rstrip() for s in svg.read_text().splitlines())+'\n');plt.close(fig)
 # Compact numerical record used in the report.
 eligible=summary[summary.studies_estimated>=2]
 details={'claims':len(summary),'claims_with_two_or_more_studies':len(eligible),'same_direction_claims':int(eligible.interpretation.eq('Same estimated direction across studies').sum()),'mixed_direction_claims':int(eligible.interpretation.str.startswith('Mixed').sum()),'all_estimates_match_published_direction':int((eligible.estimates_matching_direction==eligible.studies_estimated).sum()),'all_estimates_oppose_published_direction':int((eligible.estimates_opposing_direction==eligible.studies_estimated).sum()),'single_or_no_study_claims':int((summary.studies_estimated<2).sum()),'source':'canonical Fable TIER1_TIER2_nobig; AD versus Control only','scope':'descriptive study-specific directions and sizes; no pooled replication verdict'}
 (out/'headline.json').write_text(json.dumps(details,indent=2));print(json.dumps(details,indent=2))
if __name__=='__main__':main()
