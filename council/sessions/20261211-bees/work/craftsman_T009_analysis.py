import json, numpy as np
from math import gcd
o=json.load(open('craftsman_T009_scan.json'))
best={}
for d in o:
    k=d['nw']-d['nd']
    if k==0: continue
    key=(d['nw'],d['nd'])
    if key not in best or d['gamma']<best[key]['gamma']: best[key]=d
rows=[]
for (nw,nd),d in sorted(best.items()):
    k=nw-nd; rho=k/nw
    rows.append((nw,nd,k,rho,nw/nd,(d['n5']/2),d['gamma'],d['oth']))
rows=np.array(rows)
# defect-count test: min-energy configuration, pairs per seam vs k
ok=[(r[2],r[5]) for r in rows]
exact=[r for r in rows if abs(r[5]-r[2])<1e-9 and r[7]==0]
print('configs',len(rows),'exact n5/seam==k:',len(exact))
bad=[(int(r[0]),int(r[1]),'r=%.3f'%r[4],'k',int(r[2]),'n5/seam',r[5],'oth',int(r[7])) for r in rows if not(abs(r[5]-r[2])<1e-9 and r[7]==0)]
print('non-exact',bad)
# seeds: fraction of runs with n5/seam == k
cnt=0;tot=0;mism=[]
for d in o:
    k=d['nw']-d['nd']
    if k==0: continue
    tot+=1
    if d['n5']/2==k and d['oth']==0: cnt+=1
    else: mism.append((d['nw'],d['nd'],d['seed'],d['n5']/2))
print('all runs',tot,'exact',cnt)
# Read-Shockley: fit gamma = rho(A - B ln rho) for clean exact configs with rho<=0.3
sel=np.array([r for r in exact if r[3]<=0.3])
rho=sel[:,3]; g=sel[:,6]
X=np.vstack([np.ones_like(rho),-np.log(rho)]).T
coef,res,_,_=np.linalg.lstsq(X,g/rho,rcond=None)
pred=rho*(X@coef)
print('Read-Shockley fit  gamma=rho(A-B ln rho): A=%.4f B=%.4f  rms rel resid %.3f  n=%d'%(coef[0],coef[1],np.sqrt(np.mean(((g-pred)/g)**2)),len(sel)))
# linear fit for comparison
c1=np.polyfit(rho,g,1); print('linear gamma=c0+c1*rho',c1,'rms rel %.3f'%np.sqrt(np.mean(((g-np.polyval(c1,rho))/g)**2)))
# pure power
pw=np.polyfit(np.log(rho),np.log(g),1); print('power law gamma~rho^p: p=%.3f rms rel %.3f'%(pw[0],np.sqrt(np.mean(((g-np.exp(np.polyval(pw,np.log(rho))))/g)**2))))
# cusp test: smooth fit on points with simple-ish rho, residual at others
from fractions import Fraction
simple=lambda r:Fraction(r).limit_denominator(60).denominator<=6
S=np.array([simple(r) for r in rho])
print('simple rho (den<=6):',sorted(set(np.round(rho[S],3))))
# fit smooth cubic in rho to non-simple points, check simple points
cf=np.polyfit(rho[~S],g[~S],3)
res=(g-np.polyval(cf,rho))/g
print('residual rel at simple rho: ',np.round(res[S],3))
print('residual rel at generic rho: ',np.round(res[~S],3))
# gamma at r=6/5 across M
for M,nd in ((12,10),(18,15),(24,20),(36,30)):
    d=best[(M,nd)]; print('6:5 M=%d gamma %.4f n5/seam %d'%(M,d['gamma'],d['n5']/2))
# vs rho collapse across M at same rho
for M in (12,18,24,36):
    print(M,[(int(r[2]),round(r[6],4)) for r in rows if r[0]==M][:6])
np.save('craftsman_T009_rows.npy',rows)
