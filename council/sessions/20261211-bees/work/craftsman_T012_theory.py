"""Optimal waggle-dance angular noise sigma_theta(d): theory, checks, data overlay, figures.
Model: hit(d)=erf(w/(sqrt2 d sigma)) * erf(w/(sqrt2 c d)); cost b=ln(sigma_max/sigma) nats; floor sigma>=sigma0.
Per-distance Lagrangian: max_u g(d) h(u) - lam*(u-u_min), h(u)=erf(e^u/sqrt2), u=ln(w/(d sigma))."""
import numpy as np, json
from scipy.special import erf
from scipy.optimize import brentq
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'axes.formatter.min_exponent':3,'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,
 'axes.edgecolor':'#555','axes.labelcolor':'#222','xtick.color':'#444','ytick.color':'#444','axes.grid':True,'grid.color':'#e6e6e6','grid.linewidth':.6,'figure.dpi':150,'savefig.dpi':300})
C=dict(ink='#222',opt='#c2410c',one='#1d4ed8',const='#6b7280',bee='#0f766e',gold='#b8860b')
OUT='figures/'
h=lambda u: erf(np.exp(u)/np.sqrt(2))
psi=lambda u: np.exp(u)*np.sqrt(2/np.pi)*np.exp(-np.exp(2*u)/2)
PSIMAX=np.sqrt(2/(np.pi*np.e))
# ---- parameters (MODEL ASSUMPTIONS, not fits) ----
w=0.5      # km, patch/recruit tolerance (assumed)
c=0.25      # Weber coefficient (data: within-dance CV of T 0.1-0.3)
s0=np.radians(7.0)   # floor
smax=np.pi/np.sqrt(3)  # sd of uniform angle
lam=0.08
def g(d,c=c): return erf(w/(np.sqrt(2)*c*d)) if c>0 else np.ones_like(d)
def optimum(d,lam=lam,c=c,s0=s0):
    """brute-force global optimum per d. returns sigma (rad), u, gave_up flag"""
    sig=np.empty_like(d); gu=np.zeros(len(d),bool)
    for i,di in enumerate(d):
        umin=np.log(w/(di*smax)); umax=np.log(w/(di*s0))
        if umax<=umin: sig[i]=smax; gu[i]=True; continue
        u=np.linspace(umin,umax,4000); gi=g(np.array([di]),c)[0]
        f=gi*h(u)-lam*(u-umin); j=np.argmax(f); sig[i]=w*np.exp(-u[j])/di; gu[i]=(j==0)
    return sig,gu
d=np.logspace(-1.5,1.3,400)   # km
# ---- Theorem 1 (c=0): sigma*=max(s0, kappa w/d) ----
ub=brentq(lambda u:psi(u)-lam,0,5); kappa=np.exp(-ub)
sig1,gu1=optimum(d,c=0.0)
pred1=np.maximum(s0,kappa*w/d)
m=~gu1
print('Thm1: u_b=%.4f kappa=%.4f ; max rel err brute vs closed form (non-giveup) = %.2e; giveup from d=%.2f km'%(ub,kappa,np.max(np.abs(sig1[m]/pred1[m]-1)),d[gu1].min() if gu1.any() else np.nan))
# ---- Theorem 2: p = 1 - s/(e^{2u}-1) ----
sig2,gu2=optimum(d)
u2=np.log(w/(d*sig2))
s_=0
s=lambda d: (2/np.sqrt(np.pi))*(w/(np.sqrt(2)*c*d))*np.exp(-(w/(np.sqrt(2)*c*d))**2)/erf(w/(np.sqrt(2)*c*d))
free=(~gu2)&(sig2>s0*1.001)
p_num=-np.gradient(np.log(sig2),np.log(d))
p_th=1-s(d)/(np.exp(2*u2)-1)
idx=free&np.r_[False,free[:-2],False][:len(d)] if False else free
idx=free.copy(); idx[:2]=idx[-2:]=False
# exclude neighbours of regime change
k=np.where(idx)[0]; ok=np.array([idx[j-1] and idx[j+1] for j in k]); kk=k[ok]
print('Thm2: interior points',len(kk),'max |p_num-p_th|=%.3e (grid-limited)'%np.max(np.abs(p_num[kk]-p_th[kk])))
print('d range interior %.2f-%.2f km; p range %.3f..%.3f'%(d[kk].min(),d[kk].max(),p_th[kk].min(),p_th[kk].max()))
# horizon
print('give-up from d=%.2f km (c=%.2f)'%(d[gu2&(d>0.3)].min() if (gu2&(d>0.3)).any() else np.nan,c))
# inversion: observed p -> lateral reliability (far field s=1)
inv=[]
for p in [0.0,0.2,0.4,0.57,0.8]:
    e2=1+1/(1-p); uu=0.5*np.log(e2); inv.append((p,np.exp(-uu),erf(np.exp(uu)/np.sqrt(2)))); 
