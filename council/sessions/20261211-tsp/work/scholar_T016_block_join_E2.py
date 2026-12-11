"""SCHOLAR T016: blockwise Jaeger join and connected-cotree Jaeger join on E_2 (n=12) [and E(a,b,c) by argv]."""
import sys, time
sys.path.insert(0, '.')
from intuitionist_T00X_cycle_removal import edges_from_mult, pstar
from intuitionist_T011_cotree import envelope
import scholar_T016_block_join as BJ, scholar_T016_jaeger_join as JJ
kk = int(sys.argv[1]) if len(sys.argv) > 1 else 2
n, M = envelope(kk); E = edges_from_mult(M)
t0 = time.time(); qB, nt, _ = BJ.analyse(n, E)
print(f"E_{kk}: n={n} trees={nt} qB={qB:.6f}  2/3={2/3:.6f}  ({time.time()-t0:.0f}s)", flush=True)
r = JJ.analyse(n, E)
print(f"E_{kk}: q={r['q']:.6f} qJ={r['qJ']:.6f} qJconn={r['qJc']:.6f} conn.cotree trees={r['nconn']}  ({time.time()-t0:.0f}s)", flush=True)
print(f"E_{kk}: p*={pstar(n, E)[0]:.6f}", flush=True)
