# Ledger of E[T] (non-axis collinear triples, V-096's N_3) by OUTER gcd g of the triple's extreme pair:
# N_3 = 2 sum_{a,b>=1} (gcd(a,b)-1)(n-a)(n-b). Fraction F(theta) with g <= n^theta.
import numpy as np, sys
for n in map(int, sys.argv[1:]):
    a=np.arange(1,n); A,B=np.meshgrid(a,a,indexing='ij'); G=np.gcd(A,B)
    W=(G-1)*(n-A)*(n-B); tot=W.sum()
    out=[]
    for th in [0.25,0.5,0.6,0.7,0.822,0.9]:
        out.append(f"F({th})={W[G<=n**th].sum()/tot:.3f}")
    print(n, ' '.join(out))
