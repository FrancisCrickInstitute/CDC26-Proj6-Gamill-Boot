"""B3 step 8 (formatting only, no statistics): the markdown tables spliced into report.md.
Reads tables/effects.tsv, limma_results.tsv, sort_contrast.tsv, labelling_summary.tsv, labelling_comparison.tsv,
meta_analysis.tsv, global_checks.tsv and work/units.tsv.gz; writes work/md_*.md. Run from the analysis folder.
Run locally on 2026-11-13 with uv (pandas, numpy) on copies of the NEMO tables; it computes nothing new.
"""
import pandas as pd, numpy as np
LN2=np.log(2)
C=["glut","gaba","astro","oligo","opc","micro","endo","vasc","tcell","epend"]
N=dict(zip(C,["glutamatergic neuron","GABAergic interneuron","astrocyte","oligodendrocyte","oligodendrocyte precursor cell","microglial cell (incl. PVM)","endothelial cell","brain vascular cell (mural/fibroblast)","T cell (incl. NK)","ependymal cell"]))
T={"cus":"custom","fab":"fable5.1","cla":"ClawBio"}
def f(x,lo=None,hi=None):
    s=f"{x:+.2f}"
    if lo is not None: s+=f" [{lo:+.2f}, {hi:+.2f}]"
    return s.replace("-","−")
def fq(q): return f"{q:.3f}" if q>=0.001 else "<0.001"
e=pd.read_csv('tables/effects.tsv',sep='\t'); lr=pd.read_csv('tables/limma_results.tsv',sep='\t')
out=[]
for pool,var in [("exc","primary"),("all","primary"),("exc","with_sorted"),("all","with_sorted")]:
    out.append(f"\n**{pool} / {var}**\n")
    out.append("| Cell type | "+" | ".join(f"{T[p]}: log2 [95% CI], q (CLR); q (propeller)" for p in T)+" |")
    out.append("|---|---|---|---|")
    for c in C:
        cells=[]
        for p in T:
            s=f"{p}_{pool}"
            r=e[(e.source==s)&(e.variant==var)&(e.flag=='none')&(e.cls==c)].iloc[0]
            q1=lr[(lr.source==s)&(lr.variant==var)&(lr.analysis=='full')&(lr['class']==c)&(lr.model=='clr')].q_bh.iloc[0]
            q2=lr[(lr.source==s)&(lr.variant==var)&(lr.analysis=='full')&(lr['class']==c)&(lr.model=='propeller_logit')].q_bh.iloc[0]
            cells.append(f"{f(r.effect/LN2,r.ci_lo/LN2,r.ci_hi/LN2)}, q={fq(q1)}; {fq(q2)}")
        out.append(f"| {N[c]} | "+" | ".join(cells)+" |")
    n=e[(e.variant==var)&(e.flag=='none')&(e.source.str.endswith(pool))].groupby('source')[['n_ad','n_ctrl']].first()
    out.append("\nUnits (AD/control): "+"; ".join(f"{T[s[:3]]} {r.n_ad}/{r.n_ctrl}" for s,r in n.iterrows()))
open('work/md_full_effects.md','w').write("\n".join(out))
# sort contrast
sc=pd.read_csv('tables/sort_contrast.tsv',sep='\t')
o=["| Pool | Cell type | "+" | ".join(f"{t}: without → with sorted (shift [95% CI])" for t in T.values())+" |","|---|---|---|---|---|"]
for pool in ["exc","all"]:
    for c in C:
        cells=[]
        for t in T.values():
            r=sc[(sc.pool==pool)&(sc.team==t)&(sc.cls==c)].iloc[0]
            star="**" if r.ci_excludes_0 else ""
            cells.append(f"{f(r.effect_sorted_excluded)} → {f(r.effect_sorted_included)} ({star}{f(r['shift'],r.shift_lo,r.shift_hi)}{star})")
        o.append(f"| {pool} | {N[c]} | "+" | ".join(cells)+" |")
open('work/md_sort_contrast.md','w').write("\n".join(o))
# labelling summary + differences
ls=pd.read_csv('tables/labelling_summary.tsv',sep='\t')
o=["| Pool | Data | Pair | Shared donors | Pearson r of the ten effects | Same sign (of 10) | Largest difference (log2) | Classes whose difference CI excludes 0 |","|---|---|---|---|---|---|---|---|"]
for _,r in ls.iterrows():
    o.append(f"| {r.pool} | {'sorted excluded' if r.variant=='primary' else 'sorted included'} | {r.a} vs {r.b} | {r.n_common_donors} | {r.pearson_r:.2f} | {r.same_sign} | {r.max_abs_diff:.2f} | {r.classes_diff_ci_excludes_0} |")
lc=pd.read_csv('tables/labelling_comparison.tsv',sep='\t')
o.append("\n| Pool | Pair | Cell type | Effect a | Effect b | Difference a − b [95% CI] |\n|---|---|---|---|---|---|")
for _,r in lc[(lc.variant=='primary')&lc.ci_excludes_0].iterrows():
    o.append(f"| {r.pool} | {r.a} − {r.b} | {N[r.cls]} | {f(r.effect_a)} | {f(r.effect_b)} | {f(r['diff'],r.diff_lo,r.diff_hi)} |")
open('work/md_labelling.md','w').write("\n".join(o))
# meta
m=pd.read_csv('tables/meta_analysis.tsv',sep='\t')
o=["| Pool | Cell type | "+" | ".join(f"{t}: covariate model; random-effects meta [95% CI], I²" for t in T.values())+" |","|---|---|---|---|---|"]
for pool in ["exc","all"]:
    for c in C:
        cells=[]
        for t in T.values():
            r=m[(m.pool==pool)&(m.team==t)&(m.cls==c)].iloc[0]
            cells.append(f"{f(r.covariate_effect)}; {f(r.re_effect,r.re_lo,r.re_hi)}, {r.I2:.0%}")
        o.append(f"| {pool} | {N[c]} | "+" | ".join(cells)+" |")
o.append("\nStudies in the meta-analysis: "+"; ".join(f"{p}: {m[m.pool==p].studies.iloc[0]}" for p in ["exc","all"]))
open('work/md_meta.md','w').write("\n".join(o))
g=pd.read_csv('tables/global_checks.tsv',sep='\t')
print(g.to_string())
