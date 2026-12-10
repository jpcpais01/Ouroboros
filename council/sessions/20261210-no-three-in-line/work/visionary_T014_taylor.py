# VISIONARY T014: where does a solution "pay" for the missing triples?
# Write 1_S = u + f, u = 2/n (f has zero row and column sums for a 2-regular S).
# For the non-axis collinear-triple form T(h)=sum_{collinear {p,q,r}} h(p)h(q)h(r):
#   T(1_S) = E + Lin + Quad + Cub,  E=T(u), Lin=u^2 sum_g c(g) f(g), Quad=u sum_{p<q} w(p,q) f(p)f(q), Cub=T(f)
# c(g)=#non-axis grid triples containing g, w(p,q)=#grid points on line pq besides p,q.
# For a no-three-in-line S: E + Lin + Quad + Cub = 0 exactly.  Which term cancels E?
# usage: python3 visionary_T014_taylor.py n [nrand] [satfile.npy]
import sys, math, numpy as np
here=__file__.rsplit('/',1)[0]
n=int(sys.argv[1]); NR=int(sys.argv[2]) if len(sys.argv)>2 else 1000
rng=np.random.default_rng(7)
idx=lambda x,y:x*n+y
# enumerate maximal non-axis lines, and their triples / pairs
tri=[]; pw={}
for a in range(1,n):
    for b in range(-(n-1),n):
        if b==0 or math.gcd(a,b)!=1: continue
        for x in range(n):
            for y in range(n):
                if 0<=x-a<n and 0<=y-b<n: continue
                L=[]; X,Y=x,y
                while 0<=X<n and 0<=Y<n: L.append(idx(X,Y)); X+=a; Y+=b
                k=len(L)
                if k>=3:
                    for i in range(k):
                        for j in range(i+1,k):
                            for l in range(j+1,k): tri.append((L[i],L[j],L[l]))
                if k>=2:
                    for i in range(k):
                        for j in range(i+1,k): pw[(L[i],L[j])]=k-2
tri=np.array(tri); P=np.array(list(pw.keys())); W=np.array(list(pw.values()),float)
N=n*n; u=2/n
c=np.bincount(tri.ravel(),minlength=N).astype(float)
E=len(tri)*u**3
def decomp(S):
    h=np.zeros(N); h[[idx(x,y) for x,y in S]]=1; f=h-u
    Lin=u*u*(c*f).sum(); Quad=u*(W*f[P[:,0]]*f[P[:,1]]).sum(); Cub=(f[tri[:,0]]*f[tri[:,1]]*f[tri[:,2]]).sum()
    T=(h[tri[:,0]]*h[tri[:,1]]*h[tri[:,2]]).sum()
    return np.array([T,Lin,Quad,Cub])
def rand2reg():
    while True:
        cols=rng.permutation(np.repeat(np.arange(n),2)); rows=np.repeat(np.arange(n),2)
        cells=set(zip(cols.tolist(),rows.tolist()))
        if len(cells)==2*n: return list(cells)
if len(sys.argv)>3: sols=np.load(sys.argv[3]); tag='SAT (non-uniform)'
else: sols=np.fromfile(f"{here}/visionary_T014_vsol_{n}.bin",dtype=np.uint8).reshape(-1,2*n,2).astype(int); tag='all solutions'
Ds=np.array([decomp(S) for S in sols]); Dr=np.array([decomp(rand2reg()) for _ in range(NR)])
assert np.allclose(Ds[:,0],0)
chk=E+Ds[:,1]+Ds[:,2]+Ds[:,3]
print(f"n={n}: E=T(u)={E:.3f}  ({tag}: {len(sols)}, random: {NR}); identity residual max {abs(chk).max():.1e}")
print("            T(1_S)      Lin/E          Quad/E          Cub/E      (mean +- sd)")
for nm,D in (("solutions",Ds),("random",Dr)):
    print(f"  {nm:10s} {D[:,0].mean():7.2f}   "+"   ".join(f"{(D[:,k]/E).mean():+.3f}+-{(D[:,k]/E).std():.3f}" for k in (1,2,3)))
