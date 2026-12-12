"""craftsman_T009_common: loaders, cluster-robust logistic calibration, ledger.  DISCOVERY DATA ONLY (never sealed/raw)."""
import os, numpy as np, pandas as pd, csv, time
HOME = os.environ.get("PM_HOME", "/home/user/pmdata")
WORK = os.path.dirname(os.path.abspath(__file__))
LEDGER = WORK + "/craftsman_T009_ledger.csv"
EPS = 0.005
def load(venue):
    assert venue in ("polymarket", "manifold")
    return pd.read_csv(f"{HOME}/discovery/{venue}.csv.gz", low_memory=False)   # path is discovery/ by construction
def logit(p): p = np.clip(np.asarray(p, float), EPS, 1 - EPS); return np.log(p / (1 - p))
def expit(x): return 1 / (1 + np.exp(-x))
def clusters(df, key="event"):
    c = df[key] if key in df else df["id"]
    return pd.factorize(c.fillna(df["id"]).astype(str))[0]
def log_row(**kw):
    new = not os.path.exists(LEDGER)
    with open(LEDGER, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["family", "id", "desc", "n", "n_clusters", "estimate", "se", "lo95", "hi95", "stat", "pvalue", "note"], extrasaction="ignore")
        if new: w.writeheader()
        w.writerow(kw)
def reset_ledger():
    if os.path.exists(LEDGER): os.remove(LEDGER)
def cluster_sandwich(X, resid, w, cl, bread_inv):
    G = cl.max() + 1; S = np.zeros((G, X.shape[1])); np.add.at(S, cl, X * (w * resid)[:, None])
    meat = S.T @ S * (G / max(G - 1, 1)); return bread_inv @ meat @ bread_inv
def logit_calib(y, p, cl, w=None, quad=False, iters=30):
    """logistic calibration  P(y=1)=expit(a + b*logit p [+ c*(logit p)^2]); weighted MLE; cluster-robust (sandwich) covariance.
    returns dict a,b,(c), se, cov, wald chi2 for (a=0,b=1) and p-value. Fisher-scoring."""
    from scipy import stats
    y = np.asarray(y, float); z = logit(p); w = np.ones(len(y)) if w is None else np.asarray(w, float)
    X = np.column_stack([np.ones(len(z)), z] + ([z ** 2] if quad else []))
    beta = np.zeros(X.shape[1]); beta[1] = 1.0
    for _ in range(iters):
        mu = expit(X @ beta); W = w * mu * (1 - mu) + 1e-12
        H = X.T @ (X * W[:, None]); g = X.T @ (w * (y - mu))
        try: step = np.linalg.solve(H, g)
        except np.linalg.LinAlgError: break
        beta = beta + step
        if np.max(abs(step)) < 1e-9: break
    mu = expit(X @ beta); W = w * mu * (1 - mu) + 1e-12; H = X.T @ (X * W[:, None]); Hi = np.linalg.inv(H)
    cov = cluster_sandwich(X, y - mu, w, cl, Hi); se = np.sqrt(np.diag(cov))
    d = beta[:2] - np.array([0, 1.0]); c2 = cov[:2, :2]
    chi2 = float(d @ np.linalg.solve(c2, d)) if not quad else np.nan
    return dict(a=beta[0], b=beta[1], c=(beta[2] if quad else np.nan), se_a=se[0], se_b=se[1], se_c=(se[2] if quad else np.nan),
                chi2=chi2, p_wald=float(stats.chi2.sf(chi2, 2)) if chi2 == chi2 else np.nan, cov=cov, n=len(y), G=int(cl.max() + 1))
def cell_stats(y, p, cl, w=None):
    """mean gap y-p over a set, with cluster-robust SE; w optional weights (event weights)"""
    g = np.asarray(y, float) - np.asarray(p, float); w = np.ones(len(g)) if w is None else np.asarray(w, float)
    n = w.sum(); m = (w * g).sum() / n
    G = cl.max() + 1; S = np.bincount(cl, w * (g - m), G)
    se = np.sqrt((G_eff := max(len(np.unique(cl)), 2)) / (G_eff - 1) * (S ** 2).sum()) / n
    return m, se
def event_weights(cl):
    cnt = np.bincount(cl); return 1.0 / cnt[cl]

def cell_z0(y, p, cl, w=None):
    """z for H0: E[y-p]=0 using the NULL variance, valid even when the cell has freq y = 0 or 1 (where the recentred SE collapses).
    Var(sum_c) is bounded by (sum_{i in c} w_i sqrt(p_i(1-p_i)))^2 whatever the dependence inside a cluster (Cauchy-Schwarz); clusters independent.
    Conservative inside clusters, exact for singleton clusters."""
    y = np.asarray(y, float); p = np.asarray(p, float); g = y - p; w = np.ones(len(g)) if w is None else np.asarray(w, float)
    G = int(cl.max() + 1); sd = np.sqrt(np.clip(p * (1 - p), 0, None)); S = np.bincount(cl, w * sd, G)
    se0 = np.sqrt((S ** 2).sum()) / w.sum(); m = (w * g).sum() / w.sum()
    return (m / se0 if se0 > 0 else np.nan), se0
def boot_ratio(num, den, cl, B=1000, seed=1):
    """cluster bootstrap CI of sum(num)/sum(den)"""
    G = int(cl.max() + 1); N = np.bincount(cl, num, G); D = np.bincount(cl, den, G); rng = np.random.default_rng(seed)
    k = rng.integers(0, G, (B, G)); r = N[k].sum(1) / np.maximum(D[k].sum(1), 1e-12)
    return N.sum() / D.sum(), np.percentile(r, 2.5), np.percentile(r, 97.5)
