"""craftsman_T016_k6_common: discovery loader + end-day cluster-robust OLS. DISCOVERY ONLY."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, "/home/user/Ouroboros/tools"); import pm_holdout as P
def load():
    d = P.derived(pd.read_csv("/home/user/pmdata/discovery/polymarket.csv.gz", low_memory=False)); d["cls"] = d.question.map(P.classify)
    d["nsib"] = d.groupby("event")["id"].transform("size"); return d
def ols(X, y, cl, names):
    """OLS with cluster-robust (CR1) se; cl = cluster codes"""
    X = np.column_stack([np.ones(len(y))] + [np.asarray(x, float) for x in X]); y = np.asarray(y, float)
    b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b; G = cl.max() + 1; k = X.shape[1]
    XtXi = np.linalg.inv(X.T @ X); meat = np.zeros((k, k)); sc = np.zeros((G, k)); np.add.at(sc, cl, X * e[:, None]); meat = sc.T @ sc
    V = XtXi @ meat @ XtXi * (G / (G - 1)) * ((len(y) - 1) / max(len(y) - k, 1)); se = np.sqrt(np.diag(V))
    return {n: (float(b[i]), float(se[i]), float(b[i] / se[i])) for i, n in enumerate(["const"] + names)}
def fmt(r): return "  ".join(f"{k}={v[0]:+.4f}({v[1]:.4f}, t={v[2]:+.1f})" for k, v in r.items())
def codes(s): return pd.factorize(s.astype(str))[0]
