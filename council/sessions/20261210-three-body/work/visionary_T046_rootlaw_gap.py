# Spectral gap for the digit-driven walk on G = GL(2,F2) x {+-1} (Theorem R, equidistribution step).
# A composition (a_1..a_k) of M maps to prod x_{a_i}, x_odd = phi([[1,1],[1,0]]), x_even = phi([[0,1],[1,0]]).
# Generating function in the group algebra: sum_k A(z)^k, A(z) = (z x_o + z^2 x_e)/(1-z^2).
# In the regular rep, poles of (I-A)^{-1} are roots of det((1-z^2) I - z R_o - z^2 R_e).
import itertools, sympy as sp
F2mats = []
for a,b,c,d in itertools.product(range(2), repeat=4):
    if (a*d-b*c) % 2: F2mats.append((a,b,c,d))
G = [(m,s) for m in F2mats for s in (1,-1)]
idx = {g:i for i,g in enumerate(G)}
def mul(g,h):
    (a,b,c,d),s = g; (e,f,gg,hh),t = h
    return (((a*e+b*gg)%2,(a*f+b*hh)%2,(c*e+d*gg)%2,(c*f+d*hh)%2), s*t)
xo = ((1,1,1,0),-1); xe = ((0,1,1,0),-1)
def R(x):
    M = sp.zeros(12,12)
    for g in G: M[idx[mul(g,x)], idx[g]] = 1   # right... any regular rep works
    return M
z = sp.symbols('z')
Mz = (1-z**2)*sp.eye(12) - z*R(xo) - z**2*R(xe)
p = sp.factor(Mz.det())
print("det =", p)
for f,mult in sp.factor_list(p)[1]:
    rts = sp.Poly(f,z).nroots()
    print(f, "mult", mult, "roots", [complex(r) for r in rts], "|.|", [round(abs(complex(r)),6) for r in rts])
# also: exact counts of compositions of M by end state, check equidistribution on the allowed coset
from collections import Counter
cnt = {0:Counter({((1,0,0,1),1):1})}
for Mtot in range(1,25):
    c = Counter()
    for a in range(1,Mtot+1):
        x = xo if a%2 else xe
        for g,n in cnt[Mtot-a].items(): c[mul(g,x)] += n
    cnt[Mtot] = c
for Mtot in (20,21,22,23,24):
    vals = sorted(cnt[Mtot].values())
    print(Mtot, "states hit", len(cnt[Mtot]), "min/max ratio to 2^(M-1)/6:", min(vals)/(2**(Mtot-1)/6), max(vals)/(2**(Mtot-1)/6))
