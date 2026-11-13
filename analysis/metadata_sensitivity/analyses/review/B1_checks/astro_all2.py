import numpy as np, pandas as pd
from rv_common import harmonised_sample_id
W="/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode/b1/work"; T="/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/tables"
libf=pd.read_csv(f"{T}/library_flags.tsv",sep="\t",dtype=str,keep_default_na=False).set_index("sample_id")
donf=pd.read_csv(f"{T}/donor_flags.tsv",sep="\t",dtype=str,keep_default_na=False).set_index("donor_id")
o=pd.read_parquet(f"{W}/ALL_custom/obs.parquet",columns=["study","sample_id","cell_type","leiden_r1.5","score_Reactive_astrocyte","orig_barcode","obs_name"])
lib=np.array([harmonised_sample_id("ALL_custom",a,b) for a,b in zip(o.study.astype(str),o.sample_id.astype(str))],dtype=object)
o["donor"]=libf.loc[lib,"donor_id"].to_numpy(); o["sort"]=libf.loc[lib,"sort_flag"].to_numpy(); o["lib"]=lib
a=o[o.cell_type.astype(str)=="Astrocyte"].copy()
a["cl"]=a["leiden_r1.5"].astype(str)
print(a.groupby("cl").score_Reactive_astrocyte.median().loc[["1","3"]])
# overlap with EXC custom cluster 8 via library + barcode
a=a[a.sort=="unsorted"]
a["hi"]=a.cl=="3"
g=a.groupby("donor").agg(n=("hi","size"),prop=("hi","mean"))
g["study"]=donf.loc[g.index,"study"].to_numpy(); g["cond"]=donf.loc[g.index,"condition"].to_numpy()
g=g[(g.n>=20)&g.cond.isin(["AD","Control"])]
print(g.groupby(["study","cond"]).prop.agg(["mean","size"]).round(3))
rng=np.random.default_rng(3)
d=g[g.study=="GSE263468"]; x=d.prop.to_numpy(); lab=d.cond.to_numpy()
t=x[lab=="AD"].mean()-x[lab=="Control"].mean()
nul=np.array([(lambda l: x[l=="AD"].mean()-x[l=="Control"].mean())(rng.permutation(lab)) for _ in range(9999)])
print("GSE263468 AD-Control diff",round(t,4),"p",(1+(np.abs(nul)>=abs(t)).sum())/10000,"nAD",(lab=="AD").sum(),"nC",(lab=="Control").sum())
def stat(d):
    num=den=0
    for s,dd in d.groupby("study"):
        x=dd.prop[dd.cond=="AD"]; y=dd.prop[dd.cond=="Control"]
        if len(x)>=2 and len(y)>=2:
            w=len(x)*len(y)/(len(x)+len(y)); num+=w*(x.mean()-y.mean()); den+=w
    return num/den
print("same split, EXC studies only:", round(stat(g[g.study!="GSE263468"]),4))
