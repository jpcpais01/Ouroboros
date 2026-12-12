"""craftsman_T016: unit tests of the look-ahead gate (no data opened) and of the cluster gate."""
import sys, json; sys.path.insert(0, "/home/user/Ouroboros/tools")
import pm_holdout as P
base = dict(name="t", hypothesis="h", venue="polymarket", side="no", cluster="end_day", alpha=0.05)
def g(pc, q, **kw): s = dict(base, price_col=pc, query=q, **kw); return P.check_schema(s) + P.gate(s) + P.cluster_gate(s, False)
cases = [  # (price_col, query, extra, must_refuse)
 ("p_s7", "p_s7 < .5 and p_s1 < .05", {}, True), ("p_s7", "p_s3 < .5", {}, True), ("p_s7", "p_s14 < .5 and p_s30 > .1", {}, False),
 ("p_s7", "p_s7 < .5 and y == 0", {}, True), ("p_s7", "`t_end` > 1.7e9", {}, True), ("p_s7", "t_end/86400 > 3", {}, True), ("p_s7", "volume > 1e5", {}, True),
 ("p_s7", "life_days > 14", {}, True), ("p_s7", "life_sched_days > 14", {}, False), ("p_s7", "p_d3 < .5", {}, True), ("p_s7", "p_f25 < .5", {}, True),
 ("p_s7", "p_last < .5", {}, True), ("p_s7", "early_close == False", {}, True), ("p_s7", "n_obs > 5", {}, True), ("p_s7", "p_a30 < .5", {}, True),
 ("p_s7", "p_a1 < .5", {}, True), ("p_s7", "p_first < .5", {}, False), ("p_a7", "p_a3 < .5 and p_a1 > .1", {}, False), ("p_a7", "p_a14 < .5", {}, True),
 ("p_a7", "p_s30 < .5", {}, True), ("p_a3", "question.str.contains('Bitcoin') and neg_risk == False", {}, False), ("p_a3", "@x > 1", {}, True),
 ("p_a3", "index > 1", {}, True), ("p_a3", "__import__('os')", {}, True), ("p_a3", "question.str.contains('written by')", {}, False),
 ("p_s7", "p_s7 < .1", {"exit": "p_s3"}, False), ("p_s7", "p_s7 < .1", {"exit": "p_s14"}, True), ("p_a3", "p_a3<.9", {"exit": "p_a7"}, False),
 ("p_a3", "p_a3<.9", {"exit": "p_a1"}, True), ("p_a3", "p_a3<.9", {"exit": "p_s7"}, True), ("p_a3", "p_a3<.9", {"exit": "p_d7"}, True), ("p_y", "", {}, True),
 ("p_a3", "p_a3<.9", {"cluster": "real_end_day"}, True), ("p_a3", "p_a3<.9", {"cluster": "evnt"}, True), ("p_a3", "p_a3<.9", {"cluster": "end_day"}, False),
 ("p_a3", "p_a3<.9", {"typo_key": 1}, True), ("p_s7", "p_s7 < .1 or p_s1 < .1", {}, True), ("p_s7", "p_s7.between(.1,.5)", {}, False)]
bad = 0
for pc, q, kw, must in cases:
    r = g(pc, q, **kw); ok = bool(r) == must; bad += (not ok)
    print(("ok  " if ok else "FAIL"), "REFUSED" if r else "clean  ", pc, "|", q, "|", kw, "|", r[:1])
print("failures:", bad); sys.exit(bad)
