# SKEPTIC T016: independent audit of Intuitionist T013 Lemma A (steps c,d,e)
import math, numpy as np
from scipy.optimize import minimize_scalar
from math import comb
L3=math.log(3); L2=math.log(2)
def I_formula(b): return b*L2+(b-1)*math.log(b-1)-b*math.log(b)
def I_legendre(b):
    # Geom(1/2) on {1,2,..}: E e^{lam a} = (e^lam/2)/(1-e^lam/2), lam<ln2
    f=lambda lam: -(lam*b-math.log((math.exp(lam)/2)/(1-math.exp(lam)/2)))
    r=minimize_scalar(f,bounds=(-30,L2-1e-12),method='bounded',options={'xatol':1e-14})
    return -r.fun
b0=math.log2(3)
print("1) I(log2 3): formula %.6f  Legendre %.6f"%(I_formula(b0),I_legendre(b0)))
# Chernoff sanity: exact P(A_n<=beta n) vs exp(-n I)
for n in (20,40,80):
    A=int(b0*n); p=sum(comb(s-1,n-1)*2.0**-s for s in range(n,A+1))
    print("   n=%d P(A_n<=%d)=%.3e  bound e^{-nI}=%.3e ok=%s"%(n,A,p,math.exp(-n*I_formula(A/n)),p<=math.exp(-n*I_formula(A/n))))
def c0(al):
    best=(0,None)
    for th in np.linspace(0.01,0.999,20000):
        beta=b0+(al*al-1)*L3/(th*L2)
        if beta>=2: continue
        e=min(1-th*math.log(2,3), th*I_formula(beta)/L3, 1+al-al*al-th)
        if e>best[0]: best=(e,th)
    return best
print("2) c0(alpha) (my optimisation):")
for al in (1.0000001,1.01,1.02,1.05,1.08):
    e,th=c0(al); print("   alpha=%.4f c0=%.5f theta=%.4f"%(al,e,th))
J=I_formula(b0)/L3; print("   closed form c0(1+)=%.5f"%(J/(1+J)))
# 3) residue-class claim, n=5, all odd N<2^22
K=22; Nmax=1<<K
cls={}
bad=0; cnt=0
for N in range(1,Nmax,2):
    v=[];m=N;tot=0
    for _ in range(5):
        t=3*m+1;a=(t&-t).bit_length()-1;v.append(a);m=t>>a;tot+=a
    if tot+1>K: continue
    cnt+=1
    key=tuple(v); r=N%(1<<(tot+1))
    if key in cls:
        if cls[key]!=r: bad+=1
    else: cls[key]=r
print("3) n=5, odd N<2^22 with |v|+1<=22: %d N, %d vectors, %d failures; #vectors with |v|=s equals C(s-1,4)? %s"%(
    cnt,len(cls),bad, all(sum(1 for k in cls if sum(k)==s)==comb(s-1,4) for s in range(5,22))))
