"""INTUITIONIST T013 (b2): max_s |muhat_n(u 2^s)| as a function of the odd cofactor u (3 not| u)."""
import math
from craftsman_idea_syrac2 import muhat
L3 = math.log2(3)
for n in (40, 80):
    base = None
    for u in [1, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37, 41, 43, 47, 53, 61, 65, 85, 127, 257]:
        v = max(abs(muhat(u*2**s, n)) for s in range(max(0, int(n*L3-math.log2(u))-14), int(n*L3-math.log2(u))+2))
        base = base or v
        print(f"n={n} u={u:4d}  max_s|mu|={v:.3e}  ratio to u=1: {v/base:.3f}   u*ratio={u*v/base:.2f}")
