# CRAFTSMAN T028 (a): test conjecture E8 (Intuitionist T021): stutter-free equal-mass L=0 orbits satisfy
#   T*/n_s <= T*_8/6 = 1.539614, equality only for the eight;  and the floor  min T*/n_s.
# Uses: data/euler6333_PR.csv? no -> raw syzygy strings of Hristov-Hristova (/tmp/sofia/e_*), and my T018
# integrations (n_raw = realized syzygies incl. stutters, n_s = reduced) of Li-Liao 695, Sofia satellites 821,
# Sofia choreographies 462 (data/craftsman_T018_choreo_*.json), with T* from the catalogues.
# usage: python3 craftsman_T028_E8.py [/tmp/sofia]
import sys, json, csv, numpy as np
W = __file__.rsplit('/', 1)[0]; D = sys.argv[1] if len(sys.argv) > 1 else '/tmp/sofia'
R8 = 9.2376812507245496961702104423909/6
print(f"eight: T*_8/6 = {R8:.7f}   pi/4 = {np.pi/4:.6f}")
def summary(name, rows):   # rows: (T*, n_raw, n_s, label)
    rows = [r for r in rows if r[2] > 0]
    sf = [r for r in rows if r[1] == r[2]]
    st = [r for r in rows if r[1] != r[2]]
    print(f"\n== {name}: {len(rows)} orbits, stutter-free {len(sf)}, with stutters {len(st)}")
    for tag, S, idx in (("stutter-free, T*/n_s", sf, 2), ("stutter orbits, T*/n_s(reduced)", st, 2), ("stutter orbits, T*/n_raw(realized)", st, 1), ("ALL, T*/n_raw(realized)", rows, 1)):
        if not S: continue
        q = np.array([r[0]/r[idx] for r in S]); o = np.argsort(q)
        exc = [S[i] for i in range(len(S)) if q[i] > R8*(1+1e-6)]
        print(f"  {tag:36s} N={len(S):5d} max={q.max():.6f} min={q.min():.6f} median={np.median(q):.4f}  #(> eight)={len(exc)}")
        for i in o[::-1][:3]: print(f"      top: T*={S[i][0]:9.4f} n_raw={S[i][1]:4d} n_s={S[i][2]:4d} ratio={q[i]:.6f}  {S[i][3]}")
        for i in o[:2]: print(f"      bottom: T*={S[i][0]:9.4f} n_raw={S[i][1]:4d} n_s={S[i][2]:4d} ratio={q[i]:.6f}  {S[i][3]}")
    return rows
# --- Euler set (raw strings, distinct orbits by T*)
nums = [l.split() for l in open(D + '/e_100_12431.txt') if l.strip()]
syz = [l.split() for l in open(D + '/e_syz_12431.txt') if l.strip()]
def red(seq):
    s = list(seq); ch = True
    while ch and len(s) > 1:
        ch = False
        for i in range(len(s)):
            if s[i] == s[(i+1) % len(s)]:
                j = (i+1) % len(s); s = [x for k, x in enumerate(s) if k not in (i, j)]; ch = True; break
    return s
eu = {}; bad = 0
for (vx, vy, T, Ts), (st, cnt) in zip(nums, syz):
    raw = list(st)
    if not (raw[0] == raw[-1] and len(raw)-1 == int(cnt)): bad += 1; continue
    raw = raw[:-1]; key = round(float(Ts), 7)
    if key in eu: continue
    eu[key] = (float(Ts), len(raw), len(red(raw)), st[:40])
print("Euler set: unparsable", bad)
E = summary("Hristov-Hristova Euler set (distinct T*)", list(eu.values()))
# --- my integrations
def load(fn, cat, keyf):
    J = json.load(open(f"{W}/data/{fn}")); out = []
    for j, c in zip(J, cat):
        if j['fix_err'] > 1e-5: continue
        out.append((c[0], j['n_raw'], j['n_s'], j['key']))
    return out
lia = list(csv.DictReader(open(f"{W}/data/liao2017_equal_mass.csv")))
summary("Li-Liao 2017 (my T018 integration, half period + reversor)", load('craftsman_T018_choreo_liao.json', [(float(r['Tstar']),) for r in lia], None))
for nm, fn, cf in (("Sofia figure-eight satellites 821", 'craftsman_T018_choreo_sat.json', 'sofia_sat821.csv'), ("Sofia choreographies 462", 'craftsman_T018_choreo_chor.json', 'sofia_chor462.csv')):
    C = list(csv.DictReader(open(f"{W}/data/{cf}")))
    summary(nm, load(fn, [(float(r['Tstar']),) for r in C], None))
    # satellites: T* <= k T*_8 ?
    if 'sat' in cf:
        ks = np.array([int(r['k']) for r in C]); Ts = np.array([float(r['Tstar']) for r in C])
        print(f"  satellites: T*/(k T*_8): max {np.max(Ts/(ks*6*R8)):.6f}, min {np.min(Ts/(ks*6*R8)):.6f}; #>1: {np.sum(Ts > ks*6*R8*(1+1e-7))}")
# --- the gap: largest T*/n_s among stutter-free orbits whose class is NOT a power of the eight class
def eightpow(s):
    n = len(s)
    return n % 6 == 0 and n > 0 and all(s[i] != s[(i+1) % n] and s[(i+2) % n] != s[i] for i in range(n))  # all passes
full = {}
for (vx, vy, T, Ts), (st, cnt) in zip(nums, syz):
    raw = [int(c) for c in st[:-1]]; n = len(raw)
    if any(raw[i] == raw[(i+1) % n] for i in range(n)): continue
    full.setdefault(round(float(Ts), 7), (float(Ts), raw))
non8 = sorted(((Ts/len(s), Ts, len(s)) for Ts, s in full.values() if not eightpow(s)), reverse=True)
yes8 = [(Ts/len(s), Ts, len(s)) for Ts, s in full.values() if eightpow(s)]
print(f"\nEuler set, stutter-free: eight-power classes {len(yes8)} orbits, T*/n_s in [{min(yes8)[0]:.6f}, {max(yes8)[0]:.7f}]")
print(f"   best NON-eight-power class: T*/n_s = {non8[0][0]:.6f} (T*={non8[0][1]:.3f}, n_s={non8[0][2]}), i.e. {non8[0][0]/R8-1:+.2e} relative to the eight")
# --- brake orbits (empty reduced word) of the Euler set, realized count
br = [(r[0]/r[1], r[0], r[1]) for r in eu.values() if r[2] == 0]
print(f"\nEuler-set brake orbits (reduced word empty): {len(br)}; T*/n_raw max {max(br)[0]:.5f} min {min(br)[0]:.5f}")
