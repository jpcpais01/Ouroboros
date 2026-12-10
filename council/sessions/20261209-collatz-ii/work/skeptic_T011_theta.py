# SKEPTIC T011: test uniform (S) with theta=log_3(3/2) against forward-path lower bounds
# f_k(S^k y) >= prod_{i<k} 3/2^{a_i}  (exact; from recursion (1) with f_0 = 1).
# For each start y, D(y) = max_k [ log10 prod - theta*log10 S^k y ]. If (S) held with theta, D <= log10 C.
import math
TH = math.log(1.5)/math.log(3)
def D(y, th=TH):
    n=y; lp=0.0; best=-1e9; arg=None
    while n!=1:
        m=3*n+1; a=(m & -m).bit_length()-1; n=m>>a
        lp += math.log10(3) - a*math.log10(2)
        v = lp - th*math.log10(n)
        if v>best: best=v; arg=(n,lp)
    return best,arg
# path-record starts recomputed for y<1e6; 'big' = large starts recalled from memory (record status NOT verified; the bound holds for any start)
starts=[]; rec=0
for y in range(3,10**6,2):
    n=y; mx=y
    while n>=y and n!=1:
        n = 3*n+1
        while n%2==0: n//=2
        if n>mx: mx=n
    # cheap: only checks until falling below y; path-record max is attained before that
    if mx>rec: rec=mx; starts.append(y)
big=[1410123943,8528817511,12327829503,23035537407,45871962271,51739336447,59152641055,
     70141259775,77566362559,110243094271,204430613247,231913730799,272025660543,446559217279,
     567839862631,871673828443,2674309547647,3716509988199,9016346070511,
     1980976057694848447]
print(f"theta={TH:.4f}")
for y in starts[-12:]+big:
    b,(x,lp)=D(y)
    print(f"y={y:>22d} log10x={math.log10(x):7.2f} log10 f>= {lp:6.2f}  D=log10 C needed >= {b:6.2f}  theta_needed(C=1)={lp/math.log10(x):.4f}")
# ladder y=2^j-1 -> 3^j-1 : exactly theta, D stays bounded
for j in [10,20,40,80]:
    b,_=D(2**j-1); print(f"ladder j={j}: D={b:.3f}")
