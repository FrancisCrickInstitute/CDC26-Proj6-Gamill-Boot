"""Plot Hallmark signatures that pass correction across all pathway tests."""
from pathlib import Path
import pandas as pd,numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent/'results';d=pd.read_csv(ROOT/'hallmark_enrichment.csv');s=d[d.FDR_across_all_pathway_tests<.05].copy()
terms=s.groupby('term').FDR_across_all_pathway_tests.min().sort_values().index.tolist()
cells=['Astrocyte','Excitatory neuron','Inhibitory neuron','Microglia/PVM','Oligodendrocyte','OPC','Endothelial','Mural cell','Fibroblast','T/NK cell']
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'svg.fonttype':'none'})
fig,ax=plt.subplots(figsize=(12,10));fig.subplots_adjust(left=.33,right=.86,bottom=.25,top=.85)
x=[cells.index(c) for c in s.cell_type];y=[terms.index(t) for t in s.term]
sc=ax.scatter(x,y,s=s.overlap*12,c=-np.log10(s.FDR_across_all_pathway_tests),cmap='viridis',vmin=1.3,vmax=8,edgecolor='white',lw=.4)
ax.set_xticks(range(len(cells)),cells,rotation=45,ha='right');ax.set_yticks(range(len(terms)),terms);ax.invert_yaxis();ax.set_xlim(-.6,len(cells)-.4);ax.grid(alpha=.15);ax.set_axisbelow(True)
for sp in ax.spines.values():sp.set_visible(False)
cax=fig.add_axes([.90,.36,.015,.30]);cb=fig.colorbar(sc,cax=cax);cb.set_label('−log₁₀ pathway FDR')
fig.text(.05,.95,'Shared inflammatory and stress-response signatures',fontsize=20,weight='bold')
fig.text(.05,.905,'Hallmark over-representation among increased genes · 30 significant tests across 1,000 comparisons',fontsize=11)
fig.text(.05,.065,'Dot area: number of overlapping genes. Blank: FDR ≥ 0.05. No decreased-gene tests passed the same threshold.\nBackground: all tested genes in each cell type. BH correction covers all 50 Hallmarks × 10 cell types × 2 directions.\nSignature names describe gene sets; they do not establish pathway activation, UV exposure, or hormone effects.\nThese exploratory pathway results have not undergone leave-one-study-out enrichment checks.',fontsize=9.5,linespacing=1.5)
for ext in ['png','pdf','svg']:fig.savefig(ROOT/f'hallmark_patterns.{ext}',dpi=180)
