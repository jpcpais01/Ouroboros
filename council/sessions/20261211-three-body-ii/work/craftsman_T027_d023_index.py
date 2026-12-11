"""CRAFTSMAN T027: INTUITIONIST's prediction K6 (T024): the planar Morse index of D-023 (Simo's H / Sofia satellite 2, the unstable
partner of Moore's eight on the m3-fold) is 3.  Two independent computations:
 (A) Morse index theorem: conjugate instants + neg(Q) from three base points (craftsman_T018_morse.morse_from; uses the monodromy);
 (B) brute force: negative eigenvalues of the Hessian of the discretised action on T-periodic loops (uniform grid, centre of mass
     removed), N = 400, 800, 1600.  No monodromy, no variational equations.  Eigenvalues are divided by h = T/N; the two symmetry
     zero modes scale like h^2 and are identified by that."""
import numpy as np, sys, os
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
sys.argv = [sys.argv[0], '', '', '', '']                     # the brute module parses argv
import craftsman_T013_lib as L3, craftsman_T018_morse as MO
import importlib.util
spec = importlib.util.spec_from_file_location('brute', os.path.join(here, 'craftsman_T018_morse_brute.py')); BR = importlib.util.module_from_spec(spec); spec.loader.exec_module(BR)
m = np.ones(3)
orbits = {'eight (Moore)': (0.34711688811892693824, 0.53272494538803022926, 6.3259139829262116776),
          'D-023 (sat 2)': (0.33940741199085883468, 0.53618497815142346877, 6.2908187650759827243)}
for name, (vx, vy, T) in orbits.items():
    x = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy]); E = L3.energy(x, m)
    print(f"\n{name}: T* = {T*abs(E)**1.5:.12f}")
    for k in range(5):
        xb = x if k == 0 else L3.flowvar(x, m, T*k/5*0.61803, 0.01)[0]
        r = MO.morse_from(xb, m, T, 0.005); a, b = L3.indices(r['M'])
        print(f"  (A) base point {k}: conjugate instants {r['nconj']}, neg Q {r['negQ']} (q = {r['q'][0]:+.4f}, {r['q'][1]:+.4f}), ind = {r['ind']};  a = {a.real:.8f}, b = {b.real:.8f}, cond B = {r['condB']:.0f}")
    prev = None
    for N in (400, 800, 1600):
        ev = BR.brute(x, T, N, nev=10)
        line = f"  (B) N = {N}: lowest eigenvalues / h: " + np.array2string(ev[:7], precision=5, max_line_width=200)
        if prev is not None: line += "   ratio to previous N: " + np.array2string(ev[:5]/prev[:5], precision=3)
        print(line); prev = ev
