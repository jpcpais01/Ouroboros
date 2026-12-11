"""Random 4-regular 4-edge-connected multigraphs (configuration model, no loops): rho_2L by the LP of
architect_T002_evencut_lp.py.  Usage: python3 architect_T002_evencut_random.py <seed> <count> <nmin> <nmax>"""
import sys, random, io, contextlib
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from architect_T002_evencut_lp import analyse, cuts_of

def rand4(n, rng):
    while True:
        stubs = [v for v in range(n) for _ in range(4)]
        rng.shuffle(stubs)
        E = [(stubs[2 * i], stubs[2 * i + 1]) for i in range(2 * n)]
        if any(u == v for u, v in E): continue
        if min(len(d) for _, d in cuts_of(n, E)) == 4: return [tuple(sorted(e)) for e in E]

if __name__ == "__main__":
    seed, count, nmin, nmax = map(int, sys.argv[1:5])
    rng = random.Random(seed)
    worst = (0, None)
    for k in range(count):
        n = rng.randint(nmin, nmax)
        E = rand4(n, rng)
        val = analyse(f"rand{seed}-{k}", n, E)
        if val > worst[0]: worst = (val, (n, sorted(E)))
    print("WORST", worst)
