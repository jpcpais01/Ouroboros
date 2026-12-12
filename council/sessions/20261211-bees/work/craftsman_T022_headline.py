import json,numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import RegularPolygon,PathPatch
from matplotlib.path import Path
phi=(1+5**.5)/2; lp=np.log(phi); C2=3.8271231865
paper='#f8f1de'; ink='#2a1f0e'; gold='#c98a00'; teal='#1b6f7f'; mag='#b5174f'; grey='#8c7f66'
plt.rcParams.update({'font.family':'DejaVu Serif','text.color':ink,'axes.edgecolor':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink})
def honey(ax,x0,x1,y0,y1,s=0.5,alpha=0.12):
    h=s*np.sqrt(3)
    for i,x in enumerate(np.arange(x0-s,x1+s,1.5*s)):
        for y in np.arange(y0-h,y1+h,h)+(h/2 if i%2 else 0):
            ax.add_patch(RegularPolygon((x,y),6,radius=s*0.97,orientation=0,fc='none',ec=gold,lw=0.5,alpha=alpha,zorder=0))
def load(f):
    d=json.load(open('data/'+f)); return {int(k):v for k,v in d.items()}
H=load('t16_haplo_r1_K2048.json'); H.update(load('t16_haplo_big.json'))
Ns=sorted(H); m=np.array([np.mean(H[n]['mrca']) for n in Ns]); i_=np.array([np.mean(H[n]['iap']) for n in Ns]); lnN=np.log(Ns)
fig=plt.figure(figsize=(16,10),facecolor=paper)
bg=fig.add_axes([0,0,1,1]); bg.set_xlim(0,16); bg.set_ylim(0,10); bg.axis('off'); bg.set_facecolor(paper)
honey(bg,0,16,0,10,0.55,0.10)
fig.text(0.04,0.945,'The Bee Pedigree Law',fontsize=30,fontweight='bold',color=ink)
fig.text(0.04,0.905,'A drone has Fibonacci ancestors, so a haplodiploid population finds its common ancestor in  ln N / lnφ  generations, whatever the sex ratio.',fontsize=13.5,color=grey,style='italic')
# A: spiral pedigree
axA=fig.add_axes([0.02,0.06,0.46,0.80]); axA.set_aspect('equal'); axA.axis('off'); axA.patch.set_alpha(0)
rng=np.random.default_rng(11); NP=60; D=11
Lf=np.zeros(D+2);Lm=np.zeros(D+2);Lf[0]=Lm[0]=1
for k in range(1,D+2): Lf[k]=Lf[k-1]+Lm[k-1]; Lm[k]=Lf[k-1]
nodes=[(0,'m',0,2*np.pi,rng.integers(NP),-1)]
def ex(i):
    g,sx,a0,a1,_,_=nodes[i]
    if g==D: return
    if sx=='m': nodes.append((g+1,'f',a0,a1,rng.integers(NP),i)); ex(len(nodes)-1)
    else:
        wf=Lf[D-g-1];wm=Lm[D-g-1];mid=a0+(a1-a0)*wf/(wf+wm)
        nodes.append((g+1,'f',a0,mid,rng.integers(NP),i)); ex(len(nodes)-1)
        nodes.append((g+1,'m',mid,a1,rng.integers(NP),i)); ex(len(nodes)-1)
ex(0)
P=np.array([(0,0) if n[0]==0 else ((0.6+n[0]*0.95)*np.cos((n[2]+n[3])/2),(0.6+n[0]*0.95)*np.sin((n[2]+n[3])/2)) for n in nodes])
th=np.linspace(0,1,2000)*((np.pi/2)*np.log(11.5/0.35)/lp); rs=0.35*phi**(th/(np.pi/2))
axA.plot(rs*np.cos(th),rs*np.sin(th),color=gold,lw=2.2,alpha=0.55,zorder=1)
for g in range(1,D+1): axA.add_patch(plt.Circle((0,0),0.6+g*0.95,fill=False,ec='#d6c9a4',lw=0.5,zorder=0))
axA.add_collection(LineCollection([[P[n[5]],P[i]] for i,n in enumerate(nodes) if n[5]>=0],colors='#bfae85',linewidths=0.55,zorder=2))
seen={};dup=[]
for i,n in enumerate(nodes):
    k=(n[0],n[1],n[4])
    if k in seen: dup.append((seen[k],i))
    else: seen[k]=i
