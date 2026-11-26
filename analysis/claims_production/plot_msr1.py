"""Explain the MSR1 DLB claim using verified estimates, uncertainty and P-values."""
import json,math
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def main():
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 from matplotlib.lines import Line2D
 rows=[]
 for name in ['chia2025_original_chia','chia2025_retained']:
  receipt=json.loads((ROOT/'verification'/f'{name}.json').read_text())
  c=next(c for c in receipt['claims'] if c['gene']=='MSR1' and c['case']=='DLB')
  rows.append({k:float(c[k]) for k in ['logFC','SE','pval','padj','n_case','n_control','n_cells']})
 fig,(left,right)=plt.subplots(1,2,figsize=(14,7.5),gridspec_kw={'width_ratios':[1.15,1]},facecolor='#FAFBFD')
 fig.subplots_adjust(left=.23,right=.96,top=.71,bottom=.27,wspace=.28)
 labels=['Original paper data','Retained study cells']
 colors=['#667B96','#277F75']
 for ax in [left,right]:
  ax.set_facecolor('#FAFBFD');ax.set_ylim(-.55,1.65)
  for side in ['top','right','left']:ax.spines[side].set_visible(False)
  ax.spines['bottom'].set_color('#AAB5C0');ax.tick_params(axis='y',length=0)
  ax.grid(axis='x',color='#E2E7EC',linewidth=.8,zorder=0)
 left.axvline(0,color='#8995A1',linestyle='--',linewidth=1.3)
 left.set_xlim(-.8,2.65);left.set_xticks([-0.5,0,1,2]);left.set_yticks([1,0],labels)
 left.tick_params(axis='y',labelsize=12,pad=18)
 left.set_xlabel('DLB versus control: log₂ fold change',fontsize=11,labelpad=12)
 left.set_title('A larger estimate, with less uncertainty',loc='left',fontsize=13,weight='bold',pad=18)
 right.set_xscale('log');right.set_xlim(.005,1.7);right.set_yticks([])
 right.set_xticks([.01,.05,.2,1],['0.01','0.05','0.2','1'])
 right.set_xlabel('P-value (log scale; smaller is stronger evidence)',fontsize=10,labelpad=12)
 right.set_title('Only the nominal P-value crosses 0.05',loc='left',fontsize=13,weight='bold',pad=18)
 right.axvspan(.005,.05,color='#277F75',alpha=.07)
 right.axvline(.05,color='#8995A1',linestyle='--',linewidth=1.3)
 right.text(.05,1.53,'0.05 threshold',ha='center',fontsize=10,color='#526375')
 for row,y,color in zip(rows,[1,0],colors):
  effect=row['logFC'];half=1.96*row['SE']
  left.errorbar(effect,y,xerr=half,fmt='o',markersize=9,color=color,ecolor=color,capsize=5,linewidth=2.4,zorder=3)
  left.text(effect,y+.22,f"log₂FC {effect:.2f}  ·  {2**effect:.2f}×",ha='center',fontsize=11,color=color,weight='bold')
  left.text(-.75,y-.27,f"{int(row['n_cells']):,} microglia · SE {row['SE']:.2f}",fontsize=10,color='#526375')
  right.plot([row['pval'],row['padj']],[y,y],color='#CBD3DB',linewidth=2,zorder=1)
  right.scatter(row['pval'],y,s=80,color=color,zorder=3)
  right.scatter(row['padj'],y,s=60,marker='D',facecolors='#FAFBFD',edgecolors='#697787',linewidth=1.6,zorder=3)
  right.text(row['pval'],y+.19,f"{row['pval']:.4f}" if y==0 else f"{row['pval']:.3f}",ha='center',fontsize=11,color=color,weight='bold')
  right.text(row['padj'],y-.23,f"FDR {row['padj']:.3f}",ha='center',fontsize=10,color='#526375')
  right.text(row['pval'],y-.35,'Reproduced*' if y==0 else 'Direction only',ha='center',fontsize=10,color=color)
 right.legend(handles=[Line2D([0],[0],marker='o',color='none',markerfacecolor='#277F75',markeredgecolor='#277F75',label='Nominal P'),Line2D([0],[0],marker='D',color='none',markerfacecolor='none',markeredgecolor='#697787',label='Adjusted P (FDR)')],loc='upper center',bbox_to_anchor=(.5,-.22),ncol=2,frameon=False,fontsize=10)
 fig.text(.05,.93,'MSR1 in DLB microglia: why one claim changes category',fontsize=22,weight='bold',color='#24364A')
 fig.text(.05,.87,'Same study and model: raw donor-sum DESeq2 adjusted for sex · 6 DLB donors versus 4 controls in both runs',fontsize=12,color='#526375')
 fig.text(.05,.80,'Direction stays positive. The estimate increases, and its standard error falls after restricting to retained cells.',fontsize=12,color='#24364A')
 fig.text(.05,.14,'*“Reproduced” uses the registered nominal P < 0.05 rule. Neither run passes FDR < 0.05.',fontsize=12,weight='bold',color='#885D35')
 fig.text(.05,.075,'Bars: approximate 95% Wald intervals (estimate ± 1.96 × SE). Retained data contain 1,146 versus 1,712 microglia.\nThis is a change in a within-study reconstruction, not independent replication or proof that filtering improves the biology.',fontsize=10.5,color='#526375',linespacing=1.6)
 out=ROOT/'results';out.mkdir(exist_ok=True)
 for ext in ['png','pdf','svg']:fig.savefig(out/f'chia_msr1_dlb.{ext}',dpi=180,facecolor=fig.get_facecolor())
 svg=out/'chia_msr1_dlb.svg';svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines())+'\n')
 plt.close(fig)
 (out/'chia_msr1_dlb_values.json').write_text(json.dumps({'rows':dict(zip(labels,rows)),'interval':'approximate Wald 95%, logFC +/- 1.96*SE','criterion':'positive logFC and nominal P<0.05; neither passes FDR<0.05'},indent=2))

if __name__=='__main__':main()
