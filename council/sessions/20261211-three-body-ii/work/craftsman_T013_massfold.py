"""CRAFTSMAN T013: Floquet multipliers along the isosceles eight family in m3 (m1 = m2 = 1, theta = 0, L = 0):
the fold at m3 = 1 + 4.03e-5 (SKEPTIC T011), the loss of stability on the other side, and the branch born there."""
import numpy as np, json, os, sys
from scipy.optimize import brentq
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T013_cont as C
up = json.load(open(os.path.join(here, 'craftsman_T013_massfam_up.json'))); dn = json.load(open(os.path.join(here, 'craftsman_T013_massfam_down.json')))
E0 = up[0]['E']; fixed = dict(m=np.ones(3), theta=0.0)
def Yof(r): return np.concatenate([r['x'], [r['T'], r['m3']]])
print(f"up branch: {len(up)} orbits, max residual {max(r['res'] for r in up):.1e}, max |L| {max(abs(r['Ls']) for r in up):.1e}; down branch: {len(dn)} orbits, max residual {max(r['res'] for r in dn):.1e}")
# ---- fold: maximum of m3 along the up branch; a-2 there
m = np.array([r['m3'] for r in up]); a = np.array([r['a'][0] for r in up]); b = np.array([r['b'][0] for r in up]); Ts = np.array([r['Ts'] for r in up])
j = int(np.argmax(m)); s = np.arange(len(up), dtype=float)
from scipy.interpolate import CubicSpline
k = slice(max(0, j-8), j+9)
spm = CubicSpline(s[k], m[k]); spa = CubicSpline(s[k], a[k]); spT = CubicSpline(s[k], Ts[k])
sf = brentq(lambda u: spm(u, 1), s[j-2], s[j+2]); sa = brentq(lambda u: spa(u)-2, s[j-6], s[j+6])
print(f"FOLD: max m3 = 1 + {spm(sf)-1:.6e} at arclength index {sf:.4f}; T* = {spT(sf):.9f}; a there = 2 {spa(sf)-2:+.2e}")
print(f"      a = 2 at index {sa:.4f}, where m3 = 1 + {spm(sa)-1:.6e}  (m3 difference from the fold: {spm(sa)-spm(sf):.1e})")
print("      near the fold: (m3-1, a-2, b):", [(f"{m[i]-1:.4e}", f"{a[i]-2:+.3e}", f"{b[i]:.5f}") for i in range(j-4, j+5, 2)])
# (a-2) is linear in arclength across the fold => (2-a) ~ sqrt(m_f - m3):
i1 = j-12; print(f"      (2-a)^2/(m_f-m3) on Moore's side: {[round((2-a[i])**2/(m[j]-m[i]),4) for i in range(2, j-4, 6)]}")
print(f"      (a-2)^2/(m_f-m3) on the other side: {[round((a[i]-2)**2/(m[j]-m[i]),4) for i in range(j+5, j+40, 6)]}")
# the second orbit at m3 = 1 (D-023)
i = np.where((m[j:-1]-1)*(m[j+1:]-1) < 0)[0][0]+j
def at_m(m3, r0, h=0.01):
    Y = Yof(r0); Y[13] = m3
    Y, nrm, aux, J, ok = C.correct(Y, 'm3', fixed, E0, h); assert ok, nrm
    return C.record(Y, 'm3', fixed, aux, nrm), Y, J
