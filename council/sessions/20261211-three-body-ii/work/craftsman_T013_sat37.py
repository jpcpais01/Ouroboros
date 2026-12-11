"""CRAFTSMAN T013: what is the k = 37 satellite that sits above the eight's line (Sofia sat N = 607/608, T*/37/T8 - 1 = +1.35e-7)?
Test: is it a satellite of Moore's eight or of the D-023 orbit (the second branch of the eight's mass family at m3 = 1)?
(1) resonance arithmetic: b of the 37-fold cover of each; (2) geometry: Hausdorff-type distance in shape space."""
import numpy as np, json, os, sys, csv, itertools
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T012_lib as L2
D = os.path.join(here, '../../20261210-three-body/work/data/')
rows = {int(r['N']): r for r in csv.DictReader(open(D+'sofia_sat821.csv'))}
cen = {json.loads(l)['N']: json.loads(l) for l in open(os.path.join(here, 'craftsman_T013_census_sat.jsonl'))}
m = np.ones(3); T8s = 9.2376812507245497
for N in (1, 2, 607, 608):
    r = rows[N]; o = cen[N]
    print(f"N={N} k={r['k']} flag={r['stable']} T*/(k T8)-1 = {float(r['Tstar'])/int(r['k'])/T8s-1:+.4e}  a = {o['a'][0]:.8f}  b = {o['b'][0]:.8f} (b-2 = {o['b'][0]-2:+.3e})  type {o['type']}  closure {o['clo']:.1e}  vx,vy = {float(r['vx']):.12f}, {float(r['vy']):.12f}")
def cover(a, k):
    a = complex(a)
    lam = (a + np.sqrt(a*a-4))/2
    return (lam**k + lam**-k).real
for nm, N in (("Moore's eight", 1), ("D-023", 2)):
    o = cen[N]; a, b = o['a'][0], o['b'][0]
    nu2 = np.arccos(b/2)/(2*np.pi)
    print(f"{nm}: nu2 = {nu2:.8f}, 37 nu2 = {37*nu2:.5f} (11/37 = {11/37:.8f}); 37-fold cover: a_37 = {cover(a, 37):.4f}, b_37 = {cover(b, 37):.6f}")
# geometry in shape space: s = (r12, r13, r23)/sqrt(sum r^2); compare with all 6 relabellings
def shape_curve(N, n):
    r = rows[N]; x = L2.suvakov_ic(float(r['vx']), float(r['vy'])); T = float(r['T']); out = []
    for i in range(n):
        q = x[:6].reshape(3, 2); d = np.array([np.linalg.norm(q[0]-q[1]), np.linalg.norm(q[0]-q[2]), np.linalg.norm(q[1]-q[2])])
        out.append(d/np.linalg.norm(d)); x = L2.flow(x, m, T/n, 0.01)
    return np.array(out)
perms = [list(p) for p in itertools.permutations(range(3))]
ref = {N: shape_curve(N, 4000) for N in (1, 2)}
for N in (607, 608):
    S = shape_curve(N, 37*400)
    for R in (1, 2):
        C = np.vstack([ref[R][:, p] for p in perms])
        dmin = np.array([np.sqrt(((C-s)**2).sum(1)).min() for s in S[::7]])
        print(f"sat N={N}: distance in shape space to the {'eight' if R == 1 else 'D-023'} loop (all relabellings): max {dmin.max():.4f}, rms {np.sqrt((dmin**2).mean()):.4f}")
d12 = np.array([np.sqrt(((np.vstack([ref[1][:, p] for p in perms])-s)**2).sum(1)).min() for s in ref[2][::5]]); print(f"(for scale: D-023 loop to the eight loop: max {d12.max():.4f}, rms {np.sqrt((d12**2).mean()):.4f})")
