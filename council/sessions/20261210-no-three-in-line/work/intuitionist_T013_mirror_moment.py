# INTUITIONIST T013: exact first moment for the folded mirror model.
# Model: uniformly random sequence (w_0..w_{n-1}) of odd values 1..n-1, each used exactly twice.
# E = expected number of degenerate row triples (exact); logN = ln(#sequences) = ln(n!) - (n/2) ln 2.
# Poisson heuristic: E[#solutions] ~ exp(logN - E).  Compare with the true labelled counts.
import itertools, math, sys
true={2:1,4:3,6:0,8:2,10:1,12:0,14:0,16:0,18:0,20:0,22:0,24:0,26:2,28:2,30:0,32:0,34:0,36:0}
def moment(n):
    K=n//2; W=[2*j+1 for j in range(K)]
    pd=(2/n)*(2/(n-1))*(2/(n-2)); pe=(2/n)*(1/(n-1))*(2/(n-2))
    # count degenerate value-triples per (p,q) gap pair; count of row triples with gaps (p,q) is n-p-q
    E=0.0
    for p in range(1,n-1):
        for q in range(1,n-p):
            m=n-p-q
            s=0.0
            for w1 in W:
                for w3 in W:
                    A=w1*q; C=w3*p
                    for t in {A+C,abs(A-C)}:
                        if t%(p+q)==0:
                            w2=t//(p+q)
                            if w2%2==1 and 1<=w2<=n-1:
                                k=len({w1,w2,w3})
                                if k==3: s+=pd
                                elif k==2: s+=pe
                                # k==1 impossible (value used twice only)
            # A = B + C and C = A + B are covered: |A-C| = B (p+q) covers B=|A-C| i.e. A=B+C or C=A+B
            E+=m*s
    logN=math.lgamma(n+1)-K*math.log(2)
    return E,logN
print(' n   E_triples  ln#seq   E/ln#   ln(Poisson E#sol)   E#sol(Poisson)   true labelled count')
for n in range(6,int(sys.argv[1])+1,2):
    E,L=moment(n)
    print(f'{n:3d} {E:9.3f} {L:8.3f} {E/L:7.3f} {L-E:12.3f} {math.exp(L-E):16.4g}   {true.get(n,"?")}')
