"""CRAFTSMAN T016: R at given root masses (default 98/149 = R(1.49), and 9/20), exact, on all CHP vertices of a given n.
Usage: python3 -I craftsman_T016_rroot_149.py <file> <n> <count> [mass ...]"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from craftsman_T016_rroot import read_chp, run_point
rng = random.Random(149); n = int(sys.argv[2]); V = read_chp(sys.argv[1], n)
M = [Fr(a) for a in sys.argv[4:]] or [Fr(98, 149), Fr(9, 20)]; tot = {mu: [0, 0, 0, 0] for mu in M}
for i, (edges, x) in enumerate(V[:int(sys.argv[3])]):
    o = run_point(f"CHP n={n} #{i}", n, edges, x, M, rng)
    for mu in M:
        for j, k in enumerate(('total', 'upper', 'lower', 'flo')):
            tot[mu][j] += o[mu][k]
print("# SUMMARY n=%d: " % n + "; ".join(f"mu={mu}: pairs {t[0]}, certified {t[1]}, refuted {t[2]}, float-only {t[3]}" for mu, t in tot.items()))
