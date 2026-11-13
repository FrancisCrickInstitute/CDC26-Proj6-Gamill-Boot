"""F8 shared functions: Milo-style neighbourhoods, the pooled per-neighbourhood estimate, the donor jackknife,
the spatial FDR and the mixing diagnostics. Rules are numbered as in RULES.md."""
import numpy as np
import scipy.sparse as sp
from scipy import stats
from scipy.sparse.csgraph import connected_components
from sklearn.neighbors import NearestNeighbors


# ---------- neighbours, graph, neighbourhoods (rules 15 to 18) ----------

def knn_exact(X, k, n_jobs=1):
    """Exact Euclidean k nearest neighbours of every row, the row itself left out (rule 15)."""
    n = X.shape[0]
    k = min(k, n - 1)
    nn = NearestNeighbors(n_neighbors=k + 1, algorithm="brute", metric="euclidean", n_jobs=n_jobs).fit(X)
    dist, idx = nn.kneighbors(X)
    is_self = idx == np.arange(n)[:, None]
    keep = ~is_self
    no_self = ~is_self.any(axis=1)          # ties with an identical row: drop the last neighbour instead
    keep[no_self, -1] = False
    return idx[keep].reshape(n, k).astype(np.int32), dist[keep].reshape(n, k).astype(np.float32)


def knn_graph(idx, k):
    """Undirected kNN graph from the first k neighbours (rule 16): i~j if either is among the other's k nearest."""
    n = idx.shape[0]
    rows = np.repeat(np.arange(n, dtype=np.int64), k)
    A = sp.csr_matrix((np.ones(n * k, dtype=np.int8), (rows, idx[:, :k].ravel())), shape=(n, n))
    A = A + A.T
    A.data[:] = 1
    A.eliminate_zeros()
    return A.tocsr()


def refined_sampling(X, idx, k, prop, seed, n_jobs=1, chunk=2000):
    """miloR .refined_sampling, 'reduced_dim' scheme (rule 17)."""
    rng = np.random.default_rng(seed)
    n = X.shape[0]
    m = int(np.floor(prop * n))
    samp = rng.choice(n, size=m, replace=False)
    med = np.empty((m, X.shape[1]), dtype=np.float64)
    for s in range(0, m, chunk):
        sl = samp[s:s + chunk]
        med[s:s + len(sl)] = np.median(X[idx[sl, :k]], axis=1)
    nn = NearestNeighbors(n_neighbors=1, algorithm="brute", n_jobs=n_jobs).fit(X)
    _, near = nn.kneighbors(med)
    return np.unique(near[:, 0]).astype(np.int64)


def make_nhoods(A, index_cells):
    """Neighbourhood x cell binary matrix: the index cell and its graph neighbours (rule 18)."""
    n = A.shape[0]
    m = len(index_cells)
    I = sp.csr_matrix((np.ones(m, dtype=np.int8), (np.arange(m), index_cells)), shape=(m, n))
    M = A[index_cells] + I
    M.data[:] = 1
    return M.tocsr().astype(np.int8)


def nhood_counts(M, sample_code, n_samples):
    n = M.shape[1]
    S = sp.csr_matrix((np.ones(n, dtype=np.float32), (np.arange(n), sample_code)), shape=(n, n_samples))
    return np.asarray((M.astype(np.float32) @ S).todense())


# ---------- estimate and jackknife (rules 20 to 24) ----------

class UnitDesign:
    """Units, their donors and neuron totals; sample code = 2*unit + (0 sorted, 1 unsorted)."""

    def __init__(self, unit_code, donor_of_unit, is_sorted):
        self.n_units = int(unit_code.max()) + 1
        self.unit_code = unit_code
        self.donor_of_unit = np.asarray(donor_of_unit)
        self.n_donors = int(self.donor_of_unit.max()) + 1
        self.set_fraction(is_sorted)

    def set_fraction(self, is_sorted):
        self.is_sorted = np.asarray(is_sorted, dtype=bool)
        self.sample_code = 2 * self.unit_code + (~self.is_sorted).astype(np.int64)
        tot = np.bincount(self.sample_code, minlength=2 * self.n_units).astype(float)
        self.Ns, self.Nu = tot[0::2], tot[1::2]
        T = self.Ns + self.Nu
        self.ws = self.Nu / T            # weight on sorted counts
        self.wu = self.Ns / T            # weight on unsorted counts