isd=np.zeros(len(nodes),bool)
for a,b in dup: isd[b]=True; axA.add_patch(PathPatch(Path([P[a],0.25*(P[a]+P[b]),P[b]],[1,3,3]),fc='none',ec=mag,lw=0.45,alpha=0.35,zorder=3))
col=np.array([gold if n[1]=='f' else teal for n in nodes]); sz=np.array([90 if n[0]==0 else max(8,36-2.7*n[0]) for n in nodes])
axA.scatter(P[~isd,0],P[~isd,1],s=sz[~isd],c=col[~isd],edgecolors=paper,linewidths=0.4,zorder=4)
axA.scatter(P[isd,0],P[isd,1],s=sz[isd],c=mag,edgecolors=paper,linewidths=0.4,zorder=5)
axA.text(0,-13.6,'%d ancestor slots in 11 generations  →  %d distinct individuals (N=%d per sex)\ngold: queens   teal: drones   magenta: the same bee met again (pedigree collapse)'%(len(nodes),len(seen),NP),ha='center',fontsize=10.5,color=grey)
# B: law
axB=fig.add_axes([0.56,0.40,0.41,0.46]); axB.set_facecolor('#fffaf0')
x=np.linspace(3.5,15.5,50)
for T,c,lab,col_ in [(m,1/lp,'MRCA   slope  1/lnφ = 2.078',teal),(i_,C2,'IAP   slope  1/lnφ + 1/ln(1/ρ) = 3.827',mag)]:
    b=np.mean(T-c*lnN); axB.plot(x,c*x+b,'--',color=col_,lw=1.8,alpha=0.9,label='theory slope, '+lab.split('  ')[-1].join(['',''])+'' if False else lab+' (offset fitted)')
axB.plot(lnN,m,'o',color=teal,ms=8,mec=ink,mew=0.6,zorder=5,label='MRCA, exact pedigrees')
ex_=np.isin(Ns,[100,300,1000,3000,10000])
axB.plot(lnN[ex_],i_[ex_],'s',color=mag,ms=8,mec=ink,mew=0.6,zorder=5,label=r'IAP, $K{=}2048$ sampled (exact $\leq 10^4$ +1)')
axB.plot(lnN[~ex_],i_[~ex_],'v',color=mag,ms=9,mec=ink,mew=0.6,mfc='none',zorder=5,label='IAP at larger N: sampled LOWER BOUND')
axB.set_xlabel('ln N'); axB.set_ylabel('generations back'); axB.grid(color='#e3d7b8',lw=0.5)
axB.legend(loc='upper left',fontsize=9,frameon=False); axB.set_xlim(4,14.4); axB.set_ylim(0,66)
axB.set_title('Simulated haplodiploid pedigrees, N = 10² … 10⁶ per sex',fontsize=11,color=grey,loc='left')
axB.annotate('MRCA slope conjectured 1/ln φ, sex-ratio free\n(Perron root φ proved; MRCA law not)',xy=(11,25),xytext=(7.3,14),fontsize=9.5,color=teal,arrowprops=dict(arrowstyle='->',color=teal,lw=0.8))
# C: status box
axC=fig.add_axes([0.56,0.06,0.41,0.24]); axC.axis('off'); axC.patch.set_alpha(0)
axC.add_patch(plt.Rectangle((0,0),1,1,transform=axC.transAxes,fc='#fffaf0',ec=gold,lw=1.2))
txt=('What is established\n'
 '• proved:  mean matrix [[1,r],[1/r,0]] has λ²=λ+1, so φ for every sex ratio; Fibonacci slots\n'
 '• derived (branching heuristic):  T_MRCA ≈ ln N/lnφ,   T_IAP ≈ 3.83 ln N;  the same recipe\n    gives Chang–Rohde’s 1.77 log₂N in the diploid case\n'
 '• checked:  MRCA slope 2.19±0.01 (5–7% above 2.078, same excess as diploid case);\n    IAP data are lower bounds, consistent with, not a test of, 3.83\n'
 '• not proved.  Novel only as: “no earlier statement found”')
axC.text(0.03,0.93,txt,va='top',fontsize=9.6,color=ink,linespacing=1.5)
fig.text(0.97,0.02,'Ouroboros council, session 20261211-bees  ·  work/craftsman_T022_headline.py',ha='right',fontsize=8,color=grey)
for e in ('png','svg'): fig.savefig('figures/headline_pedigree.'+e,dpi=170,facecolor=paper)

