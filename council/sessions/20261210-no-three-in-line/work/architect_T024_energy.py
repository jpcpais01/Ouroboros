"""ARCHITECT T024: additive energy E(S)/|S|^3 of Z^2 2n-solutions (Flammenkamp 1997 database) vs random 2-regular sets,
vs structured 2-regular sets (union of two affine permutations mod n; union of two modular hyperbolas mod p).
Tests whether VISIONARY's structured/unstructured split (Part A: no-three => E=o(|S|^3)) separates anything in Z^2:
if Z solutions already sit at random-level energy, Part B carries the whole Target.
Usage: python3 -I architect_T024_energy.py /path/to/known_solutions"""
import sys, random
import numpy as np
AL="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&@?!()[]<>{}=*+|-/~^_:;,."
def decode(l):
    n=(len(l)-1)//2
    return n,[(AL.index(l[1+i]),i//2) for i in range(2*n)]
def energy(n,P):
    H=np.zeros((2*n-1,2*n-1),dtype=np.int64)
    A=np.array(P)
    sx=(A[:,0][:,None]+A[:,0][None,:]).ravel(); sy=(A[:,1][:,None]+A[:,1][None,:]).ravel()
    np.add.at(H,(sx,sy),1)
    return int((H*H).sum())/len(P)**3
def random2reg(n,rng):
    while True:
        s=list(range(n)); t=list(range(n)); rng.shuffle(s); rng.shuffle(t)
        if all(s[y]!=t[y] for y in range(n)): return [(s[y],y) for y in range(n)]+[(t[y],y) for y in range(n)]
def affine_pair(n,rng):
    from math import gcd
    while True:
        a1,a2=rng.randrange(1,n),rng.randrange(1,n); b1,b2=rng.randrange(n),rng.randrange(n)
        if gcd(a1,n)==1 and gcd(a2,n)==1:
            P=[(x,(a1*x+b1)%n) for x in range(n)]+[(x,(a2*x+b2)%n) for x in range(n)]
            if len(set(P))==2*n: return P
def hyper_pair(p,rng):
    k1,k2=rng.sample(range(1,p),2)
    return [(x-1,(k1*pow(x,-1,p))%p-1) for x in range(1,p)]+[(x-1,(k2*pow(x,-1,p))%p-1) for x in range(1,p)]
lines=open(sys.argv[1],encoding='latin-1').read().split()
by={}
for l in lines:
    n,P=decode(l); by.setdefault(n,[]).append(P)
rng=random.Random(24)
print(" n  #sol | E/m^3 sol (mean,max) | random 2-reg (mean of 20) | affine pair (mean of 20) | hyperbola pair p=n+1 if prime")
for n in [10,16,20,24,28,32,36,40,46,52]:
    if n not in by: continue
    sols=by[n][:40]; es=[energy(n,P) for P in sols]
    er=np.mean([energy(n,random2reg(n,rng)) for _ in range(20)])
    ea=np.mean([energy(n,affine_pair(n,rng)) for _ in range(20)])
    p=n+1; isp=all(p%q for q in range(2,int(p**.5)+1))
    eh=f"{np.mean([energy(n,hyper_pair(p,rng)) for _ in range(20)]):.4f}" if isp else "  -  "
    print(f"{n:3d} {len(sols):4d} | {np.mean(es):.4f} {max(es):.4f} | {er:.4f} | {ea:.4f} | {eh}")
