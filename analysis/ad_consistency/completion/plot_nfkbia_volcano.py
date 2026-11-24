"""Compare full-gene endothelial results, with NFKBIA highlighted."""
from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'results/nfkbia_focus'
paths=[OUT/'original/de_results.csv.gz',ROOT/'results/results/all_AD_related/de/017.csv.gz']
data=[pd.read_csv(paths[0]).rename(columns={'padj':'FDR'}),pd.read_csv(paths[1]).rename(columns={'adj.P.Val':'FDR'})]
assert all(len(d[d.gene.eq('NFKBIA')])==1 for d in data)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'pdf.fonttype':42,'svg.fonttype':'none'})
fig,axes=plt.subplots(1,2,figsize=(13.8,8.4),sharex=True,sharey=True)
fig.subplots_adjust(left=.075,right=.97,bottom=.26,top=.76,wspace=.13)
ink='#172C3C';teal='#087E80';red='#B75F4C';gray='#B8C2C9';gold='#E4A52B'
titles=['Original Grubman data','All eligible AD-related data']
subtitles=['GSE138852 · AD vs control\nCell-level edgeR · 98 cells (37 AD; 61 control)',
           '5 studies · expanded cases vs control\nDonor/pool limma-voom · 40 case; 16 control profiles']
for i,(ax,d) in enumerate(zip(axes,data)):
    y=-np.log10(np.maximum(d.FDR, np.finfo(float).tiny))
    sig=d.FDR.lt(.05)
    for mask,color in [(~sig,gray),(sig & d.logFC.lt(0),red),(sig & d.logFC.ge(0),teal)]:
        ax.scatter(d.loc[mask,'logFC'],y[mask],s=9,color=color,alpha=.65,edgecolors='none',rasterized=True)
    ax.axhline(-np.log10(.05),color='#647580',lw=1,ls='--')
    ax.axvline(0,color='#D0D7DC',lw=.9)
    r=d[d.gene.eq('NFKBIA')].iloc[0];ny=-np.log10(r.FDR)
    ax.scatter([r.logFC],[ny],s=100,color=gold,edgecolors=ink,linewidths=1.2,zorder=5)
    ax.annotate(f'NFKBIA\nlog₂ FC +{r.logFC:.3f}\nFDR {r.FDR:.4f}',
                xy=(r.logFC,ny),xytext=(1.0,6.1),fontsize=11,weight='bold',color=ink,
                arrowprops={'arrowstyle':'-','color':ink,'lw':1.2},
                bbox={'facecolor':'white','edgecolor':'none','alpha':.9,'pad':4})
    ax.set_title(titles[i],loc='left',fontsize=17,weight='bold',pad=59,color=ink)
    ax.text(0,1.035,subtitles[i],transform=ax.transAxes,fontsize=10.5,color='#647580',linespacing=1.5)
    ax.text(.035,.96,f'{len(d):,} tested genes\n{sig.sum():,} with FDR < 0.05',transform=ax.transAxes,va='top',fontsize=10,color=ink)
    ax.set_xlim(-5.5,3.5);ax.set_ylim(-.3,16.5)
    ax.set_xlabel('Log₂ fold change versus control',labelpad=10)
    ax.grid(axis='y',alpha=.12)
    for s in ['top','right']:ax.spines[s].set_visible(False)
    for s in ['bottom','left']:ax.spines[s].set_color('#BEC8CE')
axes[0].set_ylabel('−log₁₀ FDR (all tested genes)',labelpad=10)
fig.text(.075,.94,'NFKBIA in endothelial cells: original and expanded data',fontsize=22,weight='bold',color=ink)
fig.text(.075,.895,'Full-gene volcano plots · identical axes · NFKBIA highlighted in gold',fontsize=12,color='#647580')
fig.text(.075,.185,'Teal: higher in cases, FDR < 0.05    •    Rust: lower in cases, FDR < 0.05    •    Grey: FDR ≥ 0.05',fontsize=10,color=ink)
fig.text(.075,.13,'Original panel: our reanalysis of the paper’s data, not a published figure. Its registered claim rule used FDR < 0.01\nand |log₂ FC| > 0.5; NFKBIA did not pass that stricter FDR threshold. Dashed lines show FDR = 0.05 in both panels.',fontsize=10,color='#647580',linespacing=1.5)
fig.text(.075,.055,'Expanded cases include AD, early-onset AD, Down syndrome-associated AD and preclinical AD neuropathology.\nThe expanded model adjusts for study–region and includes 11,781 cells. Data, case definitions and statistical methods differ.',fontsize=10,color='#647580',linespacing=1.5)
for ext in ['png','pdf','svg']:fig.savefig(OUT/f'nfkbia_volcano_comparison.{ext}',dpi=220)
(OUT/'volcano_provenance.json').write_text(json.dumps({'inputs':[{ 'path':str(p.relative_to(ROOT)), 'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in paths], 'original_remote':'claims_production_20261113T114044Z/original_grubman/grubman2019/contrast_000/de_results.csv.gz','note':'Existing full-gene tables; no models refitted; common FDR 0.05 display threshold.'},indent=2)+'\n')
print(OUT/'nfkbia_volcano_comparison.png')
