"""F6 correlation mapper: the computations of spec 7.9 / R3 section 6, as plain functions.

Data model. A *source* is one side of a comparison, for example "GSE263468, NeuN-sorted, 10x,
paired units". It holds raw-count sums per donor and group over a fixed gene universe:
counts[d, k, g] (float64 holding integers) and ncells[d, k]. A *profile* is the sum over a set of
donors for one group. Everything downstream works on profiles thinned to a common total.
"""
import numpy as np
import pandas as pd
from scipy import stats

NEURONAL = ("excitatory_neuron", "inhibitory_neuron")


# --------------------------------------------------------------------------------------------
# Sources
# --------------------------------------------------------------------------------------------
class Source:
    def __init__(self, name, study, role, donors, groups, counts, ncells, broad):
        self.name = name            # e.g. "S263_paired10x"
        self.study = study          # accession
        self.role = role            # "sorted" or "unsorted"
        self.donors = list(donors)  # D
        self.groups = list(groups)  # K
        self.counts = counts        # D x K x G
        self.ncells = ncells        # D x K
        self.broad = dict(broad)    # group -> broad class

    def profile(self, donor_mask=None):
        """Sum over donors: K x G counts and K cells, K donors-with-cells."""
        if donor_mask is None:
            donor_mask = np.ones(len(self.donors), dtype=bool)
        c = self.counts[donor_mask].sum(axis=0)
        n = self.ncells[donor_mask].sum(axis=0)
        nd = (self.ncells[donor_mask] > 0).sum(axis=0)
        return c, n, nd

    def neuronal(self):
        return [g for g in self.groups if self.broad.get(g) in NEURONAL]


def assessable(c, n, nd, T, min_cells, min_donors):
    """Boolean per group: enough cells, donors and counts to be thinned to T."""
    tot = c.sum(axis=1)
    return (n >= min_cells) & (nd >= min_donors) & (tot >= T)


# --------------------------------------------------------------------------------------------
# Depth: binomial thinning (step 2)
# --------------------------------------------------------------------------------------------
def thin(c, T, rng, cols=None):
    """Binomially thin each row of c (K x G integer counts) to expected total T.

    The keep probability is T / row total over all G columns; if cols is given, only those
    columns are drawn (equivalent, since genes are thinned independently).
    """
    tot = c.sum(axis=1)
    p = np.minimum(1.0, T / np.maximum(tot, 1))
    sub = c if cols is None else c[:, cols]
    n = np.rint(sub).astype(np.int64)
    return rng.binomial(n, p[:, None]).astype(np.float64)


def scale(c, T, cols=None):
    """Deterministic expectation of thin(): counts * T / total."""
    tot = c.sum(axis=1)
    f = T / np.maximum(tot, 1)
    sub = c if cols is None else c[:, cols]
    return sub * f[:, None]


def logx(x):
    return np.log2(x + 1.0)


# --------------------------------------------------------------------------------------------
# Similarity (steps 4 and 5)
# --------------------------------------------------------------------------------------------
def centre(L, groups, centre_groups):
    """Subtract, per gene, the mean of log expression over centre_groups (rows of L)."""
    idx = [groups.index(g) for g in centre_groups]
    if not idx:
        raise ValueError("no groups to centre on")
    return L - L[idx].mean(axis=0, keepdims=True)


def _rank_rows(M):
    return np.apply_along_axis(stats.rankdata, 1, M)


def corr_matrix(A, B, method="spearman"):
    """Correlation between every row of A and every row of B (genes in columns)."""
    if method == "spearman":
        A, B = _rank_rows(A), _rank_rows(B)
    A = A - A.mean(axis=1, keepdims=True)
    B = B - B.mean(axis=1, keepdims=True)
    na = np.sqrt((A * A).sum(axis=1))
    nb = np.sqrt((B * B).sum(axis=1))
    with np.errstate(invalid="ignore", divide="ignore"):
        return (A @ B.T) / np.outer(na, nb)


def similarity(cA, gA, cB, gB, cols, T, centre_on, rng, reps, method="spearman", centred=True,
               deterministic=False):
    """Mean (and SD) over thinning replicates of the K_A x K_B correlation matrix.

    cA, cB: K x G profiles (raw count sums) of the assessable groups gA, gB.
    centre_on: groups used for within-source centring (must be in both gA and gB).
    """
    mats = []
    nrep = 1 if deterministic else reps
    for _ in range(nrep):
        if deterministic:
            xA, xB = scale(cA, T, cols), scale(cB, T, cols)
        else:
            xA, xB = thin(cA, T, rng, cols), thin(cB, T, rng, cols)
        LA, LB = logx(xA), logx(xB)
        if centred:
            LA, LB = centre(LA, gA, centre_on), centre(LB, gB, centre_on)
        mats.append(corr_matrix(LA, LB, method))
    mats = np.array(mats)
    return mats.mean(axis=0), (mats.std(axis=0, ddof=1) if nrep > 1 else np.zeros(mats.shape[1:]))