def mh_theta(Ys, Yu, ws, wu, units=None):
    """log2 Mantel-Haenszel pooled rate ratio per neighbourhood over the given units (rule 21)."""
    if units is None:
        units = np.arange(Ys.shape[1])
    num = Ys[:, units] @ ws[units] + 0.5 * ws[units].mean()
    den = Yu[:, units] @ wu[units] + 0.5 * wu[units].mean()
    return np.log2(num / den)


def theta_and_jackknife(C, design):
    """C: neighbourhood x sample counts. Returns theta (n,), theta without each donor (D, n), contrib (D, n)."""
    Ys, Yu = C[:, 0::2], C[:, 1::2]
    U = design.n_units
    allu = np.arange(U)
    theta = mh_theta(Ys, Yu, design.ws, design.wu, allu)
    D = design.n_donors
    tj = np.empty((D, C.shape[0]))
    contrib = np.zeros((D, C.shape[0]), dtype=bool)
    for d in range(D):
        ud = allu[design.donor_of_unit == d]
        keep = allu[design.donor_of_unit != d]
        tj[d] = mh_theta(Ys, Yu, design.ws, design.wu, keep)
        contrib[d] = (Ys[:, ud].sum(1) + Yu[:, ud].sum(1)) > 0
    return theta, tj, contrib


def jackknife_test(theta, tj, contrib, centre):
    """Delete-one-donor jackknife over the donors with cells in each neighbourhood (rule 24)."""
    Dn = contrib.sum(0).astype(float)
    with np.errstate(invalid="ignore", divide="ignore"):
        pv = Dn[None, :] * theta[None, :] - (Dn[None, :] - 1) * tj
        pv = np.where(contrib, pv, np.nan)
        est = np.nanmean(pv, 0)
        var = np.nanvar(pv, 0, ddof=1)
        se = np.sqrt(var / Dn)
        t = (est - centre) / se
        df = Dn - 1
        p = 2 * stats.t.sf(np.abs(t), df)
        q = stats.t.ppf(0.975, df)
    p = np.where(se > 0, p, np.nan)
    return dict(est=est - centre, se=se, t=t, df=df, p=p, lo=est - centre - q * se, hi=est - centre + q * se,
                n_donors=Dn)


def spatial_fdr(p, w):
    """miloR graphSpatialFDR: weighted BH with weights w (rule 25). NaN p-values stay NaN."""
    out = np.full(len(p), np.nan)
    ok = ~np.isnan(p)
    pp, ww = p[ok], w[ok]
    o = np.argsort(pp, kind="mergesort")
    ps, wsrt = pp[o], ww[o]
    adj = np.sum(wsrt) * ps / np.cumsum(wsrt)
    adj = np.minimum.accumulate(adj[::-1])[::-1]
    res = np.empty_like(adj)
    res[o] = np.minimum(adj, 1)
    out[ok] = res
    return out


def overlap_weights(M):
    """1 / (cells shared with all other neighbourhoods, with multiplicity): miloR 'graph-overlap'."""
    mult = np.asarray(M.sum(0)).ravel().astype(float)
    size = np.asarray(M.sum(1)).ravel().astype(float)
    conn = M.astype(float) @ mult - size
    with np.errstate(divide="ignore"):
        w = 1.0 / conn
    w[~np.isfinite(w)] = 1.0
    return w, conn


def kdist_weights(dist, index_cells, k):
    kd = dist[index_cells, k - 1].astype(float)
    with np.errstate(divide="ignore"):
        w = 1.0 / kd
    w[~np.isfinite(w)] = 1.0
    return w, kd


