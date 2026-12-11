"""CRAFTSMAN T036 (stand-behind round): the numbers of the tumbling census as quoted in the write-up (par. 5.7) and in V-174, in one run.
craftsman_T027_tumble_analysis.out was produced over the five pools WITHOUT merging the 12 keys that the pool 'sep' shares with 'liao_ok'
and 'uneq' (it prints 199 orbits / 597 families / 396 + 198 + 1).  The write-up's numbers (187 / 561 / 372 + 186 + 1) are those after merging
entries with the same key.  This script does the merge and prints every count quoted, plus the retest of the near-marginal orbits.
No new integration: it reads craftsman_T027_tumble_<pool>.jsonl and craftsman_T027_marginal_{a,b}.out."""
import numpy as np, sys, os, re, collections
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T027_tumble_analysis as A
pools = ['liao_ok', 'uneq', 'sep', 'sat', 'chor']
orbits, fams, fails = A.digest(pools)
print(f"raw: {len(orbits)} records, {len(fams)} families, {len(fails)} failed records (timeouts): {[k for _, k, _ in fails]}")
seen = set(); O = []
for p, r in orbits:
    if r['key'] not in seen: seen.add(r['key']); O.append((p, r))
seen = set(); F = []
for d in fams:
    if (d['key'], d['axis']) not in seen: seen.add((d['key'], d['axis'])); F.append(d)
dup = [k for k, c in collections.Counter(r['key'] for _, r in orbits).items() if c > 1]
print(f"keys present in two pools: {len(dup)}: {dup}")
print(f"ENTRIES after merging: {len(O)};  FAMILIES (entry x axis): {len(F)}")
def cls(p, r):
    k = r['key']; return k.split(':')[-1].split('_')[0] if (':' in k or k.startswith(('I.', 'II.'))) else p
print("  by class / catalogue:", dict(collections.Counter(cls(p, r) for p, r in O)))
mc = collections.Counter(tuple(r['m']) for _, r in O); print("  by masses:", {str(k): v for k, v in mc.items()})
ll = [r for p, r in O if cls(p, r) not in ('sat', 'chor')]
print(f"  Li-Liao entries {len(ll)}: equal masses {sum(1 for r in ll if r['m'][2] == 1.0)}, m3 != 1: {sum(1 for r in ll if r['m'][2] != 1.0)};  Sofia: sat {sum(1 for p, r in O if cls(p, r) == 'sat')}, chor {sum(1 for p, r in O if cls(p, r) == 'chor')}")
S = set((float('%.7g' % r['Ts']), tuple(r['m'])) for _, r in O); print(f"  distinct by (T* to 7 significant digits, masses): {len(S)}")
print(f"  planar-stable parents: {sum(1 for _, r in O if r['planar_stable'])};  planar-unstable: {sum(1 for _, r in O if not r['planar_stable'])}")
print("  signature of frak B (number of negative principal values):", dict(collections.Counter(sum(1 for b in r['bstar'] if b < 0) for _, r in O)))
print(f"  smallest relative gap of all three principal values (H2): {min((r['H2'], r['key']) for _, r in O)}")
g = []
for _, r in O:
    b = np.array(r['bstar']); ip = b[np.array(r['normal']) < 0.5]; g.append((abs(ip[0]-ip[1])/max(abs(ip)), r['key'], tuple(np.round(ip, 4))))
print(f"  smallest relative gap of the two IN-PLANE principal values: {sorted(g)[:2]}")
print(f"  r_min from {min(r['rmin'] for _, r in O):.1e} to {max(r['rmin'] for _, r in O):.2f};  T from {min(r['T'] for _, r in O):.1f} to {max(r['T'] for _, r in O):.0f};  asymmetry of frak B <= {max(r['asym'] for _, r in O):.1e};  |tau_b| <= {max(max(abs(t) for t in r['taus']) for _, r in O):.1e}")
meas = [d for d in F if d['npts'] > 0]; nom = [d for d in F if d['npts'] == 0]
print(f"FIRST PASS: measured {len(meas)} of {len(F)};  Newton did not converge on {[(d['key'], 'normal' if d['normal'] else 'in-plane', d['role']) for d in nom]}")
print("  role x type of the tumbling pair:", dict(collections.Counter((d['role'], d['typ']) for d in meas)))
print("  position x role x type:", dict(collections.Counter((('planar family' if d['normal'] else 'spatial family'), d['role'], d['typ']) for d in meas)))
mid = [d for d in F if d['role'] == 'middle' and d['normal']]
print(f"  the normal is the middle axis on {len(mid)} entries ({sum(1 for d in mid if d['m'][2] != 1.0)} of them with m3 != 1): {[d['key'] for d in mid]}")
print("  by planar stability of the parent:", dict(collections.Counter((('parent stable' if d['planar_stable'] else 'parent unstable'), d['role'], d['typ']) for d in meas)))
for d in meas:
    if not d['match']: print(f"  MISMATCH at the first-pass angle: {d['key']} axis {d['axis']} ({d['role']}): type {d['typ']} at theta = {d['theta']:.2e}; dist(P_red, 1) = {d['dist1']:.1e}")
marg = sorted(set(d['key'] for d in F if d['dist1'] <= 1e-2)); nm = [d for d in meas if d['dist1'] > 1e-2]
print(f"  entries with a multiplier of P_red within 1e-2 of 1: {marg};  families away from them: {len(nm)}")
for name, lab in (('eK', 's/theta^2 against K_i'), ('eb', 'theta/L* against b_i*'), ('eT', '4(T*-T0*)/L*^2 against b_i*')):
    e = np.array([abs(d[name]) for d in nm]); print(f"    {lab:30s}: median rel. error {np.median(e):.1e};  within 1%: {(e < .01).sum()},  within 5%: {(e < .05).sum()}  of {len(e)};  worst {e.max():.2f}")
print("RETEST of the near-marginal entries at smaller angles (craftsman_T027_marginal_{a,b}.out):")
tot = wild = 0
for fn in ('craftsman_T027_marginal_a.out', 'craftsman_T027_marginal_b.out'):
    key = None
    for line in open(os.path.join(here, fn)):
        if not line.startswith(' '): key = line.split(':')[0] if not line.startswith('U') else ':'.join(line.split(':')[:2]); continue
        m = re.search(r'axis (\d) b\*=\s*([-+0-9.e]+) (\w+)\s+K_pred=([-+0-9.e]+) \|(.*)', line)
        if not m: continue
        Kp = float(m.group(4)); vals = re.findall(r'th=([0-9.e+-]+): K=([-+0-9.e]+) ([EHC])', m.group(5)); want = 'H' if m.group(3) == 'middle' else 'E'
        for th, K, typ in vals:
            tot += 1
            if abs(float(K)/Kp-1) > 0.5 or typ != want: wild += 1; print(f"    wild value: {key} axis {m.group(1)} ({m.group(3)}), theta = {th}: K = {K} type {typ}  (predicted {Kp}, type {want})")
        last = vals[-1]; 
        if 'thscale 2e-05' in line or ('thscale 2e-04' in line and key.startswith('U5')): print(f"    {key} axis {m.group(1)} ({m.group(3)}): smallest angle theta = {last[0]}: K = {last[1]} type {last[2]}  (predicted {Kp})")
print(f"  retest values: {tot};  wild (off by more than 50% or wrong type): {wild}")
