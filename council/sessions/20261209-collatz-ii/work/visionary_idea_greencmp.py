# Compare empirical x*G(x)/kappa (kappa=2/log(4/3)) with 3-adic Syracuse densities f_n(x) (n=15 array; deeper via DFS)
import numpy as np, subprocess, sys, random
kappa = 2/np.log(4/3)
N = 2e8
V = np.loadtxt("visionary_idea_green_N2e8.out", dtype=np.int64)
G = V[:,1]/N; xs_all = V[:,0]
f15 = np.fromfile("visionary_idea_f15.bin")
rows = []
for lo, hi in [(300, 1000), (1000, 3000), (3000, 10000), (10000, 30000)]:
    xs = np.arange(lo, hi+1); xs = xs[xs % 3 != 0]
    lhs = xs*G[xs-1]/kappa; rhs = f15[xs % 3**15]
    c = np.corrcoef(lhs, rhs)[0,1]
    r = lhs/rhs
    print(f"x in [{lo},{hi}] (3∤x): corr(x G/kappa, f15) = {c:.4f}; median ratio {np.median(r):.4f}; mean lhs {lhs.mean():.4f} mean f15 {rhs.mean():.4f}; ratio quartiles {np.percentile(r,25):.3f} {np.percentile(r,75):.3f}")
    # parity independence: odd vs even x
    for par in (0,1):
        m = xs % 2 == par
        print(f"    x%2={par}: mean xG/kappa {lhs[m].mean():.4f}   mean f15 {rhs[m].mean():.4f}")
# classes mod 3: mean of x G /kappa by class (prediction ~1 and ~2)
xs = np.arange(1000, 30001)
for c3 in (0,1,2):
    m = xs % 3 == c3
    print(f"x≡{c3} mod 3: mean x G(x)/kappa = {(xs[m]*G[xs[m]-1]/kappa).mean():.4f}")
# extreme points: near -1 (3^j - 1) and near +1 (3^j+1)
for j in range(5, 10):
    for x in (3**j - 1, 3**j + 1, 2*3**j - 1):
        if x <= 30000:
            print(f"x={x}: x G/kappa = {x*G[x-1]/kappa:.4f}   f15(x) = {f15[x % 3**15]:.4f}")
