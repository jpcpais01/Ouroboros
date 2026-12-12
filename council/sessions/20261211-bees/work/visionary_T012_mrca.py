import numpy as np
rng=np.random.default_rng(2)
def run(N):
    # D_f[i,:]: which present individuals (females then males, 2N cols) descend from female i of gen g; same D_m
    D_f=np.zeros((N,2*N),bool);D_m=np.zeros((N,2*N),bool)
    D_f[np.arange(N),np.arange(N)]=True; D_m[np.arange(N),N+np.arange(N)]=True
    # D_f of present gen: individuals "descend" from themselves
    for g in range(1,300):
        mf=rng.integers(0,N,N);fm=rng.integers(0,N,N);mm=rng.integers(0,N,N)
        nf=np.zeros_like(D_f);nm=np.zeros_like(D_m)
        for i in range(N):
            nf[mf[i]]|=D_f[i]; nm[fm[i]]|=D_f[i]; nf[mm[i]]|=D_m[i]
        D_f,D_m=nf,nm
        full=(D_f.all(1).any() or D_m.all(1).any())
        if full: return g
for N in [100,200,400,800,1600]:
    ts=[run(N) for _ in range(12)]
    print(N,np.mean(ts),np.mean(ts)/np.log(N))
