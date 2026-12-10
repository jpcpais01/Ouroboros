"""SCHOLAR T010: the Aujla-Prellberg-Sandhu second-moment identity transplanted to the FULL grid.
For S with exactly 2 points per row/column (|S|=2n, N=n-1), u=x-y, v=x+y-N:
   (1/2)(sum_{d in D} d^2 + sum_{e in E} e^2) = Gamma_full := M_full - 4 T_N,
D,E = multisets of unused capacity units (capacity min(2, N+1-|d|)) in the two diagonal families.
We (i) check the identity on real 2n configurations (Flammenkamp database), (ii) compare Gamma_full
with the largest value the left side can take (deficits on the outermost diagonals): the slack ratio."""
import sys
from fractions import Fraction as F
A="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&@?!()[]<>{}=*+|-/~^_:;,."
def cap(N,d): return min(2,N+1-abs(d))
def gamma(N):
    M=sum(cap(N,d)*d*d for d in range(-N,N+1))
    T=sum(F(2*j-N,2)**2 for j in range(N+1))
    return M-4*T
def maxlhs(N):
    units=sorted([d*d for d in range(-N,N+1) for _ in range(cap(N,d))],reverse=True)
    r=sum(cap(N,d) for d in range(-N,N+1))-2*(N+1)
    return sum(units[:r])          # (Q_u+Q_v)/2 with both families equal
def deficits(n,P):
    N=n-1; cu={};cv={}
    for x,y in P: cu[x-y]=cu.get(x-y,0)+1; cv[x+y-N]=cv.get(x+y-N,0)+1
    D=[d for d in range(-N,N+1) for _ in range(cap(N,d)-cu.get(d,0))]
    E=[e for e in range(-N,N+1) for _ in range(cap(N,e)-cv.get(e,0))]
    assert all(cap(N,d)>=cu.get(d,0) for d in cu)
    return D,E
if __name__=="__main__":
    print(" n   Gamma_full   max LHS   Gamma/N^3  max/N^3  Gamma/max")
    for n in [10,20,50,100,400,2000]:
        N=n-1; g=gamma(N); m=maxlhs(N)
        print(f"{n:5d} {float(g):12.0f} {m:10d} {float(g)/N**3:8.4f} {m/N**3:8.4f} {float(g)/m:8.4f}")
    path=sys.argv[1] if len(sys.argv)>1 else None
    if path:
        lines=open(path,encoding='latin-1').read().split()
        bysize={}
        for l in lines:
            n=(len(l)-1)//2
            if n in (10,20,30,40,46,52) and n not in bysize: bysize[n]=l
        for n,l in sorted(bysize.items()):
            P=[(A.index(l[1+i]),i//2) for i in range(2*n)]
            D,E=deficits(n,P)
            lhs=F(sum(d*d for d in D)+sum(e*e for e in E),2)
            print(f"config n={n} class {l[0]}: |D|={len(D)} |E|={len(E)} LHS={float(lhs):.1f} Gamma={float(gamma(n-1)):.1f} equal={lhs==gamma(n-1)}  RMS|deficit|/N={float((2*lhs/(len(D)+len(E)))**0.5)/(n-1):.3f}")
