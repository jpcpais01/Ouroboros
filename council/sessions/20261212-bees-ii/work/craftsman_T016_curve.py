# t1(N) on a log grid N=10^2 .. 10^100 (W-hybrid method; valid for N >~ 1e4, validated against exact DP at N<=1e3)
import numpy as np, math, sys, json
from multiprocessing import Pool
from craftsman_T016_firstmoment import lnP, phi
d=np.load('craftsman_T016_tabF.npy'); wgrid=d[:,0]; tabF=d[:,1:]; tabM=np.load('craftsman_T016_tabM.npy')[:,1:]
DELTA=0.003
def lS(N,t):
    return math.log(N)+np.logaddexp(lnP(N,t,tabF,wgrid,DELTA),lnP(N,t,tabM,wgrid,DELTA))
def t1(N):
    lo=int(0.6*math.log(N)/math.log(phi)); hi=int(math.log(N)/math.log(phi))+8
    cache={}
    def f(t):
        if t not in cache: cache[t]=lS(N,t)
        return cache[t]
    while f(lo)>0: lo=int(lo*0.8)
    while f(hi)<0: hi+=5
    while hi-lo>1:
        m=(lo+hi)//2
        if f(m)>0: hi=m
        else: lo=m
    la,lb=f(lo),f(hi)
    return lo+(0-la)/(lb-la),la,lb
if __name__=="__main__":
    exps=[2,3,4,5,6,7,8,9,10,12,15,20,25,30,40,50,60,70,80,90,100]
    Ns=[10.0**e for e in exps]
    with Pool(4) as p: res=p.map(t1,Ns)
    out=[]
    for e,N,(t,la,lb) in zip(exps,Ns,res):
        print(f"N=1e{e} t1={t:.3f} offset={t-math.log(N)/math.log(phi):.3f}",flush=True)
        out.append(dict(e=e,t1=t,off=t-math.log(N)/math.log(phi)))
    json.dump(out,open('craftsman_T016_t1_curve.json','w'))
