# Heuristic check: expected number of primitive cycles of type (K,m) with reduced denominator exactly b
#   E = (#words with D/b | S(w)) / K  ~  C(K,m) * (phi-ish) / (K * |D|/b)
# versus the observed count (complete when b*X*(K,m) <= N_b of the search).
import sys, math
from collections import Counter
plan={}
for l in open(sys.argv[1]):
    b,s,N=map(int,l.split()[:3]); plan[(b,s)]=N
cnt=Counter()
for l in open(sys.argv[2]):
    p=l.split()
    if p[0]!='C' or p[7]!='1': continue
    b,s,n0,K,m=map(int,p[1:6]); cnt[(b,s,K,m)]+=1
def Xs(K,m):
    d=K*math.log(2)-m*math.log(3)
    return (1/(3*(math.exp(d/m)-1)) if d>0 else 1/(3*(1-math.exp(d/m)))), d
print(" b  sign  K   m   observed  expected   (complete?)   X*   C(K,m)/(K|D|/b)")
rows=[]
for (b,s,K,m),c in cnt.items():
    if b==1 or K<15: continue
    X,d=Xs(K,m); D=abs(2**K-3**m)
    E=math.comb(K,m)*b/(K*D)
    complete = b*X<=plan[(b,s)]
    rows.append((K,m,b,s,c,E,complete,X))
for K,m,b,s,c,E,comp,X in sorted(rows):
    print(f"{b:5d} {s:+d} {K:4d} {m:4d} {c:6d} {E:10.3g}   {str(comp):5s}  {X:9.1f}")
