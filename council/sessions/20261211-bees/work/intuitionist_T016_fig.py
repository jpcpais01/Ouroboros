"""INTUITIONIST T016: geometry of the optimal dance code: strip + wedge landing patch, knee as 2nd-order transition."""
import json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.special import erf
rng=np.random.default_rng(3)
fit=json.load(open('data/intuitionist_T016_fit.json')); dat=json.load(open('data/craftsman_T012_data.json'))['bins']
q=json.load(open('data/craftsman_T012_fit.json'))
kap=q['kappa']; us=q['ub']; sig0=np.radians(8.2); A=np.radians(5.0)  # lateral sd of strip = A km (T in s, 1 km/s)
dk=A/sig0
h=lambda u: erf(np.exp(u)/np.sqrt(2)); hp=lambda u: np.sqrt(2/np.pi)*np.exp(u-np.exp(2*u)/2)
lam=hp(us)
# ---- exact checks
# (1) V(x)=max_{u<=ubar(x)} h-lam u, x=ln(d/dk); ubar=us-x. C1 at knee, jump in V'' = lam(1-kappa^-2)=h''(u*)
x=np.linspace(-1.5,1.5,3001); ub=us-x
u=np.minimum(us,ub); V=h(u)-lam*u
dV=np.gradient(V,x); d2V=np.gradient(dV,x)
i0=np.argmin(abs(x)); jump=d2V[i0+4]-d2V[i0-4]
hpp=lambda u: (1-np.exp(2*u))*hp(u)
print('lambda %.4f kappa %.4f ; V\'\' jump numeric %.4f exact h\'\'(u*)=lam(1-kappa^-2)=%.4f ; V\' at knee: %.2e'%(lam,kap,jump,hpp(us),dV[i0]))
print('knee d_k = %.3f km (T proxy), strip half-width %.0f m, sigma0 %.1f deg'%(dk,A*1000,8.2))
# ---- figure
fig=plt.figure(figsize=(13,9)); gs=fig.add_gridspec(2,2,hspace=0.32,wspace=0.22)
ax=fig.add_subplot(gs[0,:])
Tall=np.concatenate([np.full(1,0)]) 
d=rng.gamma(2.2,0.75,6000); d=d[d<4.2]
s=np.maximum(A,sig0*d); y=rng.normal(0,s)
ax.scatter(d,y*1000,s=1.5,c='#1b6ca8',alpha=.35,lw=0)
dd=np.linspace(0,4.2,400)
env=np.maximum(A,sig0*dd)*1000
ax.plot(dd,env,'k',lw=2.2); ax.plot(dd,-env,'k',lw=2.2)
ax.plot(dd,sig0*dd*1000,'--',c='#c0392b',lw=1.2); ax.plot(dd,-sig0*dd*1000,'--',c='#c0392b',lw=1.2)
ax.axhline(A*1000,c='#2e8b57',ls='--',lw=1.2); ax.axhline(-A*1000,c='#2e8b57',ls='--',lw=1.2)
ax.axvline(dk,c='gray',ls=':'); ax.text(dk+0.03,-1050,'knee  $d_k=\\kappa w/\\sigma_0$',fontsize=11)
ax.text(0.7,A*1000-70,'constant-width strip  $\\pm\\kappa w$',color='#2e8b57',fontsize=11)
ax.text(2.6,sig0*2.6*1000+35,'fan of fixed angle  $\\pm\\sigma_0 d$',color='#c0392b',fontsize=11,rotation=17)
ax.plot(0,0,'k^',ms=11); ax.text(0.05,-170,'hive',fontsize=10)
ax.set_ylim(-1150,1150); ax.set_xlim(-.05,4.2); ax.set_xlabel('distance along dance direction (km; waggle time T at 1 km/s)'); ax.set_ylabel('lateral landing offset (m)')
ax.set_title('A. Optimal dance code: lateral sd $= \\max(\\kappa w,\\ \\sigma_0 d)$: a strip that opens into a floor-limited wedge (1 sigma envelope, 6000 simulated recruits)',fontsize=11,loc='left')
# B data
bx=fig.add_subplot(gs[1,0])
T=np.array([b['Tmed'] for b in dat]); M=np.radians([b['med'] for b in dat]); se=np.radians([(b['hi95']-b['lo95'])/3.92 for b in dat])
bx.errorbar(T,T*M*1000,T*se*1000,fmt='ko',ms=5,capsize=2,label='Sussex dances (binned median)')
tt=np.linspace(0.25,6,300)
for qq,c,l in [(30,'#2e8b57','sharp knee ($q=30$), $\\chi^2$=48'),(2,'#1b6ca8','hyperbola ($q=2$), $\\chi^2$=19'),(1,'#d4a017','soft ($q=1$), $\\chi^2$=11')]:
    A_,s_,_=fit['q'][str(qq)]; bx.plot(tt,tt*np.radians((A_**qq/tt**qq+s_**qq)**(1/qq))*1000,c=c,lw=2,label=l)
bx.set_xscale('log'); bx.minorticks_off(); bx.set_xticks([0.3,0.5,1,2,4]); bx.set_xticklabels(['0.3','0.5','1','2','4']); bx.set_yscale('log'); bx.set_yticks([100,200,500]); bx.set_yticklabels(['100','200','500']); bx.set_xlabel('waggle duration T (s)'); bx.set_ylabel('implied lateral sd  $T\\cdot\\sigma_\\theta$ (m)')
bx.legend(fontsize=9,loc='upper left'); bx.set_title('B. Lateral sd is not flat then linear: a soft knee',fontsize=11,loc='left')
# C value fn
cx=fig.add_subplot(gs[1,1])
cx.plot(x,V-V.max(),c='k',lw=2.2,label='value $V(\\ln d)$'); cx.axvline(0,c='gray',ls=':')
cx.set_xlabel('$\\ln(d/d_k)$'); cx.set_ylabel('net payoff  $V-V_{\\max}$')
c2=cx.twinx(); c2.plot(x,d2V,c='#c0392b',lw=1.2,alpha=.8); c2.set_ylabel("$V''$ (red): jumps by $\\lambda(1-\\kappa^{-2})$",color='#c0392b')
c2.set_ylim(-0.7,0.15)
cx.set_title("D. Knee = second-order transition: $V$ and $V'$ continuous, $V''$ jumps",fontsize=11,loc='left')
fig.savefig('figures/intuitionist_T016_fig1_strip_wedge.png',dpi=170,bbox_inches='tight'); fig.savefig('figures/intuitionist_T016_fig1_strip_wedge.svg',bbox_inches='tight')
# per-site figure
f2,a2=plt.subplots(1,2,figsize=(10,4)); R=fit['sites']
a2[0].scatter(R['A'],R['sig0'],s=np.array(R['n'])/3,c='#1b6ca8'); a2[0].set_xlabel('site strip width  A (deg$\\cdot$s)'); a2[0].set_ylabel('site floor  $\\sigma_0$ (deg)')
a2[0].set_title('19 Sussex sites: strip width varies (CV 0.57), floor barely (CV 0.18)',fontsize=10)
a2[1].scatter(R['A'],np.array(R['A'])/np.array(R['sig0']),c='#1b6ca8'); a2[1].set_xlabel('A (deg$\\cdot$s)'); a2[1].set_ylabel('knee  $T_k=A/\\sigma_0$ (s)'); a2[1].set_title('knee tracks strip width (r=0.96, partly by construction)',fontsize=10)
f2.savefig('figures/intuitionist_T016_fig2_sites.png',dpi=160,bbox_inches='tight')
