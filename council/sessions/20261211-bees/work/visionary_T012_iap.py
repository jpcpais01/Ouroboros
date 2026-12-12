# Pedigree overlap (MRCA / IAP) times in a haplodiploid Wright-Fisher population
import numpy as np, sys
rng=np.random.default_rng(1)
def run(N,rng):
    # gens back; each gen N females, N males. female: mother (F), father (M). male: mother (F).
    # forward simulate parents; track ancestor sets via bitsets as python ints is heavy; use "descendant" propagation backwards from present:
    # present individual = one female 0 and one female 1: find first gen where ancestor sets of female0 contains ... use IAP: gen g back where set of ancestors (any sex) of a single female
    # includes every gen-g individual that has any present descendants (here: a union over whole present gen). Do whole-present-gen forward descendants instead.
    T=0
    # generation 0 = present. parents arrays for each gen (built lazily going back)
    # reach[g] = boolean arrays: individuals in gen g that are ancestors of at least one present
    # use two present individuals' (female 0) ancestors A, and union-of-all U ; IAP when A==U
    A_f=np.zeros(N,bool);A_m=np.zeros(N,bool);A_f[0]=True
    U_f=np.ones(N,bool);U_m=np.ones(N,bool)
    first=None
    for g in range(1,400):
        mf=rng.integers(0,N,N); fm=rng.integers(0,N,N)   # mother of each female, father of each female
        mm=rng.integers(0,N,N)                            # mother of each male
        def up(f,m):
            nf=np.zeros(N,bool);nm=np.zeros(N,bool)
            nf[mf[f]]=True; nm[fm[f]]=True; nf[mm[m]]=True
            return nf,nm
        A_f,A_m=up(A_f,A_m); U_f,U_m=up(U_f,U_m)
        if first is None and (A_f&U_f).sum()+(A_m&U_m).sum()>0 and False: pass
        if (A_f==U_f).all() and (A_m==U_m).all(): return g
    return None
for N in [100,300,1000,3000,10000,30000]:
    ts=[run(N,rng) for _ in range(40)]
    print(N,np.mean(ts),np.mean(ts)/np.log(N), 1/np.log((1+5**.5)/2))
