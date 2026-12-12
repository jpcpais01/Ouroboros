"""craftsman_T016: test run_shot() on a FAKE home (sealed/ = a copy of DISCOVERY in /tmp) and a fake root; never touches the real sealed/ or the real log."""
import sys, os, json, shutil, io
sys.path.insert(0, "/home/user/Ouroboros/tools"); import pm_holdout as P
fh = "/tmp/cr/fakehome"; fr = "/tmp/cr/fakeroot"; shutil.rmtree(fh, ignore_errors=True); shutil.rmtree(fr, ignore_errors=True)
os.makedirs(fh + "/sealed"); shutil.copy("/home/user/pmdata/discovery/polymarket.csv.gz", fh + "/sealed/polymarket.csv.gz")
spec = json.load(open("/tmp/cr/k6.json")); h = P.spec_hash(spec); log = fr + "/council/sessions/T/holdout_log.jsonl"
events = []
def printer(s): events.append(("print", os.path.exists(log) and open(log).read().count('"started"'), os.path.exists(log) and open(log).read().count('"result"'))); 
# 1 refused leaky spec: no shot spent
leak = json.load(open("/tmp/cr/leak1.json"))
try: P.run_shot(leak, "T", P.spec_hash(leak), home=fh, root=fr, printer=printer)
except SystemExit as e: print("leaky spec:", str(e).splitlines()[0], "| log exists:", os.path.exists(log))
# 2 wrong hash: no shot spent
try: P.run_shot(spec, "T", "deadbeef", home=fh, root=fr, printer=printer)
except SystemExit as e: print("wrong hash:", str(e)[:70], "| log exists:", os.path.exists(log))
# 3 realised-end cluster refused
s2 = dict(spec, cluster="real_end_day")
try: P.run_shot(s2, "T", P.spec_hash(s2), home=fh, root=fr, printer=printer)
except SystemExit as e: print("real_end_day cluster:", str(e).splitlines()[1][:80])
# 4 good run: log started BEFORE first print, result logged BEFORE print
buf = io.StringIO(); res = P.run_shot(spec, "T", h, home=fh, root=fr, printer=printer)
print("print events (started_count, result_count at print time):", events)
print("keys of the printed report:", sorted(res.keys()))
print("any baseline/matched-null keys in run output:", [k for k in res if "baseline" in k or "matched" in k])
print("log records:", [(r["shot"], r["status"]) for r in map(json.loads, open(log))])
# 5 crash after start still spends the shot
orig = P.report
P.report = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("boom"))
try: P.run_shot(spec, "T", h, home=fh, root=fr, printer=printer)
except RuntimeError: pass
P.report = orig
print("after crash:", [(r["shot"], r["status"]) for r in map(json.loads, open(log))], "next shot =", P.next_shot(log))