# ===== dance figure
D_=json.load(open('data/craftsman_T012_data.json')); F=json.load(open('data/craftsman_T012_fit.json'))
b=D_['bins']; T=np.array([x['Tmed'] for x in b]); md=np.array([x['med'] for x in b]); lo=np.array([x['lo95'] for x in b]); hi=np.array([x['hi95'] for x in b]); n=np.array([x['n'] for x in b])
fig=plt.figure(figsize=(16,10),facecolor=paper)
bg=fig.add_axes([0,0,1,1]); bg.set_xlim(0,16); bg.set_ylim(0,10); bg.axis('off'); honey(bg,0,16,0,10,0.55,0.10)
fig.text(0.04,0.945,'Waggle-Dance Scatter: Flat at Short Range, Weak Decline',fontsize=27,fontweight='bold')
fig.text(0.04,0.905,'Angular scatter of waggle runs is nearly flat at short range and falls only weakly with run duration: slope −0.20, 95% CI [−0.36, −0.08].',fontsize=13.5,color=grey,style='italic')
ax=fig.add_axes([0.06,0.12,0.52,0.72]); ax.set_facecolor('#fffaf0')
ax.errorbar(T,md,yerr=[md-lo,hi-md],fmt='o',color=gold,ecolor=gold,ms=8,mec=ink,capsize=3,zorder=5,label='median within-dance angular sd, 10 bins (n=3120; 95% CI)')
t=np.linspace(0.25,7,200)
ax.plot(t,np.sqrt(F['s0f']**2+(F['Af']/t)**2),color=mag,lw=2,label=r'model-conditional knee law $\sigma^2=\sigma_0^2+(A/T)^2$:  $\chi^2$=19.3 / 8 dof, p=0.013')
ax.plot(t,10.1*t**-0.27,color=teal,lw=2,ls='--',label=r'free power law $10.1\,T^{-0.27}$:  $\chi^2$=10.0 / 8 dof, p=0.26')
ax.axhspan(8.5,16.1,xmin=0,xmax=0.08,color=gold,alpha=0.12)
ax.set_xscale('log'); ax.set_xlabel('waggle-run duration T  (s; proxy for distance, uncalibrated)'); ax.set_ylabel('angular scatter within dance (degrees)')
ax.set_xticks([0.3,0.5,1,2,3,5]); ax.set_xticklabels(['0.3','0.5','1','2','3','5']); ax.minorticks_off(); ax.set_xlim(0.25,8); ax.set_ylim(0,32); ax.grid(color='#e3d7b8',lw=0.5,which='both'); ax.legend(loc='upper right',fontsize=9.3,frameon=False)
ax.annotate('flat where the 1/d branch\nof the optimal law would be steep\n(T < 0.6 s: 12.4, 13.0, 12.5 deg)',xy=(0.4,13),xytext=(0.27,24),fontsize=10,color=ink,arrowprops=dict(arrowstyle='->',color=ink,lw=0.8))
axC=fig.add_axes([0.63,0.12,0.34,0.72]); axC.axis('off'); axC.patch.set_alpha(0)
axC.add_patch(plt.Rectangle((0,0),1,1,transform=axC.transAxes,fc='#fffaf0',ec=gold,lw=1.2))
txt=('Honest reading\n\n'
'Proved, model-conditional.  If precision costs a fixed\nprice per nat, the optimal lateral width is a constant\nfraction of the target tolerance: sigma* = max(sigma0, kappa w / d).\nThe exponent 1 is a property of the log price, not of bees.\n\n'
'Checked.  Slope −0.20 pooled, −0.24 within site,\n−0.36 within decoder (Palmer, Sussex, 20 sites,\n12 decoders). Two-point Tanner–Visscher: 0.57, steeper.\n\n'
'Rejected.  The sharp-knee law (p=0.013) loses to a\nfree power law (AIC 23.3 vs 14.0).\n\n'
'Not claimed.  That the dance is near-optimal.  The\nA/T term may be decoder jitter (~0.9 mm); the\nfitted exponent reads out the price curve\n(run-averaging price gives local exponents 0.85→0.25).')
axC.text(0.05,0.96,txt,va='top',fontsize=10.2,linespacing=1.45)
fig.text(0.97,0.02,'Ouroboros council, session 20261211-bees  ·  work/craftsman_T022_headline.py  ·  data: Palmer et al. Sussex set',ha='right',fontsize=8,color=grey)
for e in ('png','svg'): fig.savefig('figures/headline_dance.'+e,dpi=170,facecolor=paper)
