"""INTUITIONIST T015.  Law K on a real three-body family, from the SKEPTIC's table (skeptic_T011_turning.out):
masses (0.3,1,2), 71 sampled orbits of a 421-orbit pseudo-arclength continuation; columns theta, L*, T*,
Delta = det(1 - P_red) (from the integrated variational equations).
Law K says: Delta = c * dL*/dtheta with c smooth and of one sign on any stretch where theta is a regular
parameter.  We test (i) the sign of Delta * dL*/dtheta on every interval, (ii) the first law
dT*/dtheta = L*/2 from the same table, (iii) continuity of Delta / (dL*/dtheta) through the turning point.
No three-body integration is done here."""
import numpy as np
rows = []
for line in open(__file__.replace("intuitionist_T015_lawK_on_family.py", "skeptic_T011_turning.out")):
    p = line.split()
    if len(p) >= 9 and p[0].isdigit():
        rows.append([float(x) for x in p[:9]])
a = np.array(rows)
idx, D, th, Ls, Ts, Dl = a[:, 0], a[:, 1], a[:, 2], a[:, 3], a[:, 4], a[:, 5]
print(f"{len(a)} table rows, theta from {th[0]:.4f} to {th[-1]:.4f}")
kap = np.diff(Ls) / np.diff(th)                 # dL*/dtheta on each interval
Dm = 0.5 * (Dl[1:] + Dl[:-1])
thm = 0.5 * (th[1:] + th[:-1])
fl = np.diff(Ts) / np.diff(th) / (0.5 * 0.5 * (Ls[1:] + Ls[:-1]))
print(f"first law on the table: dT*/dtheta / (L*/2) in [{fl.min():.6f}, {fl.max():.6f}]")
straddle = (Dl[1:] * Dl[:-1] < 0)
s = np.sign(Dm * kap)
print(f"intervals: {len(kap)};  sign(Delta * dL*/dtheta) = -1 on {(s < 0).sum()}, +1 on {(s > 0).sum()}"
      f"  (the interval where Delta changes sign: {int(straddle.sum())})")
print(f"stable side (Delta > 0): dL*/dtheta in [{kap[Dm > 0].min():+.5f}, {kap[Dm > 0].max():+.5f}]")
print(f"other side  (Delta < 0): dL*/dtheta in [{kap[(Dm < 0) & ~straddle].min():+.5f}, {kap[(Dm < 0) & ~straddle].max():+.5f}]")
print("ratio Delta / (dL*/dtheta) near the turning point (theta, ratio):")
i0 = int(np.argmax(straddle))
for i in range(max(i0 - 5, 0), min(i0 + 6, len(kap))):
    print(f"   theta={thm[i]:.5f}   dL*/dtheta={kap[i]:+.6f}   Delta={Dm[i]:+.5f}   ratio={Dm[i]/kap[i]:+.3f}"
          + ("   <- Delta changes sign in this interval" if straddle[i] else ""))
