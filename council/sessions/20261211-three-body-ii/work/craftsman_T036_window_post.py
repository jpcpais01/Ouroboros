"""CRAFTSMAN T036: digest of the stability-window test (craftsman_T036_window_I.B_44.out, _far.out): the two zeros of 2-c, the sign pattern,
the value at the exact L = 0 member by linear interpolation in L* between the two neighbouring orbits (prediction: 2 - c = 2 - 2 cos(theta_0),
because at L = 0 the tilts of the plane turn by theta_0), and the ratio measured/model over the central stretch."""
import numpy as np, os, re
here = os.path.dirname(os.path.abspath(__file__)); rows = set()
for fn in ('craftsman_T036_window_I.B_44.out', 'craftsman_T036_window_I.B_44_far.out'):
    for l in open(os.path.join(here, fn)):
        p = l.split()
        if len(p) == 8 and re.match(r'^[-+]\d', p[0]): rows.add(tuple(float(u) for u in p[:5]))
A = np.array(sorted(rows)); lam, th, d, mod = A[:, 0], A[:, 1], A[:, 2], A[:, 3]
print(f"{len(A)} orbits, L*/delta from {lam.min():.2f} to {lam.max():.2f}")
print("sign of 2-c in order of L*/delta:", ''.join('+' if v > 0 else '-' for v in d))
for k in range(1, len(A)):
    if d[k]*d[k-1] < 0:
        z = lam[k-1]+(lam[k]-lam[k-1])*d[k-1]/(d[k-1]-d[k]); zm = lam[k-1]+(lam[k]-lam[k-1])*mod[k-1]/(mod[k-1]-mod[k]) if mod[k]*mod[k-1] < 0 else np.nan
        print(f"zero of 2-c between L*/delta = {lam[k-1]:+.4f} and {lam[k]:+.4f}: linear interpolation {z:+.4f}")
k = int(np.searchsorted(lam, 0.0)); f = (0-lam[k-1])/(lam[k]-lam[k-1]); th0 = th[k-1]+f*(th[k]-th[k-1]); d0 = d[k-1]+f*(d[k]-d[k-1])
print(f"L = 0 member (interpolated between L*/delta = {lam[k-1]:+.4f} and {lam[k]:+.4f}): theta_0 = {th0:+.6e}, 2-c = {d0:.5e}, 2-2cos(theta_0) = {2-2*np.cos(th0):.5e}, ratio {d0/(2-2*np.cos(th0)):.5f}")
c = (lam > -0.5) & (lam < 1.35); print(f"measured/model on -0.5 < L*/delta < 1.35 ({c.sum()} orbits): {np.min(d[c]/mod[c]):.4f} to {np.max(d[c]/mod[c]):.4f}")
kmax = int(np.argmax(d)); print(f"maximum of 2-c: {d[kmax]:.4e} at L*/delta = {lam[kmax]:+.2f}  (model: {mod.max():.4e} at {lam[int(np.argmax(mod))]:+.2f}; midpoint of the model zeros -17.96)")
