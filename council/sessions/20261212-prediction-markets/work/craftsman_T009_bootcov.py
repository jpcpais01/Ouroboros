"""Coverage of the cluster-percentile bootstrap used by pm_holdout under the efficient null (y~Bernoulli(p)), tail rules where the Architect/Skeptic fear undercoverage."""
import sys, numpy as np, pandas as pd, importlib.util
spec = importlib.util.spec_from_file_location("pmh", "/home/user/Ouroboros/tools/pm_holdout.py"); pmh = importlib.util.module_from_spec(spec); spec.loader.exec_module(pmh)
from craftsman_T009_common import *
P = load("polymarket"); rng = np.random.default_rng(5)
for nm, col, lo, hi, side in [("NO p_s7 (.01,.05)", "p_s7", .011, .05, "no"), ("YES p_s7 (.02,.05) longshot", "p_s7", .02, .05, "yes"), ("YES p_s14 [.95,.98)", "p_s14", .95, .98, "yes"), ("YES p_s30 [.02,.10)", "p_s30", .02, .10, "yes")]:
    D = P[(P[col] >= lo) & (P[col] < hi)].copy(); inv, u = pd.factorize(D.event.astype(str)); G = len(u); spec_ = dict(price_col=col, side=side, half_spread=0.0)
    rej = 0; B = 300
    for _ in range(B):
        D["y"] = (rng.random(len(D)) < D[col].values).astype(int); T = pmh.trade_table(D, spec_); uu = pmh.stake_units(T, "dollar")
        est, l, h = pmh.boot(uu * T["gross"].values, uu * T["cap"].values, inv, G, B=400, seed=int(rng.integers(1e9)))
        rej += (l > 0) or (h < 0)
    print("%-30s n=%5d G=%5d  nominal 5%% two-sided; empirical rejection rate under the null = %.3f (%d sims)" % (nm, len(D), G, rej / B, B))
    log_row(family="tool", id="T.bootcov." + nm, desc="rejection rate of pm_holdout cluster bootstrap under null", n=len(D), n_clusters=G, estimate=rej / B)