print('far-field inversion (p, lateral sd/w, lateral hit prob):',[tuple(np.round(x,3)) for x in inv])
# ---- data ----
D=json.load(open('data/craftsman_T012_data.json'))
bins=D['bins']; Tm=np.array([b['Tmed'] for b in bins]); M=np.array([b['med'] for b in bins]); L=np.array([b['lo95'] for b in bins]); U=np.array([b['hi95'] for b in bins])
from scipy.optimize import least_squares
def model(T,s0_,A): return np.sqrt(s0_**2+(A/T)**2)
r=least_squares(lambda q:(model(Tm,*q)-M)/((U-L)/3.92),[7,5]); s0f,Af=r.x
chi=np.sum(r.fun**2); r0=least_squares(lambda q:(q[0]-M)/((U-L)/3.92),[10]); chi0=np.sum(r0.fun**2)
pp=np.polyfit(np.log(Tm),np.log(M),1)
print('knee fit sigma^2=s0^2+(A/T)^2: s0=%.2f deg A=%.2f deg*s chi2=%.1f (9 dof); const fit %.2f deg chi2=%.1f; powerlaw slope %.3f'%(s0f,Af,chi,r0.x[0],chi0,pp[0]))
# power law slope fixed at p=1 chi2
r1=least_squares(lambda q:(q[0]/Tm-M)/((U-L)/3.92),[8]); print('1/T fit chi2 %.1f'%np.sum(r1.fun**2))
print('Palmer slope (per-dance, site bootstrap):',D['slope'],D['slope_ci'])
TV=[(0.2,15.6*np.sqrt(np.pi/2)),(1.0,6.2*np.sqrt(np.pi/2))]  # MAD->SD(Gaussian assumption), secondhand
p_tv=-np.log(TV[1][1]/TV[0][1])/np.log(5); print('T&V implied exponent',p_tv)
# ---- FIG 1 theory ----
fig,ax=plt.subplots(1,3,figsize=(13.2,4.2),constrained_layout=True)
a=ax[0]; u=np.linspace(-3,2.2,400)
a.plot(u,h(u),color=C['ink'],lw=2,label=r'hit probability $h(u)$'); a.plot(u,psi(u),color=C['opt'],lw=2,label=r"marginal gain $h'(u)$")
a.axhline(lam,color=C['const'],ls='--',lw=1); a.text(-2.95,lam+.025,r'price per nat $\lambda$',color=C['const'],fontsize=9)
a.plot([ub],[lam],'o',color=C['opt'],ms=8,mec='w'); a.annotate(r'$u_*$: spend until gain $=\lambda$',(ub,lam),(0.55,0.42),arrowprops=dict(arrowstyle='-',color='#777'),fontsize=9)
a.axvline(0,color='#bbb',lw=.8); a.text(.03,.62,'peak of marginal gain\n(lateral sd = w)',fontsize=8,color='#666')
a.set_xlabel(r'angular precision  $u=\ln\,(w/(d\,\sigma_\theta))$'); a.set_title('(a) one distance: sigmoid return, linear price',loc='left',fontsize=10); a.legend(frameon=False,loc='center left',fontsize=9); a.set_ylim(0,1.05)
a=ax[1]; deg=np.degrees
a.plot(d,deg(smax)*np.ones_like(d)*np.nan)
a.plot(d,deg(np.where(gu1,np.nan,sig1)),color=C['one'],lw=2.4,label=r'Thm 1: no distance noise  $\sigma=\max(\sigma_0,\kappa w/d)$')
a.plot(d,deg(np.where(gu2,np.nan,sig2)),color=C['opt'],lw=2.4,label=r'Thm 2: with Weber distance noise')
a.plot(d,np.full_like(d,deg(s0)),color=C['const'],lw=1.4,ls='--',label='constant angle (floor)')
dd=d[d>0.4]; a.plot(dd,deg(kappa*w/dd),color=C['one'],lw=1,ls=':')
a.set_xscale('log'); a.set_yscale('log'); a.set_xlim(.05,10); a.set_ylim(2,110); a.set_xlabel('distance d (km)'); a.set_ylabel(r'optimal $\sigma_\theta$ (deg)')
a.set_title('(b) optimal law: 1/d up to a knee, then the floor',loc='left',fontsize=10); a.legend(frameon=False,fontsize=8,loc='lower left')
a.axvline(kappa*w/s0,color='#ccc',lw=.8); a.text(kappa*w/s0*1.08,40,'knee $d_k=\\kappa w/\\sigma_0$\n1/d inside, floor outside',fontsize=8,color='#666')
a=ax[2]
maxerr=0
for lm,col in ((0.03,C['one']),(0.08,C['opt']),(0.2,C['gold'])):
    sg,gu=optimum(d,lam=lm); uu=np.log(w/(d*sg)); fr_=(~gu)&(sg>s0*1.001)
    pn=-np.gradient(np.log(sg),np.log(d)); pt=1-s(d)/(np.exp(2*uu)-1)
    ii=np.where(fr_)[0]; ii=np.array([j for j in ii if 0<j<len(d)-1 and fr_[j-1] and fr_[j+1]])
    if len(ii):
        a.plot(d[ii],pn[ii],'o',color=col,ms=3); a.plot(d[ii],pt[ii],'-',color=col,lw=1.4,label=r'$\lambda$=%.2f  (dots: numerical optimum)'%lm)
        maxerr=max(maxerr,np.max(np.abs(pn[ii]-pt[ii]))); print('lam',lm,'p range',pt[ii].min(),pt[ii].max(),'max err',np.max(np.abs(pn[ii]-pt[ii])))
