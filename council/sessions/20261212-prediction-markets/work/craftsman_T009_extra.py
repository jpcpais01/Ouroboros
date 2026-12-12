"""craftsman_T009_extra: is the age-1/age-3 mid/high-price overpricing (p_a1, p_a3 cells) a build-filter artefact? Restrict to scheduled life >= 14d, and compare with
scheduled-end clock at the same markets."""
import numpy as np, pandas as pd
from craftsman_T009_common import *
P = load("polymarket"); P["cl"] = clusters(P)
for lab, D in (("all", P), ("sched life>=14d", P[P.life_sched_days >= 14]), ("sched life 3-14d", P[(P.life_sched_days >= 3) & (P.life_sched_days < 14)]), ("sched life <3d", P[P.life_sched_days < 3])):
    for col in ("p_a1", "p_a3", "p_a7"):
        g = D[D[col].notna() & (D[col] >= .35) & (D[col] < .95)]
        if len(g) > 30:
            m, s = cell_stats(g.y.values, g[col].values, pd.factorize(g.cl)[0]); z, _ = cell_z0(g.y.values, g[col].values, pd.factorize(g.cl)[0])
            print("%-18s %-5s p in [.35,.95): n=%5d mean p=%.3f freq y=%.3f gap=%+.3f (se %.3f, z0 %.1f)" % (lab, col, len(g), g[col].mean(), g.y.mean(), m, s, z))
            log_row(family="artefact", id=f"X1.{lab}.{col}", desc="age-clock mid/high gap by scheduled-life stratum", n=len(g), estimate=m, se=s, stat=z)
# fraction of markets with scheduled life < 3d among all, and realised life <3d
print("share scheduled life<3d: %.3f; realised life<=3d: %.3f; realised life < sched life - 1d: %.3f" % ((P.life_sched_days < 3).mean(), (P.life_days <= 3).mean(), (P.life_days < P.life_sched_days - 1).mean()))