def best_matches(R, gA, gB, candidates_B=None):
    """Per row group of A: best column group of B, mutual or not, gap to second best."""
    cand = list(range(len(gB))) if candidates_B is None else [gB.index(g) for g in candidates_B]
    rows = []
    for i, g in enumerate(gA):
        r = R[i, cand]
        order = np.argsort(-r)
        j = cand[order[0]]
        second = r[order[1]] if len(order) > 1 else np.nan
        back = int(np.argmax(R[:, j]))
        rows.append({"group": g, "best_match": gB[j], "rho_best": R[i, j],
                     "second_match": gB[cand[order[1]]] if len(order) > 1 else "",
                     "gap_to_second": R[i, j] - second, "mutual": gA[back] == gB[j],
                     "rho_same": R[i, gB.index(g)] if g in gB else np.nan})
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------------------------
# Genes (step 3)
# --------------------------------------------------------------------------------------------
def cpm(c):
    tot = c.sum(axis=-1, keepdims=True)
    return c / np.maximum(tot, 1) * 1e6


def detection_floor(neuron_cpm, d1_cpm, d2_fold, d2_ref_min):
    """neuron_cpm: studies x genes (pooled unsorted neurons). Returns pass mask and reasons.

    D1: CPM >= d1_cpm in every study.
    D2: in every study, CPM >= median CPM of the other studies / d2_fold, wherever that median
        is >= d2_ref_min (catches genes a study barely counts, e.g. GSE263468's empty unspliced part).
    """
    S, G = neuron_cpm.shape
    d1 = neuron_cpm >= d1_cpm
    d2 = np.ones((S, G), dtype=bool)
    for s in range(S):
        others = np.delete(neuron_cpm, s, axis=0)
        med = np.median(others, axis=0) if S > 1 else neuron_cpm[s]
        check = med >= d2_ref_min
        d2[s] = ~check | (neuron_cpm[s] >= med / d2_fold)
    return d1, d2


def nonneuronal_markers(class_cpm, neuron_cpm, fold, min_cpm):
    """class_cpm: list per study of (classes x genes) CPM of non-neuronal broad classes.

    A gene marks a non-neuronal class in a study if its CPM in some class is >= fold x its pooled
    neuronal CPM and >= min_cpm. Returns studies x genes boolean and the argmax class per study.
    """
    out, which = [], []
    for cc, nc in zip(class_cpm, neuron_cpm):
        if cc.shape[0] == 0:
            out.append(np.zeros_like(nc, dtype=bool))
            which.append(np.full(nc.shape, -1))
            continue
        mx = cc.max(axis=0)
        out.append((mx >= fold * nc) & (mx >= min_cpm))
        which.append(cc.argmax(axis=0))
    return np.array(out), which


def select_markers(selection, T, n_top, min_lfc):
    """Discriminating genes from the selection studies only.

    selection: list of (profiles K x G restricted to universe, groups, neuronal groups assessable).
    For each neuronal group k and study: lfc = log2(x_k + 1) - log2(mean_{j != k} x_j + 1), with x
    the profile scaled to T. Score = min over selection studies where k is assessable. Top n_top
    genes per group with score >= min_lfc; returns the union (sorted column indices) and a table.
    """
    per_group = {}
    for c, groups, neur in selection:
        X = scale(c, T)
        idx = [groups.index(g) for g in neur]
        for g in neur:
            i = groups.index(g)
            others = [j for j in idx if j != i]
            if not others:
                continue
            lfc = logx(X[i]) - logx(X[others].mean(axis=0))
            per_group.setdefault(g, []).append(lfc)
    chosen, rows = set(), []
    for g, lfcs in per_group.items():
        score = np.min(np.array(lfcs), axis=0)
        order = np.argsort(-score)[:n_top]
        order = [o for o in order if score[o] >= min_lfc]
        chosen.update(order)
        rows += [{"group": g, "gene_col": int(o), "score": float(score[o]), "n_studies": len(lfcs)}
                 for o in order]
    return np.array(sorted(chosen), dtype=int), pd.DataFrame(rows)


# --------------------------------------------------------------------------------------------
# Jackknife (step 7)
# --------------------------------------------------------------------------------------------
def jackknife_one(theta_full, theta_del):
    """Delete-one-donor jackknife for one sample of D donors."""
    th = np.asarray(theta_del, dtype=float)
    D = len(th)
    pseudo = D * theta_full - (D - 1) * th
    var = (D - 1) / D * np.sum((th - th.mean()) ** 2)
    return {"D": D, "pseudo_mean": float(pseudo.mean()), "var": float(var),
            "loo_min": float(th.min()), "loo_max": float(th.max())}


def jk_interval(est, var, df, level=0.95):
    if df < 1 or not np.isfinite(var):
        return np.nan, np.nan, np.nan
    se = np.sqrt(var)
    t = stats.t.ppf(0.5 + level / 2, df)
    return se, max(-1.0, est - t * se), min(1.0, est + t * se)