a.axhline(1,color='#888',lw=1); a.text(0.05,1.01,r'$1/d$ ($p=1$)',fontsize=8,color='#666'); a.axhline(0,color='#888',lw=1,ls='--'); a.text(0.05,.02,'constant angle ($p=0$)',fontsize=8,color='#666')
a.set_xscale('log'); a.set_xlabel('distance d (km)'); a.set_ylabel(r'local exponent  $p=-d\ln\sigma/d\ln d$'); a.set_title('(c) Weber noise bends 1/d: $p=1-s/(e^{2u_*}-1)$',loc='left',fontsize=10); a.legend(frameon=False,fontsize=8,loc='lower left'); a.set_ylim(-.3,1.12)
fig.suptitle('The waggle dance as an optimal angular channel: exact law from the per-distance Lagrangian',x=0.01,ha='left',fontsize=12,fontweight='bold')
for e in ('png','svg'): fig.savefig(OUT+'craftsman_T012_fig1_theory.'+e)
# ---- FIG 2 data ----
fig,ax=plt.subplots(1,2,figsize=(11.5,4.6),constrained_layout=True)
a=ax[0]; Tg=np.logspace(np.log10(.25),np.log10(7),100)
a.errorbar(Tm,M,yerr=[M-L,U-M],fmt='o',color=C['bee'],ms=6,capsize=2,lw=1.2,label='Zenodo 13736476: 3378 dances, median within-dance sd per bin (95% CI, 20 sites)')
a.plot([.5],[D['z2'][0]['med']],'D',color=C['gold'],ms=7,label='Zenodo 10892587, 500 m feeder: median 11.0 deg (n=72 bees)') if False else None
a.plot(Tg,model(Tg,s0f,Af),color=C['bee'],lw=2,label=r'fit $\sqrt{\sigma_0^2+(A/T)^2}$: $\sigma_0$=%.1f$^\circ$, $A$=%.1f$^\circ$ s'%(s0f,Af))
a.plot(Tg,np.full_like(Tg,r0.x[0]),color=C['const'],ls='--',lw=1.4,label=r'constant angle ($\chi^2$=%.0f)'%chi0)
a.plot(Tg,r1.x[0]/Tg,color=C['one'],lw=1.4,label=r'pure $1/T$ ($\chi^2$=%.0f)'%np.sum(r1.fun**2))
a.set_xscale('log'); a.set_yscale('log'); a.set_xlim(.25,7); a.set_ylim(4,50); a.set_xticks([.3,.5,1,2,4,7]); a.set_xticklabels(['0.3','0.5','1','2','4','7']); a.set_yticks([5,7,10,15,25,40]); a.set_yticklabels(['5','7','10','15','25','40']); a.minorticks_off()
a.set_xlabel('waggle-run duration T (s)  [about 1 km per s; proxy for distance]'); a.set_ylabel(r'dance angular scatter $\sigma_\theta$ (deg)')
a.set_title('(a) real scatter sits near the constant-angle end',loc='left',fontsize=10); a.legend(frameon=False,fontsize=7.5,loc='lower left')
a=ax[1]
# lateral spread  d*sigma  (relative), from fit (T as distance)
lat=lambda T,sg: T*np.radians(sg)
a.plot(Tg,lat(Tg,model(Tg,s0f,Af))*1000,color=C['bee'],lw=2.4,label='real bees (knee fit)')
a.plot(Tg,lat(Tg,np.full_like(Tg,r0.x[0]))*1000,color=C['const'],ls='--',lw=1.6,label='constant angle: fan, grows as d')
a.plot(Tg,lat(Tg,r1.x[0]/Tg)*1000,color=C['one'],lw=1.6,label=r'$1/d$: constant width')
a.plot(Tg,lat(Tg,sig1[0]*0+np.degrees(1)*0+0)*0,alpha=0)
a.set_xscale('log'); a.set_yscale('log'); a.set_xticks([.3,.5,1,2,4,7]); a.set_xticklabels(['0.3','0.5','1','2','4','7']); a.minorticks_off(); a.set_xlabel('duration T (s)  (~ distance in km)'); a.set_ylabel('lateral spread of recruits, $d\\,\\sigma_\\theta$ (m)')
a.set_title('(b) recruit landing width: between fan and constant',loc='left',fontsize=10); a.legend(frameon=False,fontsize=8,loc='upper left'); a.set_xlim(.25,7); a.set_ylim(30,1500)
a.text(1.45,70,'Tanner & Visscher 2010 (second-hand):\nSD 19.6 deg at 200 m, 7.8 deg at 1 km\n-> exponent p = 0.57 (steeper than Sussex, p about 0.2)',fontsize=8,color=C['gold'],va='top')
fig.suptitle('Real dances against the optimal-law extremes',x=0.01,ha='left',fontsize=12,fontweight='bold')
for e in ('png','svg'): fig.savefig(OUT+'craftsman_T012_fig2_data.'+e)
# ---- FIG 3 Pareto frontier with the empirical distance prior ----
import pandas as pd
x=pd.read_excel('/tmp/bz/z1/as.xlsx',sheet_name=None); Tall=np.r_[x['2017']['duration.seconds'].dropna().values,x['2016']['duration.seconds'].dropna().values]
dpr=np.sort(np.clip(Tall,0.1,10.0))[::10]  # km, 1 km per s
def evalsig(sigfun):
    sg=np.clip(sigfun(dpr),s0,smax); hit=erf(w/(np.sqrt(2)*dpr*sg))*g(dpr); b=np.log(smax/sg); return b.mean(),hit.mean()
