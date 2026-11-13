"""How often B1's 'defined by one value' rule fires for donor-level covariates by chance.
Donor-level values (sex, AD/Control/Intermediate/non-AD condition, APOE e4) are permuted across donors within study;
for each permutation the rule (top share >= 0.90 among recorded nuclei, expected share from class make-up < 0.75,
coverage >= 0.5) is applied to every cluster, before and after B1's nesting (clusters already explained by one or two
donors, or by one study at >= 90%, are removed first). Read-only on B1's obs copies and tables."""
import numpy as np
import pandas as pd
from rv_common import harmonised_sample_id

W = "/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode/b1/work"
T = "/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/tables"
src = open("/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/scripts/02_structure_metrics.py").read()
ns = {}
exec(src[src.index("BROAD = {"):src.index("}\n", src.index("BROAD = {")) + 1], ns)
BROAD = ns["BROAD"]
libf = pd.read_csv(f"{T}/library_flags.tsv", sep="\t", dtype=str, keep_default_na=False).set_index("sample_id")
donf = pd.read_csv(f"{T}/donor_flags.tsv", sep="\t", dtype=str, keep_default_na=False).set_index("donor_id")
SPEC = {"EXC_custom": ("study", "sample_id", "cell_type", "leiden_r1"), "EXC_fable": ("study", "sample", "cell_type_coarse", "leiden_int_r1.0"),
        "EXC_clawbio": ("dataset", "sample", "cell_type", "atlas_leiden"), "ALL_custom": ("study", "sample_id", "cell_type", "leiden_r1"),
        "ALL_fable": ("study", "sample_id", "cell_type_coarse", "leiden_r1.0")}
rng = np.random.default_rng(5)
B = 200
rows = []
for tag, (sc, lc, lab, cl) in SPEC.items():
    o = pd.read_parquet(f"{W}/{tag}/obs.parquet", columns=[sc, lc, lab, cl])
    lib = np.array([harmonised_sample_id(tag, a, b) for a, b in zip(o[sc].astype(str), o[lc].astype(str))], dtype=object)
    don = libf.loc[lib, "donor_id"].to_numpy()
    donors, di = np.unique(don, return_inverse=True)
    classes, ci = np.unique(o[lab].astype(str).map(BROAD).to_numpy().astype(str), return_inverse=True)
    clus, ki = np.unique(o[cl].astype(str).to_numpy(), return_inverse=True)
    K, Cn, D = len(clus), len(classes), len(donors)
    N = np.zeros((K, Cn, D))
    np.add.at(N, (ki, ci, di), 1)
    nk = N.sum((1, 2))
    kd = N.sum(1)  # K x D
    sh = np.sort(kd / nk[:, None], axis=1)[:, ::-1]
    don_defined = (sh[:, 0] >= 0.9) | (sh[:, :2].sum(1) >= 0.9)
    dstudy = donf.loc[donors, "study"].to_numpy()
    st_codes, st_inv = np.unique(dstudy, return_inverse=True)
    ks = np.stack([kd[:, st_inv == s].sum(1) for s in range(len(st_codes))], 1)
    study_defined = (ks / nk[:, None]).max(1) >= 0.9
    nested_out = don_defined | study_defined
    pkc = N.sum(2) / nk[:, None]  # p(class | cluster)
    for cov, col in [("sex", "sex_flag"), ("condition", "condition"), ("apoe4", "apoe4_flag")]:
        v0 = donf.loc[donors, col].to_numpy().astype(object)

        def count(v):
            vals = [x for x in np.unique(v) if x != ""]
            M = np.stack([(v == x).astype(float) for x in vals], 1)  # D x V
            kv = kd @ M  # K x V
            rec = kv.sum(1)
            cv = N.sum(0) @ M  # C x V
            pvc = cv / np.maximum(cv.sum(1, keepdims=True), 1)
            share = kv / np.maximum(rec[:, None], 1)
            top = share.argmax(1)
            exp = (pkc * pvc[:, top].T).sum(1)
            ok = (share.max(1) >= 0.9) & (exp < 0.75) & (rec / nk >= 0.5)
            return ok.sum(), (ok & ~nested_out).sum()

        obs_all, obs_nest = count(v0)
        null = []
        for _ in range(B):
            v = v0.copy()
            for s in np.unique(dstudy):
                ii = np.flatnonzero((dstudy == s) & (v0 != ""))
                v[ii] = v0[rng.permutation(ii)]
            null.append(count(v))
        null = np.array(null)
        rows.append(dict(object=tag, covariate=cov, clusters=K, observed_pass_before_nesting=obs_all,
                         null_mean_before_nesting=null[:, 0].mean(), null_q95_before=np.quantile(null[:, 0], 0.95),
                         observed_pass_after_nesting=obs_nest, null_mean_after_nesting=null[:, 1].mean(),
                         null_q95_after=np.quantile(null[:, 1], 0.95),
                         p_any_after_nesting_under_null=(null[:, 1] > 0).mean()))
    rows.append(dict(object=tag, covariate="(cluster sizes)", clusters=K,
                     observed_pass_before_nesting=int(don_defined.sum()), observed_pass_after_nesting=int((nk < 100).sum()),
                     null_mean_before_nesting=float(np.median(nk))))
    print(tag, "done", flush=True)
r = pd.DataFrame(rows)
pd.set_option("display.width", 250)
print(r.round(3).to_string())
r.to_csv("out_local/cluster_rule_null.tsv", sep="\t", index=False)
