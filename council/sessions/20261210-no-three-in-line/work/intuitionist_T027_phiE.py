# Exact E[Phi] for uniform 2-regular S (every non-axis cell pair equally likely), and P2 bound B_Phi.
import sys
from math import gcd, comb
sys.path.insert(0,'.')
from craftsman_T012_BPhi import BPhi
def EPhi(n):
    tot=0
    for dx in range(1,n):
        for dy in range(1,n):
            tot += (gcd(dx,dy)-1)*(n-dx)*(n-dy)*2   # ordered sign choices: 2 per unordered pair geometry
    cellpairs = 2*comb(n,2)**2
    return tot*(comb(2*n,2)-2*n)/cellpairs
for n in map(int, sys.argv[1:]):
    print(n, round(EPhi(n),1), BPhi(n))