fr={}
for p in (0,0.5,1):
    pts=[]
    for ref in np.logspace(np.log10(s0*.8),np.log10(smax*3),80):
        pts.append(evalsig(lambda dd,ref=ref,p=p: ref*dd**(-p)))
    fr[p]=np.array(pts)
opt=[]
for lm in np.logspace(-4,0.2,90):
    sg,_=optimum(dpr,lam=lm); b=np.log(smax/sg).mean(); hh=(erf(w/(np.sqrt(2)*dpr*sg))*g(dpr)).mean(); opt.append((b,hh))
opt=np.array(opt); opt=opt[np.argsort(opt[:,0])]
bee=evalsig(lambda dd: model(dd,np.degrees(1)*0+s0f,Af)*np.pi/180)
fig=plt.figure(figsize=(13,4.6),constrained_layout=True); gs=fig.add_gridspec(1,4,width_ratios=[1.6,.7,.7,.7]); a=fig.add_subplot(gs[0])
for p,col,lb in ((0,C['const'],'constant angle  p=0'),(0.5,C['gold'],'p=0.5'),(1,C['one'],'1/d  p=1')):
    q=fr[p]; o=np.argsort(q[:,0]); q=q[o]; a.plot(q[:,0],q[:,1],color=col,lw=1.8,label=lb)
