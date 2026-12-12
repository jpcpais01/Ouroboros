"""craftsman_T018: test run_shot() on a FAKE home (sealed/ = copy of DISCOVERY in /tmp) and a FAKE root. Never touches the real sealed/ or the real log."""
import sys, os, json, shutil, gzip
sys.path.insert(0, "/home/user/Ouroboros/tools"); import pm_holdout as P
import pandas as pd
SP = "/home/user/Ouroboros/council/sessions/20261212-prediction-markets/work/pm_specs_final"
fh = "/tmp/cr18/fakehome"; fr = "/tmp/cr18/fakeroot"; shutil.rmtree("/tmp/cr18", ignore_errors=True)
os.makedirs(fh + "/sealed"); shutil.copy("/home/user/pmdata/discovery/polymarket.csv.gz", fh + "/sealed/polymarket.csv.gz")
spec = json.load(open(SP + "/F1_overpriced-NO-age3.json")); h = P.spec_hash(spec)
sd = fr + "/council/sessions/T"; log = sd + "/holdout_log.jsonl"; os.makedirs(sd)
def attempt(label, fn):
    try: fn(); print(label, "-> RAN")
    except SystemExit as e: print(label, "-> REFUSED:", str(e).replace("\n", " | ")[:200])
    print("   log exists:", os.path.exists(log), "| shots in log:", P.next_shot(log) - 1)
quiet = lambda s: None
attempt("1 session transcript missing", lambda: P.run_shot(spec, "T", h, home=fh, root=fr, printer=quiet))
open(sd + "/transcript.md", "w").write("registration turn\n")
attempt("2 hash not in transcript", lambda: P.run_shot(spec, "T", h, home=fh, root=fr, printer=quiet))
open(sd + "/transcript.md", "a").write(f"F1 hash {h}\n")
attempt("3 typo session NOSUCH", lambda: P.run_shot(spec, "NOSUCH", h, home=fh, root=fr, printer=quiet)); print("   NOSUCH dir created:", os.path.exists(fr + "/council/sessions/NOSUCH"))
attempt("4 wrong hash", lambda: P.run_shot(spec, "T", "deadbeef", home=fh, root=fr, printer=quiet))
# 5 sealed lacks a column (header-only check): copy without t_end
d = pd.read_csv(fh + "/sealed/polymarket.csv.gz", low_memory=False).drop(columns=["t_end"]); d.to_csv(fh + "/sealed/polymarket.csv.gz", index=False)
attempt("5 sealed without t_end", lambda: P.run_shot(spec, "T", h, home=fh, root=fr, printer=quiet))
shutil.copy("/home/user/pmdata/discovery/polymarket.csv.gz", fh + "/sealed/polymarket.csv.gz")
# 6 nulls in neg_risk
d = pd.read_csv(fh + "/sealed/polymarket.csv.gz", low_memory=False); d["neg_risk"] = d["neg_risk"].astype(object); d.loc[d.index[:5], "neg_risk"] = None; d.to_csv(fh + "/sealed/polymarket.csv.gz", index=False)
attempt("6 sealed with null neg_risk", lambda: P.run_shot(spec, "T", h, home=fh, root=fr, printer=quiet))
shutil.copy("/home/user/pmdata/discovery/polymarket.csv.gz", fh + "/sealed/polymarket.csv.gz")
# 7 good shot
ev = []
def pr(s): ev.append(open(log).read().count('"started"'))
res = P.run_shot(spec, "T", h, home=fh, root=fr, printer=pr); print("7 good shot: started logged before first print:", ev[0] == 1, "| keys:", sorted(res))
print("   headline:", {k: res["headline"][k] for k in ("estimate", "p_by_cluster_key", "reject_all_clusters", "reject_end_day_and_end_week")})
print("   exit block gross p by key:", res["exit"]["gross_p_by_cluster_key"], res["exit"]["reject_gross_end_day_and_end_week"])
attempt("8 re-fire same spec", lambda: P.run_shot(spec, "T", h, home=fh, root=fr, printer=quiet))
# 9 different spec with a changed hypothesis is a different hash -> allowed only if registered; unregistered refused
s2 = dict(spec, hypothesis=spec["hypothesis"] + " x")
attempt("9 modified (unregistered) spec", lambda: P.run_shot(s2, "T", P.spec_hash(s2), home=fh, root=fr, printer=quiet))
# 10 leaky spec and realised-end cluster
for fn in os.listdir(SP + "/tests"):
    l = json.load(open(SP + "/tests/" + fn)); attempt("10 " + fn, lambda: P.run_shot(l, "T", P.spec_hash(l), home=fh, root=fr, printer=quiet))
attempt("11 real_end_day cluster", lambda: P.run_shot(dict(spec, cluster="real_end_day"), "T", P.spec_hash(dict(spec, cluster="real_end_day")), home=fh, root=fr, printer=quiet))
# 12 concurrent same-spec fire: only one may start
import threading; open(sd + "/transcript.md", "a").write(f"F2 hash {P.spec_hash(json.load(open(SP + '/F2_overpriced-NO-age3-standalone.json')))}\n")
f2 = json.load(open(SP + "/F2_overpriced-NO-age3-standalone.json")); out = []
def go():
    try: P.run_shot(f2, "T", P.spec_hash(f2), home=fh, root=fr, printer=quiet); out.append("ran")
    except SystemExit: out.append("refused")
ts = [threading.Thread(target=go) for _ in range(3)]; [t.start() for t in ts]; [t.join() for t in ts]
print("12 three concurrent fires of F2:", sorted(out), "| log:", [(r["shot"], r["status"]) for r in map(json.loads, open(log))])
