"""CRAFTSMAN T018: test of the iterate-index formula  ind(8^k) = 4k + 2 floor(k a1) + 2 floor(k a2),
a1 = -0.008422725, a2 = +0.298092529 (Kapela-Simo's signed rotation numbers of the eight), at the first k where floor(k a1) changes (k = 119)
and the second (k = 238)."""
import numpy as np, sys, os
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T018_morse as MO
m = np.ones(3); vx, vy = 0.34711688811892693824, 0.53272494538803022926; T = 6.3259139829262116776
x = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy])
x, T, res, aux = L3.newton(x, T, 0.0, m, h=0.005, E0=L3.energy(x, m))
a, b = L3.indices(aux[1]); a1 = -np.arccos(a.real/2)/(2*np.pi); a2 = np.arccos(b.real/2)/(2*np.pi)
print('rotation numbers from my monodromy: |a1| = %.9f, a2 = %.9f  (Kapela-Simo: 0.008422725, 0.298092529); signs taken from Kapela-Simo' % (-a1, a2))
x2 = L3.flowvar(x, m, 0.37*T, 0.005)[0]
f = lambda k: 4*k+2*int(np.floor(k*a1))+2*int(np.floor(k*a2))
ks = [int(u) for u in sys.argv[1].split(',')]
print('k    ind (2 base points)   formula   k*a1      k*a2')
for k in ks:
    r1 = MO.morse_from(x, m, k*T, 0.01); r2 = MO.morse_from(x2, m, k*T, 0.01)
    print('%3d   %4d | %4d         %4d     %.4f   %.4f   %s' % (k, r1['ind'], r2['ind'], f(k), k*a1, k*a2, 'OK' if r1['ind'] == r2['ind'] == f(k) else '<-- MISMATCH'), flush=True)
