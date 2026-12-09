# VISIONARY, opening idea round: the carry-removal conjugacy Psi : Z_2 -> F_2[[x]].
# T_Z(n) = n/2 or (3n+1)/2 on Z_2 ;  T_F(f) = f/x or ((1+x)f+1)/x on F_2[[x]].
# Both are conjugate to the one-sided 2-shift by their parity-vector maps; Psi = Q_F^{-1} o Q_Z.
# Explicitly (Bernstein-Lagarias series):  n = -sum_i 2^{j_i} 3^{-(i+1)}  ->  Psi(n) = sum_i x^{j_i} (1+x)^{-(i+1)},
# where j_0<j_1<... are the positions of the odd steps.  "Substitute 2 -> x, 3 -> 1+x."
# F_2[[x]] mod x^N encoded as int (bit t = coeff of x^t).
from fractions import Fraction
import sys
def parity_vector(n, N):
    # n: Fraction with odd denominator (2-adic integer) or int
    v=[]; x=Fraction(n)
    for _ in range(N):
        p = (x.numerator % 2)  # denominator odd, so parity = numerator parity
        v.append(p)
        x = (3*x+1)/2 if p else x/2
    return v
def inv_one_plus_x(g, N):
    h=g; s=1
    while s<N: h ^= h<<s; s<<=1
    return h & ((1<<N)-1)
def psi_from_parity(v, N):
    g=0
    for p in reversed(v):          # backward branches of T_F
        if p==0: g = (g<<1)
        else:    g = inv_one_plus_x((g<<1)|1, N)
        g &= (1<<N)-1
    return g
def TF(f, N):
    if f&1==0: return f>>1
    g = f ^ (f<<1) ^ 1
    return (g>>1) & ((1<<N)-1)
def eventual_period(f, N, tail=None):
    bits=[(f>>t)&1 for t in range(N)]
    # smallest (pre, per) with bits[t]=bits[t+per] for all pre<=t<N-per, require per<=N/4
    best=None
    cands=sorted(set(d*(1<<r) for d in (1,3) for r in range(0,12)))
    for per in [c for c in cands if c< N//3]:
        # find smallest pre
        pre=None
        for t in range(N-per-1, -1, -1):
            if bits[t]!=bits[t+per]: pre=t+1; break
        else: pre=0
        if pre < N//2:
            best=(pre,per); break
    return best
def stats(n):
    x=n; s=0; K=0
    while x!=1:
        if x%2: x=(3*x+1)//2; K+=1
        else: x//=2
        s+=1
    return s,K
if __name__=="__main__":
    N=6000
    # sanity: Psi(1) = 1/(1+x+x^2), Psi(-1) = 1
    print("Psi(1) first 24 coeffs:", format(psi_from_parity(parity_vector(1,N),N)&((1<<24)-1),'024b')[::-1])
    print("Psi(-1) first 24 coeffs:", format(psi_from_parity(parity_vector(-1,N),N)&((1<<24)-1),'024b')[::-1])
    # conjugacy check  T_F(Psi(n)) == Psi(T_Z(n)) mod x^(N-1)
    bad=0
    for n in range(1,300):
        a=TF(psi_from_parity(parity_vector(n,N),N),N) & ((1<<(N-2))-1)
        m = n//2 if n%2==0 else (3*n+1)//2
        b=psi_from_parity(parity_vector(m,N),N) & ((1<<(N-2))-1)
        bad += (a!=b)
    print("conjugacy mismatches for n<2000:", bad)
    # eventual period of Psi(n) vs K(n) = #odd steps before reaching 1
    mism=0; rows=[]
    for n in range(1,3000):
        s,K=stats(n)
        if s+40 > N//2: continue
        f=psi_from_parity(parity_vector(n,N),N)
        pre,per=eventual_period(f,N)
        pred = 3*(1<<max(0,(K-1).bit_length())) if K>0 else 3
        # predicted: denominator (1+x)^K (1+x+x^2) => period 3*2^ceil(log2 K) (if no cancellation)
        rows.append((n,s,K,pre,per,pred))
        if per!=pred: mism+=1
    print("n  s(n) K(n) preperiod period predicted(3*2^ceil(log2 K))")
    for r in rows[:12]+[r for r in rows if r[0] in (27,97,871,2463)]: print(r)
    print("period mismatches vs prediction:", mism, "of", len(rows))
    import collections
    print("preperiod - s(n) distribution:", collections.Counter(r[3]-r[1] for r in rows).most_common(8))

def check_shape(nmax=3000, N=6000):
    """Check: period(Psi(n)) divides 3*2^ceil(log2 K(n)); preperiod(Psi(n)) vs s(n)-K(n)-1 (= #even steps - 1)."""
    import collections
    div_fail=0; c=collections.Counter(); tot=0
    for n in range(1,nmax):
        s,K=stats(n)
        f=psi_from_parity(parity_vector(n,N),N)
        pre,per=eventual_period(f,N)
        pred = 3*(1<<max(0,(K-1).bit_length())) if K>0 else 3
        div_fail += (pred % per != 0)
        c[pre-(s-K-1)]+=1; tot+=1
    print(f"n<{nmax}: period does NOT divide 3*2^ceil(log2 K): {div_fail}; distribution of preperiod-(s-K-1): {sorted(c.items())}")
if __name__=="__main__" and len(sys.argv)>1 and sys.argv[1]=="shape":
    check_shape()
