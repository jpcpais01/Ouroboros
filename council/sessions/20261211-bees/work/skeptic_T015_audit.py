"""Skeptic T015 audit of Craftsman T012/T015: (1) re-derive Thm1 numerics, (2) alt cost (n-runs) law, (3) Palmer data confounds.
Run: python3 -I skeptic_T015_audit.py  (needs /tmp/bz/z1/as.xlsx from Zenodo 13736476)"""
import numpy as np, pandas as pd
from scipy.special import erf
from scipy.optimize import brentq
h=lambda u: erf(np.exp(u)/np.sqrt(2)); psi=lambda u: np.sqrt(2/np.pi)*np.exp(u-np.exp(2*u)/2)
# --- (1) Thm1 verify by independent brute force, general cost families c(sigma)
w=0.5; s0=np.radians(7); smax=np.pi/np.sqrt(3)
def best(d,cost,n=200001):
    sg=np.exp(np.linspace(np.log(s0),np.log(smax),n)); f=erf(w/(np.sqrt(2)*d*sg))-cost(sg); j=np.argmax(f); return sg[j]
lam=0.08
logc=lambda s: lam*np.log(smax/s)
ub=brentq(lambda u:psi(u)-lam,0,5); kap=np.exp(-ub)
print('(1) log cost: sigma*(d) brute vs max(s0,kappa w/d) (capped at smax):')
for d in (0.15,0.3,0.6,1.0,2.0,4.0,8.0):
    print('  d=%4.2f brute %.5f closed %.5f'%(d,best(d,logc),min(smax,max(s0,kap*w/d))))
print('  d below kappa*w/smax=%.3f km: sigma*=smax (no information), omitted in Thm1 as stated'%(kap*w/smax))
# --- (2) cost = lambda2 * n, n = (sigma1/sigma)^2 runs averaged
sig1=np.radians(20.)
for lam2 in (0.02,0.05):
    cost=lambda s: lam2*(sig1/s)**2
    ds=np.array([0.1,0.2,0.3,0.5,0.8,1.2,2.0,3.0]); sg=np.array([best(d,cost) for d in ds])
    print('(2) cost ~ n runs, lam2=%.2f: sigma*(deg)'%lam2,np.round(np.degrees(sg),1),' local exponents',np.round(-np.diff(np.log(sg))/np.diff(np.log(ds)),2))
# --- (3) Palmer data
x=pd.read_excel('/tmp/bz/z1/as.xlsx',sheet_name=None)
a=x['2017'][['site','decoder','duration.seconds','dur.SD','angle','angle.sd','azimuth','angle.azimuth']].copy(); a.columns=['site','dec','T','Tsd','ang','asd','az','azang']; a['yr']=17
b=x['2016'][['site','decoder','duration.seconds','dur.sd','angle','angle.sd','azimuth','angle.az']].copy(); b.columns=['site','dec','T','Tsd','ang','asd','az','azang']; b['yr']=16
D=pd.concat([a,b]).dropna(subset=['T','asd']); D=D[(D['T']>0.4)&(D['T']<6)&(D.asd>0)]
lT=np.log(D['T']); lA=np.log(D.asd)
print('(3) n=%d pooled slope %.3f'%(len(D),np.polyfit(lT,lA,1)[0]))
# fixed effects within site / within decoder
def fe_slope(g):
    X=pd.DataFrame({'lT':lT,'lA':lA,'g':D[g].values}); X['lT']-=X.groupby('g').lT.transform('mean'); X['lA']-=X.groupby('g').lA.transform('mean'); return (X.lT*X.lA).sum()/(X.lT**2).sum()
print('   within-site FE slope %.3f ; within-decoder FE slope %.3f'%(fe_slope('site'),fe_slope('dec')))
print('   decoders:',D.groupby('dec').asd.agg(['count','median']).to_dict())
print('   site-level: corr(mean log T, mean log asd) over sites ->',end=' ')
s=D.assign(lT=lT,lA=lA).groupby('site')[['lT','lA']].mean(); print(round(s.corr().iloc[0,1],3),' between-site slope %.3f (n=%d sites)'%(np.polyfit(s.lT,s.lA,1)[0],len(s)))
# gravity confound: angle between dance direction and vertical
th=np.radians(D.ang.fillna(0)); D['vert']=np.abs(np.cos(th)) # 1 = vertical dance, 0 = horizontal
print('   mean |cos(angle)| (verticality) T<1: %.3f, T>2.5: %.3f'%(D[D['T']<1].vert.mean(),D[D['T']>2.5].vert.mean()))
for lo,hi in ((0,.5),(.5,1.01)):
    q=D[(D.vert>=lo)&(D.vert<hi)]; print('   verticality %.1f-%.1f: n=%d slope %.3f'%(lo,hi,len(q),np.polyfit(np.log(q['T']),np.log(q.asd),1)[0]))
# does the sd itself depend on how many runs? proxy: number of runs ~ unknown. T vs Tsd/T noise: errors-in-variables
print('   dur CV median %.2f ; if T noisy slope attenuated by ~%.2f (reliability)'%((D.Tsd/D['T']).median(), 1/(1+0.2**2)))
# crude measurement-jitter reading of A: sigma^2 = s0^2+(A/T)^2 ; path length = v T ; positional jitter s = A_rad * v
for v in (0.5,1.0,1.5,2.0):
    print('   A=5.0 deg*s -> tracking/reading jitter s = %.2f mm if waggle-run speed %.1f cm/s'%(np.radians(5.0)*v*10,v))
