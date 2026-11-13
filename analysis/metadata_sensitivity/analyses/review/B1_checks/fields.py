import numpy as np, pandas as pd
from rv_common import harmonised_sample_id
W="/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode/b1/work"; T="/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/tables"
libf=pd.read_csv(f"{T}/library_flags.tsv",sep="\t",dtype=str,keep_default_na=False).set_index("sample_id")
donf=pd.read_csv(f"{T}/donor_flags.tsv",sep="\t",dtype=str,keep_default_na=False).set_index("donor_id")
S={"EXC_custom":("study","sample_id",["ad_stage","diagnosis"]),"ALL_custom":("study","sample_id",["ad_path_stage","disease_category"]),
   "EXC_fable":("study","sample",["ad_pathology_stage","diagnosis"]),"ALL_fable":("study","sample_id",["disease_group","braak_group","diagnosis"]),
   "EXC_clawbio":("dataset","sample",["diagnosis_harmonised"])}
for t,(sc,lc,f) in S.items():
    o=pd.read_parquet(f"{W}/{t}/obs.parquet",columns=[sc,lc]+f)
    lib=np.array([harmonised_sample_id(t,a,b) for a,b in zip(o[sc].astype(str),o[lc].astype(str))],dtype=object)
    o["donor"]=libf.loc[lib,"donor_id"].to_numpy()
    d=o.drop_duplicates(["donor"]+f).copy()
    nper=d.groupby("donor").size(); print(t,"donors with >1 value of",f,":",(nper>1).sum())
    d["B1_condition"]=donf.loc[d.donor,"condition"].to_numpy()
    print(pd.crosstab([d[x].astype(str) for x in f[:1]],d.B1_condition).to_string()); print()
