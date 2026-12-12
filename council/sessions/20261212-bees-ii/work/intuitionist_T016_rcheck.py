import json, math, numpy as np
phi=(1+5**.5)/2; lp=math.log(phi)
rhos={0.25:0.576063,1:0.564540,4:0.565029}
for r in (0.25,4):
    d=json.load(open('data/intuitionist_T016_mc_N1000_r%s.json'%r)); N=d['Nn'];M=d['Mn'];n=d['F']['n']
    T=max(map(int,d['F']['hist']))
    E=np.array([N*d['F']['hist'].get(str(t),0)/n+M*d['M']['hist'].get(str(t),0)/n for t in range(1,T+1)])
    idx=max(i for i in range(len(E)) if E[i]>=1); t2=idx+1+(math.log(E[idx])-0)/(math.log(E[idx])-math.log(E[idx+1]))
    ps=json.load(open('data/intuitionist_T016_ped_N1000_r%s.json'%r)); Tm=np.mean(ps['T'])
    rho=rhos[r]; c2=1/lp+1/math.log(1/rho)
    print("r=%g N=%d M=%d: t2=%.2f  exact T_IAP mean %.2f   t2-c2lnN-log_phi lnN=%.2f"%(r,N,M,t2,Tm,t2-c2*math.log(N)-math.log(math.log(N))/lp))
