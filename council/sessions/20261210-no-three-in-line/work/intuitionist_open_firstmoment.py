# Naive first-moment comparison: log(#candidates) vs expected number of collinear triples (Poisson heuristic),
# for the general class and for the mirror class ort1 (folded model, exact triple probabilities).
import math, itertools, sys
sys.path.insert(0,'.')
from intuitionist_open_symsat import lines
def a001499(n):
    a=[1,0,1]
    for m in range(3,n+1): a.append(m*(m-1)//2*(2*a[m-1]+(m-1)*a[m-2]))
    return a[n]
def general(n):
    E=0.0
    for L in lines(n):
        if L[0][0]==L[1][0] or L[0][1]==L[1][1]: continue
        k=len(L); E+=math.comb(k,3)*(2/n)**3
    return math.log(a001499(n)),E
def ort1(n):
    k=n//2; W=range(1,n,2); E=0.0
    for y1,y2,y3 in itertools.combinations(range(n),3):
        p,q=y2-y1,y3-y2; bad=0
        for w1 in W:
            for w3 in W:
                for t in {w1*q+w3*p, abs(w1*q-w3*p)}:
                    if t%(p+q)==0 and (t//(p+q))%2==1 and t//(p+q)<=n-1: bad+=1
        E+=bad/k**3
    logcount=math.lgamma(n+1)-k*math.log(2)   # assignments with each value used exactly twice
    return logcount,E
print(' n | general: log#cand  E[triples]  ratio | ort1: log#cand  E[triples]  ratio')
for n in range(8,62,4):
    g=general(n); o=ort1(n) if n<=40 else (float('nan'),float('nan'))
    print(f'{n:3d} | {g[0]:9.1f} {g[1]:10.1f} {g[1]/g[0]:6.2f} | {o[0]:9.1f} {o[1]:10.1f} {o[1]/o[0]:6.2f}',flush=True)
