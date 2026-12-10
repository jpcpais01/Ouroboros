# VISIONARY T017: where is min_{units} f_n attained? (3-adic digits, least residue, candidate rational)
import numpy as np
from fractions import Fraction
def tern(x,n): 
    s=''
    for _ in range(n): s=str(x%3)+s; x//=3
    return s
for n in range(8,16):
    f=np.load(f"visionary_idea_fn_{n}.npy"); M=3**n
    x=np.arange(M); u=(x%3)!=0
    i=np.argmin(np.where(u,f,np.inf)); i2=np.argmin(np.where((x%3)==2,f,np.inf))
    # small signed representative
    r = i if i < M//2 else i-M
    print(f"n={n:2d} min={f[i]:.5f} at {i} (signed {r}) base3 {tern(i,n)} | class2 min {f[i2]:.5f} at {i2} base3 {tern(i2,n)}")
