"""VISIONARY T027: cold-cell profile in the F_2[t] twin (q=2), same quantities as visionary_T027_coldcells.py.
Points (x,y) are pairs of F_2[t] polys of degree < k encoded as ints; 'row' = y.  sigma(x) = number of non-horizontal
F_2(t)-lines through the cell carrying 2 points of S.  Direction of (u,v) != 0 = (u,v)/gcd(u,v) (F_2 has unit 1 only).
Twin solutions: n=16 (T023), n=32 and n=64 (coset search, visionary_T017_twin_coset_k5/k6.out)."""
import ast, math, random
import numpy as np
def pdeg(a): return a.bit_length()-1
def pmod(a,b):
    db=pdeg(b)
    while a and pdeg(a)>=db: a^=b<<(pdeg(a)-db)
    return a
def pgcd(a,b):
    while b: a,b=b,pmod(a,b)
    return a
def pdiv(a,b):
    q=0; db=pdeg(b)
    while a and pdeg(a)>=db:
        s=pdeg(a)-db; q|=1<<s; a^=b<<s
    return q
def secants(n,P):
    inS=set(P); sec=[]; sig={}
    for y0 in range(n):
        for x0 in range(n):
            if (x0,y0) in inS: continue
            seen={}; s=0
            for (ax,ay) in P:
                if ay==y0: continue
                u=ax^x0; v=ay^y0; g=pgcd(u,v) if u else v
                d=(pdiv(u,g),pdiv(v,g))
                if d in seen: s+=1; sec.append((y0*n+x0,seen[d],ay))
                else: seen[d]=ay
            sig[(x0,y0)]=s
    return sig, np.array(sec), inS
def sim_U(n,sec,tau,reps,rng):
    m=int(round(tau*(n-1))); tot=0
    for _ in range(reps):
        perm=rng.permutation(n); R=np.zeros(n,bool); R[perm[:m]]=True
        cov=np.zeros(n*n,bool); live=R[sec[:,1]]&R[sec[:,2]]; cov[sec[live,0]]=True
        unc=(~cov).reshape(n,n).sum(1); tot+=unc[~R].mean()
    return tot/reps
def rand2reg(n,rng):
    while True:
        s=list(range(n)); t=list(range(n)); rng.shuffle(s); rng.shuffle(t)
        if all(s[y]!=t[y] for y in range(n)): return [(s[y],y) for y in range(n)]+[(t[y],y) for y in range(n)]
def profile(n,P,rng):
    sig,sec,inS=secants(n,P); v=np.array(list(sig.values()),float); mu=v.mean(); L=math.log(n)
    o=dict(mu=mu,vm=v.var()/mu,f1=(v<=1).mean(),fL=(v<0.5*L).mean())
    for tau in (0.5,0.75):
        U=sim_U(n,sec,tau,20,rng); o[f'U{tau}']=U; o[f'beta{tau}']=1-math.log(U)/L
        c=-math.log(1-tau*tau)/3; o[f'B{tau}']=2+np.exp(-c*v).sum()/n
    return o
P16=[(0, 0), (0, 8), (1, 4), (1, 12), (2, 6), (2, 14), (3, 2), (3, 10), (4, 6), (4, 14), (5, 2), (5, 10), (6, 0), (6, 8), (7, 4), (7, 12), (8, 5), (8, 15), (9, 1), (9, 11), (10, 1), (10, 11), (11, 5), (11, 15), (12, 3), (12, 9), (13, 7), (13, 13), (14, 7), (14, 13), (15, 3), (15, 9)]
def fromfile(f):
    for line in open(f):
        if line.startswith('FOUND'): return ast.literal_eval(line.split('S=')[1].strip())
if __name__=="__main__":
    here=__file__.rsplit('/',1)[0]; rng=np.random.default_rng(27); prng=random.Random(27)
    sols={16:P16,32:fromfile(f"{here}/visionary_T017_twin_coset_k5.out"),64:fromfile(f"{here}/visionary_T017_twin_coset_k6.out")}
    keys=['mu','vm','f1','fL','U0.5','B0.5','beta0.5','U0.75','B0.75','beta0.75']
    print("n kind "+" ".join(keys))
    for n,P in sols.items():
        assert len(P)==2*n
        for kind,sets in (("twin-sol",[P]),("twin-rnd",[rand2reg(n,prng) for _ in range(3 if n<64 else 1)])):
            res=[profile(n,Q,rng) for Q in sets]
            print(n,kind," ".join(f"{np.mean([r[k] for r in res]):.4g}" for k in keys),flush=True)
