# CRAFTSMAN T027: summarize hyplines output (craftsman_T027_hyplines.out) and fit min-line growth
import re, sys, math
import numpy as np
rows=[]
for ln in open(sys.argv[1]):
    if not ln.startswith('p='): continue
    d={}
    for key,val in re.findall(r'([A-Za-z#()+/\[\]\-=0-9 ]*?)=\s*([-0-9.]+)',ln): pass
    g=lambda pat: float(re.search(pat,ln).group(1))
    p=int(g(r'p=(\d+)'))
    r=dict(p=p,Lmin=g(r'Lmin=(\d+)'),Lmean=g(r'Lmean/p=([\d.]+)')*p,Tmin=g(r'Tmin=(\d+)'),Tmean=g(r'Tmean=([\d.]+)'),
           LadMin=g(r'min\(La\+Ld\)=(\d+)'),otherMin=g(r'minOther=(\d+)'),zeroL=g(r'#L=0:(\d+)'),zeroT=g(r'#T=0:(\d+)'),
           viol=g(r'#viol\(Steps1-2\):(\d+)'),rL=g(r'min L/\[\(Qa-2\)/4\+\(Qd-2\)/4\]=([\d.]+)'),
           rM=g(r'min \(La\+Ld\)/\[same\]=([\d.]+)'),Qmin=g(r'min\(Qa\+Qd\)/p=([\d.]+)'),Qmean=g(r'mean\(Qa\+Qd\)/p=([\d.]+)'))
    rows.append(r)
print("  p | Lmin  Lmin/(p/3)  Lmin/p | Lmean/p | min(La+Ld) /(p/3) | minOther | Tmin  Tmean | min(Qa+Qd)/p mean | minL/bnd min(La+Ld)/bnd | #L=0 #viol")
for r in rows:
    p=r['p']
    print(f"{p:4d} | {r['Lmin']:5.0f} {r['Lmin']/(p/3):6.2f} {r['Lmin']/p:6.3f} | {r['Lmean']/p:6.3f} | {r['LadMin']:4.0f} {r['LadMin']/(p/3):5.2f} | {r['otherMin']:5.0f} | {r['Tmin']:5.0f} {r['Tmean']:7.1f} | {r['Qmin']:.3f} {r['Qmean']:.3f} | {r['rL']:6.3f} {r['rM']:6.3f} | {r['zeroL']:.0f} {r['viol']:.0f}")
big=[r for r in rows if r['p']>=50]
P=np.array([r['p'] for r in big],float); Lm=np.array([r['Lmin'] for r in big]); Lme=np.array([r['Lmean'] for r in big])
for name,y in (('Lmin',Lm),('Lmean',Lme)):
    A=np.vstack([P*np.log(P),P]).T; c,res,_,_=np.linalg.lstsq(A,y,rcond=None)
    print(f"fit {name} = {c[0]:.3f} p ln p + {c[1]:.3f} p   (p>=50, rms {math.sqrt(res[0]/len(P)) if len(res) else 0:.1f})")
    print(f"   power-law slope log({name}) vs log p: {np.polyfit(np.log(P),np.log(y),1)[0]:.3f}")
print("Lmin/Lmean range (p>=50):", min(Lm/Lme).round(3), max(Lm/Lme).round(3), " last:", (Lm/Lme)[-5:].round(3))
print("primes with some pair L=0:", [r['p'] for r in rows if r['zeroL']>0], " T=0:", [r['p'] for r in rows if r['zeroT']>0])
print("total pairs with Step1-2 violation:", sum(r['viol'] for r in rows))
print("min over p>=23 of Lmin/(p/3):", min((r['Lmin']/(r['p']/3),r['p']) for r in rows if r['p']>=23))
print("min over p>=23 of min(La+Ld)/(p/3):", min((r['LadMin']/(r['p']/3),r['p']) for r in rows if r['p']>=23))
print("min over all p of min(La+Ld)/[(Qa-2)/4+(Qd-2)/4]:", min((r['rM'],r['p']) for r in rows if r['rM']<1e8))
