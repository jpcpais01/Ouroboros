"""CRAFTSMAN T018: Morse index of the k-th iterate of the figure-eight (period kT), k = 1..40, by the same Morse-index-theorem count,
to compare with the indices of the eight's satellites (Sofia catalogue) and to read off the eight's mean index."""
import numpy as np, sys, os
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T018_morse as MO
m = np.ones(3); vx, vy = 0.34711688811892693824, 0.53272494538803022926; T = 6.3259139829262116776
x = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy])
x, T, res, aux = L3.newton(x, T, 0.0, m, h=0.005, E0=L3.energy(x, m))
x2 = L3.flowvar(x, m, 0.37*T, 0.005)[0]
print('k   ind(8^k) [base point 1 | base point 2]   (nconj+negQ)     ind/k     min|q|')
out = []
for k in list(range(1, 25))+[30, 40]:
    r1 = MO.morse_from(x, m, k*T, 0.01); r2 = MO.morse_from(x2, m, k*T, 0.01)
    out.append((k, r1['ind'], r2['ind']))
    print('%2d   %4d | %4d    (%d+%d | %d+%d)   %.4f   %.1e' % (k, r1['ind'], r2['ind'], r1['nconj'], r1['negQ'], r2['nconj'], r2['negQ'], r1['ind']/k, min(abs(r1['q']).min(), abs(r2['q']).min())), flush=True)
