"""Create the auditable claim registry from named Results statements."""
from pathlib import Path
import csv,json,re
root=Path(__file__).resolve().parents[2];out=Path(__file__).parent/'tier12_claims';out.mkdir(exist_ok=True)
specs={
'GSE263468':('dharshini2026','MAST donor random effect plus bootstrap or DESeq2 consensus',.05,.1),
'GSE243292':('nguyen2020','Scanpy Wilcoxon BH',.05,.1),
'GSE303823':('chia2025','MAST and DESeq2; code differs from Methods',.01,1),
'GSE284141':('farrell2025','Seurat SCT Wilcoxon',.05,0),
'GSE327289':('estrella2026','Seurat MAST donor latent variable',.05,.25),
'GSE138852':('grubman2019','edgeR quasi-likelihood F test',.01,.5),
'GSE287652':('rodriguez2025','donor pseudobulk DESeq2',.05,0)}
allrows=[]
def add(s,genes,cell,direction='up',comparison='AD vs control',region='',effect='',notes='',label='',column='author_cell_type',case='AD',control='Control'):
 paper=next((root/'papers/results'/s).glob('*/paper.md'));lines=paper.read_text().splitlines();name,method,alpha,fc=specs[s]
 for gene in genes.split(','):
  hits=[(i+1,l) for i,l in enumerate(lines) if re.search(r'\b'+re.escape(gene)+r'\b',l) and len(l)<6000 and 'picture text' not in l]
  # Record a short literal excerpt around the named gene; preserve source line for review.
  if hits:
   line,text=hits[0];words=text.split();k=next((i for i,w in enumerate(words) if gene in w),0);quote=' '.join(words[max(0,k-5):k+12])
  else:line=0;quote='See named gene in Results or figure legend'
  allrows.append(dict(study=s,paper=name,claim_id=f'{name}_C{1+sum(r["study"]==s for r in allrows):02d}',gene=gene,cell_type=cell,direction=direction,comparison=comparison,brain_region=region,sex_subset='',paper_method=method,paper_effect=effect,source=str(paper.relative_to(root))+':'+str(line),quote=quote,notes=notes,data_label=label or cell,label_column=column,case=case,control=control,alpha=alpha,min_abs_logfc=fc))
for region in ['BA9','BA17']:
 add('GSE263468','KCNIP4,CSMD1,GRIN2A,GRM7,PTPRT,SLC24A2,UBE2E2,LINGO2,TAFA1,TAFA2,AUTS2','Ex5',comparison='intermediate vs low pathology',region=region,label='Ex5:[RORB-CUX2-EYA4-LAMA3]',case='intermediate',control='low',notes='Consensus required; pseudobulk alone is a robustness test.')
add('GSE243292','CD163','ARM',comparison='ARM vs homeostatic',region='Dorsolateral prefrontal cortex',effect='log2FC 5.1; padj 2.48e-7',column='microglia_subpopulations',case='ARM',control='Homeostatic')
add('GSE243292','ARHGAP15,ARHGAP24,BMP2K,CSGALNACT1,FGD4,FOXP1,N4BP2L2,USP39','Motile',comparison='Motile vs homeostatic',column='microglia_subpopulations',case='Motile',control='Homeostatic')
add('GSE243292','FTL,FTH1','Dystrophic',comparison='Dystrophic vs homeostatic',column='microglia_subpopulations',case='Dystrophic',control='Homeostatic',notes='Markers used to describe original states; not independent validation of subtype naming.')
for disease in ['AD','DLB','PDD']:
 for gene,cell in [('MSR1','Microglia'),('HSPA1A','Oligodendrocyte')]:add('GSE303823',gene,cell,comparison=disease+' vs control',case=disease,notes='DLB and PDD retained because user requested all paper results; distinguish from AD replication.')
for cell,direction in [('Endothelial cell','up'),('Pericyte','up'),('Astrocyte','up'),('Microglia','down')]:
 add('GSE284141','APOE',cell,direction,comparison='DSAD vs EOAD',case='DSAD',control='EOAD',column='cell_type_coarse',notes='Paper specifies subtypes; absent author labels. Broad Fable label tests are adaptations, not exact subtype reproduction.')
add('GSE284141','APOE','Astrocyte',comparison='DSAD vs control',case='DSAD',column='cell_type_coarse',notes='Paper specifies a second astrocyte subtype; broad-label adaptation only.')
add('GSE327289','HSPA1A,HSPA1B,HSPH1,HSP90AA1,RPS11,RPS13,RPS27,RPS27A,RPL3,RPL9,RPL23A,RPL41,HLA-B,CLDN5','Capillary EC',region='Inferior temporal gyrus (BA20)',notes='Author MAST fixed donor is rank deficient with diagnosis. Paper says BH; code uses Seurat adjusted p.')
add('GSE138852','HLA-E,MEF2C,NFKBIA','Endothelial',label='endo',region='Entorhinal cortex')
add('GSE138852','CX3CR1,P2RY12,P2RY13,CD86,CD83,LPAR6,GPR183','Microglia','down',label='mg',region='Entorhinal cortex')
add('GSE138852','C3','a2',column='author_subcluster',region='Entorhinal cortex')
add('GSE138852','APOE','OPC subpopulations','down',label='UNMAPPED',notes='Abstract does not identify exact OPC subpopulations; no broad-label substitution.')
for gene,cell,direction,effect in [('BIN1','Oligodendrocyte','up','log2FC .5; padj .0023'),('FBN2','Inhibitory neuron','up','log2FC 1.3; padj .000015'),('RELN','Inhibitory neuron','down','log2FC -.66; nominal P .035'),('SPRY4-AS1','Inhibitory neuron','down','log2FC -1.5; padj .0027'),('FGF1','Inhibitory neuron','down','log2FC -.9; padj .011'),('RELN','Excitatory neuron','down','log2FC -2.88; padj .00042'),('SNX31','Inhibitory neuron','up','log2FC 1.89; padj .00093'),('SNX31','Excitatory neuron','up','log2FC 2.25; padj .000026'),('AQP4','Astro_s2','up','log2FC 1.23; padj 3.67e-7'),('ENC1','Inh_s0','up','log2FC 1.31; padj .0026'),('FGF1','Inh_s1','down','log2FC -1.97; padj .00033')]:
 add('GSE287652',gene,cell,direction,comparison='preclinical AD vs control',case='Preclinical AD',region='Entorhinal cortex',column='author_cell_type',effect=effect,notes='SPRY4-AS1 alias LOC101926941. RELN inhibitory criterion is nominal P, reported separately from FDR.')
for s,(name,method,alpha,fc) in specs.items():
 d=out/name;d.mkdir(exist_ok=True);rows=[r for r in allrows if r['study']==s]
 with (d/'claims.csv').open('w') as f:w=csv.DictWriter(f,fieldnames=allrows[0]);w.writeheader();w.writerows(rows)
 (d/'config.yaml').write_text(json.dumps({'study':s,'paper':name,'method':method,'alpha':alpha,'min_abs_logfc':fc,'raw_counts':'layers/counts','normalization_target':10000,'annotation_route':'deposited labels where available; explicit Fable sensitivity otherwise','minimum_donor_cells':20,'minimum_donors_per_group':2,'claims':rows},indent=2))
with (out/'claims.csv').open('w') as f:w=csv.DictWriter(f,fieldnames=allrows[0]);w.writeheader();w.writerows(allrows)
print('Claims:',len(allrows));print({s:sum(r['study']==s for r in allrows) for s in specs})
