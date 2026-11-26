"""Plot sampling sensitivity separately from exploratory study concordance."""
from pathlib import Path
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).parent
stability=pd.read_csv(p/'downloads/pilot_comparison/effect_stability.csv')
pairs=pd.read_csv(p/'downloads/analysis/pairwise_concordance.csv')
fig,axes=plt.subplots(1,2,figsize=(13,6),gridspec_kw={'width_ratios':[1,1.15]})
for ax in axes:
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='x',alpha=.18);ax.set_axisbelow(True)
    ax.set_xlabel('Spearman correlation of gene log2 fold changes')
    ax.set_xlim(-1.03,1.03);ax.axvline(0,color='#999999',lw=.7)
left=stability[stability.model.eq('unadjusted')]
for j,(study,z) in enumerate(left.groupby('study')):
    offsets=np.linspace(-.19,.19,len(z)) if len(z)>1 else [0]
    axes[0].scatter(z.spearman,j+np.array(offsets),s=35,color='#176B87',alpha=.8)
axes[0].set_yticks(range(left.study.nunique()),sorted(left.study.unique()));axes[0].invert_yaxis()
axes[0].set_title('Pilot versus full data',loc='left',fontweight='bold',pad=15)
labels=[]
for j,(ct,z) in enumerate(pairs.groupby('cell_type')):
    offsets=np.linspace(-.2,.2,len(z)) if len(z)>1 else [0]
    axes[1].scatter(z.spearman,j+np.array(offsets),s=35,color='#A34A28',alpha=.8)
    labels.append(ct)
axes[1].set_yticks(range(len(labels)),labels);axes[1].invert_yaxis()
axes[1].set_title('Between studies: full data',loc='left',fontweight='bold',pad=15)
fig.suptitle('Integrated dataset: sampling sensitivity and study agreement',x=.03,ha='left',fontsize=16,fontweight='bold')
fig.text(.03,.045,'Left: one point per unadjusted disease model; the pilot is a subset of the full data.\nRight: one point per study pair and cell type for AD versus control; regions differ. Neither panel establishes independent replication.',fontsize=10,color='#444444')
fig.tight_layout(rect=[.01,.12,.99,.92],w_pad=3)
fig.savefig(p/'comparison.png',dpi=180);plt.close(fig)