def run_test(M, design, testable=None, min_donors=5, kdist=None):
    """Counts, estimate, jackknife test, spatial FDR and calls for one set of neighbourhoods and one labelling."""
    C = nhood_counts(M, design.sample_code, 2 * design.n_units)
    theta, tj, contrib = theta_and_jackknife(C, design)
    if testable is None:
        donors_any = contrib.sum(0)
        testable = donors_any >= min_donors
    centre = np.median(theta[testable])
    jt = jackknife_test(theta, tj, contrib, centre)
    p = np.where(testable, jt["p"], np.nan)
    w_ov, conn = overlap_weights(M)
    fdr_ov = spatial_fdr(p, w_ov)
    res = dict(C=C, theta=theta, tj=tj, contrib=contrib, testable=testable, centre=centre, p=p,
               fdr=fdr_ov, conn=conn, **{k: v for k, v in jt.items() if k != "p"})
    if kdist is not None:
        res["fdr_kdist"] = spatial_fdr(p, 1.0 / kdist)
    da = (fdr_ov < 0.1) & testable
    res["depleted"] = da & (res["est"] < 0)
    res["enriched"] = da & (res["est"] > 0)
    res["beyond_margin"] = testable & (res["hi"] < -1)
    return res


def cell_average(M, values, mask):
    """Milo per-cell average: each cell's mean of `values` over the masked neighbourhoods that contain it."""
    Mm = M[np.where(mask)[0]].astype(float)
    s = np.asarray(Mm.T @ values[mask]).ravel()
    n = np.asarray(Mm.sum(0)).ravel()
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(n > 0, s / n, np.nan)


# ---------- group summaries (rule 34) ----------

def group_summary(theta, tj, testable, group):
    """Median theta' over the neighbourhoods in `group`, centre recomputed in each delete-one-donor replicate;
    jackknife over all donors, t on D-1 df. Returns log2 values."""
    D = tj.shape[0]
    if group.sum() == 0:
        return dict(n=0)
    full = np.median(theta[group]) - np.median(theta[testable])
    rep = np.array([np.median(tj[d, group]) - np.median(tj[d, testable]) for d in range(D)])
    pv = D * full - (D - 1) * rep
    est = pv.mean()
    se = np.sqrt(pv.var(ddof=1) / D)
    q = stats.t.ppf(0.975, D - 1)
    return dict(n=int(group.sum()), plain=full, est=est, se=se, lo=est - q * se, hi=est + q * se,
                loo_min=rep.min(), loo_max=rep.max())


def groups_of(M, mask):
    """Connected components of the masked neighbourhoods, joined when they share at least one cell."""
    ids = np.where(mask)[0]
    if len(ids) == 0:
        return ids, np.array([], dtype=int)
    Mm = M[ids].astype(np.int32)
    O = (Mm @ Mm.T) > 0
    _, lab = connected_components(O, directed=False)
    return ids, lab


# ---------- diagnostics (rules 27, 28) ----------

def mixing_within_units(X, unit_code, is_sorted, k=30, n_jobs=1):
    rows = []
    ratio_all = np.full(len(unit_code), np.nan)
    for u in np.unique(unit_code):
        ii = np.where(unit_code == u)[0]
        idx, _ = knn_exact(X[ii], k, n_jobs)
        s = is_sorted[ii]
        other = s[idx] != s[:, None]
        obs = other.mean(1)
        n, ns = len(ii), s.sum()
        exp = np.where(s, (n - ns) / (n - 1), ns / (n - 1))
        r = obs / exp
        ratio_all[ii] = r
        rows.append(dict(unit=int(u), n=n, n_sorted=int(ns), mix=r.mean(), mix_sorted=r[s].mean(),
                         mix_unsorted=r[~s].mean()))
    return rows, ratio_all


def donor_mixing(idx, donor_code, k=30):
    N = len(donor_code)
    same = donor_code[idx[:, :k]] == donor_code[:, None]
    nd = np.bincount(donor_code)
    exp = (nd[donor_code] - 1) / (N - 1)
    r = same.mean(1) / exp
    return np.array([r[donor_code == d].mean() for d in range(len(nd))])
