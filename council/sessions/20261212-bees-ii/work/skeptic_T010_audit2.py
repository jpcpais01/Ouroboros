import numpy as np, math, mpmath as mp
mp.mp.dps=40
phi=(1+mp.sqrt(5))/2
def a_of(s,r,s0max=mp.mpf('1e-15')):
    s=mp.mpf(s); r=mp.mpf(r); s0=s; k=0
    while s0>s0max: s0/=phi; k+=1
    aF=s0; aM=s0/(r*phi)
    for _ in range(k):
        eF=mp.expm1(aF); eM=mp.expm1(aM); aF,aM=eF+r*eM,eF/r
    return aF
for r in (1,2):
    for s in (0.5,0.75,1.0):
        print(r,s,[float(mp.e**a_of(s,r,m)) for m in (mp.mpf('1e-9'),mp.mpf('1e-15'),mp.mpf('1e-25'))])
rng=np.random.default_rng(7)
r=1.0
for K in (10,14,18):
  vals={0.5:[],0.75:[],1.0:[]}
  for rep in range(5):
    n=400000
    F=np.ones(n,dtype=np.int64); M=np.zeros(n,dtype=np.int64)
    for k in range(K):
        F,M=rng.poisson(F+M/r), rng.poisson(r*F)
    W=(F+M/(r*float(phi)))/float(phi)**K
    for s in vals: vals[s].append(np.exp(s*W).mean())
  print("K",K,{s:np.round(v,3).tolist() for s,v in vals.items()})
