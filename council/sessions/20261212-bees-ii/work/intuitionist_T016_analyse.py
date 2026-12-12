"""Combine MC first-moment curves and exact pedigree runs. Prints t2(N) (E#bad=1, log-interp), and comparison to T_IAP sims."""
import json, glob, math, numpy as np, sys
phi=(1+5**.5)/2; rho=0.564540; c2=1/math.log(phi)+1/math.log(1/rho)
def curve(fn):
    d=json.load(open(fn)); N=d['Nn']; M=d['Mn']; n=d['F']['n']
    T=max(max(map(int,d['F']['hist'])),max(map(int,d['M']['hist'])))
    E=[];hits=[]
    for t in range(1,T+1):
        hF=d['F']['hist'].get(str(t),0); hM=d['M']['hist'].get(str(t),0)
        E.append(N*hF/n+M*hM/n); hits.append(hF+hM)
    return N,M,np.array(E),np.array(hits),d
def cross(E,level,hits=None):
    # last t with E>=level (E decreasing in tail); interpolate log E linearly between t and t+1; t is 1-based
    idx=max(i for i in range(len(E)) if E[i]>=level)
    if idx+1>=len(E): return float('nan')
    a,b=math.log(E[idx]),math.log(E[idx+1]) if E[idx+1]>0 else None
    if b is None: return float('nan')
    return (idx+1)+(a-math.log(level))/(a-b)
rows=[]
for fn in sorted(glob.glob('data/intuitionist_T016_mc_N*_r1.json'),key=lambda s:int(s.split('_N')[1].split('_')[0])):
    N,M,E,hits,d=curve(fn)
    t1=cross(E,1.0); th=cross(E,math.log(2))
    ped=glob.glob('data/intuitionist_T016_ped_N%d_r1.json'%N)
    ps=json.load(open(ped[0])) if ped else None
    row=dict(N=N,t2=t1,t2_ln2=th,c2lnN=c2*math.log(N),log_phi_N=math.log(N)/math.log(phi))
    if ps:
        T=np.array(ps['T']); row.update(Tmean=T.mean(),Tse=T.std()/math.sqrt(len(T)),Tmed=float(np.median(T)),reps=len(T))
        # P(T>t) empirical vs min(1,E) and 1-exp(-E)
        cmp=[]
        for t in range(int(T.min())-2,int(T.max())+2):
            if 1<=t<=len(E): cmp.append((t,float((T>t).mean()),float(min(1,E[t-1])),float(1-math.exp(-E[t-1]))))
        row['cmp']=cmp
        mb=np.array(ps['meanbad']); row['meanbad_vs_E']=[(t,float(mb[t-1]),float(E[t-1])) for t in (5,10,15,20,25) if t<=len(mb) and t<=len(E)]
    # tail ratio
    ts=[t for t in range(len(E)-1) if hits[t+1]>=200 and E[t]<0.3*E[0]]
    row['tail_ratio']=float(np.exp(np.mean([math.log(E[t+1]/E[t]) for t in ts]))) if ts else None
    rows.append(row)
for r in rows:
    print("N=%d  t2(E=1)=%.2f  t2(E=ln2)=%.2f  log_phi N=%.2f  c2 lnN=%.2f   t2-log_phi N=%.2f  tail ratio=%s"%(r['N'],r['t2'],r['t2_ln2'],r['log_phi_N'],r['c2lnN'],r['t2']-r['log_phi_N'],r['tail_ratio']))
    if 'Tmean' in r:
        print("     exact pedigree T_IAP: mean %.2f +- %.2f, median %.1f (reps %d)"%(r['Tmean'],r['Tse'],r['Tmed'],r['reps']))
        print("     t, P_emp(T>t), min(1,E#bad), 1-exp(-E#bad):",[(t,round(a,3),round(b,3),round(c,3)) for t,a,b,c in r['cmp'] if 0<b<=1.01 or a>0])
        print("     mean #bad(t) in pedigrees vs exact-chain E#bad(t):",[(t,round(a,2),round(b,2)) for t,a,b in r['meanbad_vs_E']])
json.dump(rows,open('data/intuitionist_T016_analysis.json','w'))