d23, Yd, Jd = at_m(1.0, up[i])
print(f"second orbit at m3 = 1 (D-023): T* = {d23['Ts']:.12f}, a = {d23['a'][0]:.8f} (lambda = {((d23['a'][0]+np.sqrt(d23['a'][0]**2-4))/2):.6f}), b = {d23['b'][0]:.8f}, type {L3.classify(complex(*d23['a']), complex(*d23['b']))}")
m8, Y8, J8 = at_m(1.0, up[0]); print(f"Moore's eight: T* = {m8['Ts']:.12f}, a = {m8['a'][0]:.8f}, b = {m8['b'][0]:.8f};   2-a(Moore) = {2-m8['a'][0]:.6e},  a(D-023)-2 = {d23['a'][0]-2:.6e}, ratio {(d23['a'][0]-2)/(2-m8['a'][0]):.4f}")
# ---- lower edge: a = 2 on Moore's branch for m3 < 1
md = np.array([r['m3'] for r in dn]); ad = np.array([r['a'][0] for r in dn]); bd = np.array([r['b'][0] for r in dn])
i = np.where((ad[:-1]-2)*(ad[1:]-2) < 0)[0][0]
f = lambda mm: at_m(mm, dn[i])[0]['a'][0]-2
mp = brentq(f, md[i+1], md[i], xtol=1e-13)
rp, Yp, Jp = at_m(mp, dn[i]); rp2 = at_m(mp, dn[i], h=0.005)[0]
print(f"LOWER EDGE: a = 2 at m3 = 1 - {1-mp:.6e} (h/2: a-2 = {rp2['a'][0]-2:.1e}); T* = {rp['Ts']:.9f}; b = {rp['b'][0]:.6f};  ratio (1-m_p)/(m_f-1) = {(1-mp)/(spm(sf)-1):.5f}")
sv = np.linalg.svd(Jp[:, :13], compute_uv=False); print("      singular values of the fixed-m3 Jacobian at the lower edge (smallest 3):", sv[-3:], " -> the orbit is degenerate there, with NO fold in m3 (m3 is monotone on this branch):", bool(np.all(np.diff(md) < 0)))
print("      (a-2)/(m_p - m3) just below / above:", [(f"{md[k]-mp:+.2e}", round((ad[k]-2)/(mp-md[k]), 3)) for k in (i-6, i-2, i+3, i+8)])
# other stability changes on the down branch
for nm, arr in (('a-2', ad-2), ('b+2', bd+2), ('b-2', bd-2)):
    ii = np.where(arr[:-1]*arr[1:] < 0)[0]; print(f"      down branch sign changes of {nm}: at m3 in", [(round(md[q], 6), round(md[q+1], 6)) for q in ii])
print(f"STABILITY WINDOW of the symmetric eight on the line m1 = m2 = 1:  1 - {1-mp:.4e} < m3 < 1 + {spm(sf)-1:.4e}   (width {mp and (spm(sf)-mp):.4e})")
# ---- branch switching at the lower edge: follow the symmetry-breaking branch at theta = 0
u, s_, vt = np.linalg.svd(Jp[:, :13]); phi = vt[-1]; t0 = np.concatenate([phi, [0.0]])
# symmetry of the null vector: the isosceles symmetry (swap 1<->2 composed with a reflection and a time shift) is not imposed; report L of the new branch
out = {}
for sgn in (+1, -1):
    Y = Yp.copy(); t = sgn*t0; ds = 2e-4; recs = []
    for kk in range(400):
        Ypred = Y + ds*t
        Yn, nrm, aux, J, ok = C.correct(Ypred, 'm3', fixed, E0, 0.01, tang=t, Ypred=Ypred)
        if not ok: ds *= 0.5; continue
        tn, s2 = C.nullvec(J, t)
        if kk < 3: tn = t   # keep the bifurcation direction for the first steps
        Y = Yn; t = tn; r = C.record(Y, 'm3', fixed, aux, nrm); recs.append(r)
        if abs(r['m3']-1) > 2.5e-4 and kk > 20: break
    out[sgn] = recs
    mm = np.array([r['m3'] for r in recs]); 
    print(f"branch from the lower edge, direction {sgn:+d}: {len(recs)} orbits, m3-1 from {mm[0]-1:.3e} to {mm[-1]-1:.3e}, max residual {max(r['res'] for r in recs):.1e}, max |L*| {max(abs(r['Ls']) for r in recs):.2e}")
    for r in recs[::max(1, len(recs)//10)]:
        print(f"     m3-1 = {r['m3']-1:+.4e}  T* = {r['Ts']:.10f}  L* = {r['Ls']:+.2e}  a = {r['a'][0]:.6f}  b = {r['b'][0]:.6f}  dist from sym. branch |x-x_p| = {np.linalg.norm(np.array(r['x'])-Yp[:12]):.3e}")
    q = np.where((mm[:-1]-1)*(mm[1:]-1) < 0)[0]
    if len(q):
        r1, Y1, J1 = at_m(1.0, recs[q[0]])
        print(f"   at m3 = 1 this branch gives T* = {r1['Ts']:.12f}, a = {r1['a'][0]:.8f}, b = {r1['b'][0]:.8f};  D-023 on the symmetric line: T* = {d23['Ts']:.12f}, a = {d23['a'][0]:.8f}, b = {d23['b'][0]:.8f}")
        print(f"   difference in T*: {r1['Ts']-d23['Ts']:.2e}; in a: {r1['a'][0]-d23['a'][0]:.2e}")
json.dump({str(k): v for k, v in out.items()}, open(os.path.join(here, 'craftsman_T013_massfold_branch.json'), 'w'))
