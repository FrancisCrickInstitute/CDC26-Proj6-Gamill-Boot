import numpy as np, pandas as pd
from rv_common import harmonised_sample_id
W="/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode/b1/work"; T="/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/tables"
src=open("/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/scripts/02_structure_metrics.py").read(); ns={}
exec(src[src.index("BROAD = {"):src.index("}\n",src.index("BROAD = {"))+1],ns); BROAD=ns["BROAD"]
libf=pd.read_csv(f"{T}/library_flags.tsv",sep="\t",dtype=str,keep_default_na=False).set_index("sample_id")
donf=pd.read_csv(f"{T}/donor_flags.tsv",sep="\t",dtype=str,keep_default_na=False).set_index("donor_id")
rng=np.random.default_rng(11)
def stat(p,l,s):
    num=den=0
    for k in np.unique(s):
        m=s==k; x=p[m&(l=="AD")]; y=p[m&(l=="Control")]
        if len(x)>=2 and len(y)>=2: w=len(x)*len(y)/(len(x)+len(y)); num+=w*(x.mean()-y.mean()); den+=w
    return num/den
def pp(p,l,s,B=1999):
    t=stat(p,l,s); nul=[]
    for _ in range(B):
        q=l.copy()
        for k in np.unique(s):
            ii=np.flatnonzero(s==k); q[ii]=l[rng.permutation(ii)]
        nul.append(stat(p,q,s))
    return t,(1+(np.abs(nul)>=abs(t)).sum())/(B+1)
for tag,(sc,lc,lab,cl,hi) in {"EXC_custom":("study","sample_id","cell_type","leiden_r1","8"),"EXC_fable":("study","sample","cell_type_coarse","leiden_int_r1.0","11")}.items():
    o=pd.read_parquet(f"{W}/{tag}/obs.parquet",columns=[sc,lc,lab,cl])
    lib=np.array([harmonised_sample_id(tag,a,b) for a,b in zip(o[sc].astype(str),o[lc].astype(str))],dtype=object)
    o["donor"]=libf.loc[lib,"donor_id"].to_numpy(); a=o[o[lab].astype(str).map(BROAD)=="Astro"]
    g=a.groupby("donor").agg(n=(cl,"size"),prop=(cl,lambda s:(s.astype(str)==hi).mean()))
    g=g[g.n>=20]; g["study"]=donf.loc[g.index,"study"].to_numpy(); g["cond"]=donf.loc[g.index,"condition"].to_numpy(); g=g[g.cond.isin(["AD","Control"])]
    p,l,s=g.prop.to_numpy(),g.cond.to_numpy(),g.study.to_numpy()
    full=stat(p,l,s); infl=[]
    for i,d in enumerate(g.index):
        m=np.arange(len(g))!=i; infl.append((d,stat(p[m],l[m],s[m])))
    infl=sorted(infl,key=lambda z:z[1])
    print(tag,"full",round(full,3),"| LODO min",[(d,round(v,3)) for d,v in infl[:3]],"max",[(d,round(v,3)) for d,v in infl[-2:]])
    for d,_ in infl[:2]:
        m=g.index!=d; t,pv=pp(p[m],l[m],s[m]); print("  without",d,round(t,3),"p",pv, g.loc[d,["prop","cond","study","n"]].to_dict())
    for d in ["GSE284141_D04","GSE243292_D3"]:
        if d in g.index: print("  ",d,g.loc[d,["prop","cond","n"]].to_dict(),"study median",round(g[g.study==g.loc[d,"study"]].prop.median(),3))
