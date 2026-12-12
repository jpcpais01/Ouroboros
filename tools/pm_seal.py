#!/usr/bin/env python3
"""pm_seal: outcome-free freezing step applied to the SEALED Polymarket file after pm_build (Skeptic T017 freeze list).
 1. right-censoring guard: keep only markets with end_sched before 2026-11-01;
 2. purge events that straddle the cutoff (an event id also present in discovery);
 3. structural audit (no y): counts, end-day span, columns, nulls. Prints the audit; never prints or uses y.
Writes sealed/polymarket.csv.gz in place and sealed/audit.json. Run once."""
import json, os, pandas as pd
H = os.environ.get("PM_HOME", "/home/user/pmdata")
d = pd.read_csv(f"{H}/discovery/polymarket.csv.gz", low_memory=False)
s = pd.read_csv(f"{H}/sealed/polymarket.csv.gz", low_memory=False)
n0 = len(s); lim = pd.Timestamp("2026-11-01", tz="UTC").timestamp()
s = s[s["end_sched"].notna() & (s["end_sched"] < lim)]; n1 = len(s)
ev = set(d["event"].dropna().astype(str)); strad = s["event"].astype(str).isin(ev) & s["event"].notna()
s = s[~strad]; n2 = len(s)
ed = (s["end_sched"] // 86400)
a = {"n_raw": n0, "after_censor_guard": n1, "after_straddle_purge": n2, "end_days": int(ed.nunique()),
     "first_end": str(pd.Timestamp(s["end_sched"].min(), unit="s")), "last_end": str(pd.Timestamp(s["end_sched"].max(), unit="s")),
     "null_counts": {c: int(s[c].isna().sum()) for c in ("p_a3", "p_a7", "end_sched", "event", "neg_risk") if c in s},
     "n_p_a3_in_band": int(((s["p_a3"] >= .35) & (s["p_a3"] < .95)).sum()), "fees_enabled_share": float(s["fees_enabled"].astype(bool).mean()),
     "negrisk_share": float(s["neg_risk"].astype(bool).mean())}
s.to_csv(f"{H}/sealed/polymarket.csv.gz", index=False); json.dump(a, open(f"{H}/sealed/audit.json", "w"), indent=1); print(json.dumps(a, indent=1))