a.plot(opt[:,0],opt[:,1],color=C['opt'],lw=2.6,label='optimum (Lagrangian, Weber noise)')
a.plot(*bee,'o',color=C['bee'],ms=9,mec='w',label='real bees (knee fit)')
a.set_xlabel('mean angular information, nats / dance'); a.set_ylabel('mean recruit hit probability'); a.set_xlim(0,2.6)
a.set_title('(a) hit probability vs information spent (empirical distance prior)',loc='left',fontsize=10); a.legend(frameon=False,fontsize=8,loc='lower right')
print('bee point',bee,'optimum at same b:',np.interp(bee[0],opt[:,0],opt[:,1]),' p=0 at same b',np.interp(bee[0],np.sort(fr[0][:,0]),fr[0][np.argsort(fr[0][:,0]),1]),' p=1',np.interp(bee[0],np.sort(fr[1][:,0]),fr[1][np.argsort(fr[1][:,0]),1]))
# clouds
rng=np.random.default_rng(3)
laws=[('constant angle',lambda dd:np.full_like(dd,np.radians(r0.x[0])),C['const']),('real bees (fit)',lambda dd:np.radians(model(dd,s0f,Af)),C['bee']),(r'$1/d$ law',lambda dd:np.clip(0.4*w/dd,np.radians(1),smax),C['one'])]
for q,(nm,fn,col) in enumerate(laws):
    a=fig.add_subplot(gs[1+q]); 
    for dk in (0.5,1.5,3.0,5.0):
        sg=fn(np.array([dk]))[0]; n=70; th=rng.normal(0,sg,n); rr=dk*(1+c*rng.normal(size=n))
        a.scatter(rr*np.sin(th),rr*np.cos(th),s=5,color=col,alpha=.65,lw=0); a.plot([0],[dk],'k+',ms=7)
    a.add_patch(plt.Rectangle((-w,0),2*w,0.0,fill=False)); a.set_xlim(-1.6,1.6); a.set_ylim(0,6.2); a.set_title(nm,color=col,fontsize=10,fontweight='bold')
    a.set_xlabel('lateral (km)'); 
    if q==0: a.set_ylabel('distance (km); + = true source')
    else: a.set_yticklabels([])
for e in ('png','svg'): fig.savefig(OUT+'craftsman_T012_fig3_pareto.'+e)
json.dump(dict(s0f=s0f,Af=Af,chi=chi,chi0=chi0,pp=pp[0],p_tv=p_tv,ub=ub,kappa=kappa),open('data/craftsman_T012_fit.json','w'))
print('opt frontier b range',opt[:,0].min(),opt[:,0].max(),'h',opt[:,1].min(),opt[:,1].max())
for bq in (0.3,0.6,1.0,1.5,2.0):
    f=[np.interp(bq,*(lambda q:(q[np.argsort(q[:,0]),0],q[np.argsort(q[:,0]),1]))(fr[p])) for p in (0,0.5,1)]
    print(bq,'opt',np.interp(bq,opt[:,0],opt[:,1]),'p0,.5,1',f)
print(np.round(opt[::4],3))
