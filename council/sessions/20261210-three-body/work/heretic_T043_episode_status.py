"""Heretic T043: final status of the episode law, from the Craftsman's 27,996-episode table
(craftsman_T028_episodes.out, Euler set, stutter-free, half-period+reversor).
Question: is the T030 offset additive (D = F + delta), multiplicative (D = g F), or a slope change?"""
import re, math, numpy as np
txt = open(__file__.replace('heretic_T043_episode_status.py','craftsman_T028_episodes.out')).read()
blk = txt.split('== Euler set')[1]
rows = []
for line in blk.splitlines():
    m = re.match(r'\s+(\d+)\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([+-][\d.]+)\s+([\d.]+)', line)
    if m:
        a,N,Dm,Dmean,F,rel,iqr = m.groups(); rows.append((int(a),int(N),float(Dm),float(F),float(iqr)))
K = (2*math.pi/math.sqrt(3))**(2/3)
def Fa(a): return ((math.pi*a/4)**(2/3)+K)**1.5
rows = [r for r in rows if 3 <= r[0] <= 22]          # a=2 not hierarchical; a>=23 N<=6
a = np.array([r[0] for r in rows]); N = np.array([r[1] for r in rows]); D = np.array([r[2] for r in rows]); F = np.array([Fa(x) for x in a])
se = np.array([r[4]*r[3] for r in rows])/1.35/np.sqrt(N)*1.25      # rough s.e. of median from IQR
w = 1/se**2
print("F check vs table:", np.max(np.abs(F-np.array([r[3] for r in rows]))))
def fit(X, name):
    beta,*_ = np.linalg.lstsq(X*np.sqrt(w)[:,None], D*np.sqrt(w), rcond=None)
    res = D - X@beta; chi2 = np.sum(w*res**2); dof = len(D)-X.shape[1]
    print(f"{name:42s} params={np.round(beta,4)}  chi2/dof={chi2/dof:7.2f}  max|res|/F={np.max(np.abs(res)/F)*100:.2f}%")
    return beta
odd = (a%2).astype(float)
fit(np.c_[F], "D = g F")
fit(np.c_[F, np.ones_like(F)], "D = g F + c")
fit(np.c_[F, F*odd], "D = (g + g_odd*[a odd]) F")
fit(np.c_[F, np.ones_like(F), odd], "D = F*g + c + c_odd")
# additive model with fixed g=1
for name, X in [("D - F = c", np.c_[np.ones_like(F)]), ("D - F = c a^(1/3)", np.c_[a**(1/3)]), ("D - F = c a", np.c_[a.astype(float)])]:
    beta,*_ = np.linalg.lstsq(X*np.sqrt(w)[:,None], (D-F)*np.sqrt(w), rcond=None)
    res = (D-F) - X@beta; print(f"{name:42s} params={np.round(beta,4)}  chi2/dof={np.sum(w*res**2)/(len(D)-1):7.2f}")
# relative offset by parity
r = (D-F)/F
for p in (0,1):
    s = (a%2==p); print(f"parity {'odd' if p else 'even'}: (D-F)/F weighted mean = {np.sum(w[s]*r[s]*F[s]**2)/np.sum(w[s]*F[s]**2)*100:+.2f}%  range {r[s].min()*100:+.1f}..{r[s].max()*100:+.1f}%  (a in {list(a[s])})")
# marginal cost (same parity steps) ratio
pairs = re.findall(r'a=(\d+): ([\d.]+)/([\d.]+)', blk)
rat = [(int(x),float(y)/float(z)) for x,y,z in pairs if 3<=int(x)<=20]
print("marginal D(a+2)-D(a) / F(a+2)-F(a), a=3..20: mean %.4f median %.4f" % (np.mean([q for _,q in rat]), np.median([q for _,q in rat])))
print("  a=3..12 only: mean %.4f" % np.mean([q for x,q in rat if x<=12]))
print("asymptotic slope: F'(a) -> pi/4 =", round(math.pi/4,4), "; fitted g*pi/4 for g=1.02:", round(1.02*math.pi/4,4), "(Craftsman T030 marginal r_inf = 0.7874 +- 0.0020)")
