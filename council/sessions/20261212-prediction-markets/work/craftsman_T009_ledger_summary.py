import pandas as pd, numpy as np
from scipy import stats
L = pd.read_csv("craftsman_T009_ledger.csv")
print("TOTAL ledger rows:", len(L)); print(L.groupby("family").size().to_string())
# hypothesis-type tests: rows with a pvalue or z
def z_of(r):
    if pd.notna(r.pvalue): return r.pvalue
    if pd.notna(r.stat) and r.family in ("surface.cell",): return 2 * stats.norm.sf(abs(r.stat))
    return np.nan
T = L[L.family.isin(["surface.cell", "surface.slope", "lead", "era", "category", "negrisk", "manifold", "audit"]) & L.pvalue.notna()].copy()
print("\nrows with a p-value:", len(T)); 
for fam, g in T.groupby("family"): print("  %-14s %4d tests, %3d with p<0.05, %3d with p<0.05/%d (Bonferroni within family)" % (fam, len(g), (g.pvalue < .05).sum(), (g.pvalue < .05 / len(g)).sum(), len(g)))
c = T[T.family == "surface.cell"]; p = c.pvalue.sort_values().values; m = len(p); bh = (p <= 0.05 * (np.arange(1, m + 1)) / m); print("\nheatmap cells (both clocks, both weightings = %d tests): BH(5%%) rejects %d; Bonferroni (p<%.2e) rejects %d" % (m, bh.sum() if bh.any() and False else (np.max(np.where(bh)[0]) + 1 if bh.any() else 0), 0.05 / m, (p < .05 / m).sum()))
print("\nsmallest 12 p-values among heatmap cells:"); print(c.sort_values("pvalue").head(12)[["id", "n", "estimate", "stat", "pvalue"]].to_string())
