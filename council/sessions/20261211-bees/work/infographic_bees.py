"""Infographic: the bee pedigree law. Portrait 2:3, 2000x3000 px. Real data: data/t16_haplo_*.json (exact pedigrees)."""
import json,numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import RegularPolygon,PathPatch
from matplotlib.path import Path
from matplotlib import font_manager as fm
for f in fm.findSystemFonts():
    if 'ebgaramond' in f.lower() or '/inter/' in f.lower(): fm.fontManager.addfont(f)
phi=(1+5**.5)/2; lp=np.log(phi); C2=3.8271231865
bgc='#07171c'; cream='#f4e9cf'; dim='#9db3ad'; gold='#f5b83d'; teal='#46c7c7'; mag='#ff5c93'; faint='#27454a'
SER='EB Garamond'; SANS='Inter'
plt.rcParams.update({'font.family':SER,'text.color':cream,'axes.edgecolor':dim,'axes.labelcolor':dim,'xtick.color':dim,'ytick.color':dim})
def load(f):
    d=json.load(open('data/'+f)); return {int(k):v for k,v in d.items()}
H=load('t16_haplo_r1_K2048.json'); H.update(load('t16_haplo_big.json'))
Ns=sorted(H); m=np.array([np.mean(H[n]['mrca']) for n in Ns]); i_=np.array([np.mean(H[n]['iap']) for n in Ns]); lnN=np.log(Ns)

fig=plt.figure(figsize=(10,15),facecolor=bgc)
bg=fig.add_axes([0,0,1,1]); bg.set_xlim(0,10); bg.set_ylim(0,15); bg.axis('off')
# background: deep gradient with a warm glow behind the spiral and a cool one at the top
yy,xx=np.mgrid[0:15:300j,0:10:200j]
glow=np.exp(-(((xx-5)**2)/9+((yy-7.85)**2)/9))*0.55+np.exp(-(((xx-5)**2)/16+((yy-14.5)**2)/5))*0.25
base=np.array([0x07,0x17,0x1c])/255; warm=np.array([0x3a,0x2a,0x08])/255; cool=np.array([0x0c,0x3a,0x44])/255
img=base+glow[...,None]*(0.75*warm+0.25*cool*2)
bg.imshow(np.clip(img,0,1),extent=(0,10,0,15),origin='lower',aspect='auto',zorder=0)
# faint honeycomb lattice
s=0.42;h=s*np.sqrt(3)
for i,x in enumerate(np.arange(-s,10+s,1.5*s)):
    for y in np.arange(-h,15+h,h)+(h/2 if i%2 else 0):
        bg.add_patch(RegularPolygon((x,y),6,radius=s*0.97,orientation=0,fc='none',ec=gold,lw=0.4,alpha=0.07,zorder=1))
# frame
for pad,lw,al in [(0.22,1.6,0.9),(0.32,0.5,0.6)]:
    bg.add_patch(plt.Rectangle((pad,pad),10-2*pad,15-2*pad,fc='none',ec=gold,lw=lw,alpha=al,zorder=2))
for cx,cy in [(0.22,0.22),(9.78,0.22),(0.22,14.78),(9.78,14.78)]:
    bg.add_patch(RegularPolygon((cx,cy),6,radius=0.13,fc=gold,ec=bgc,lw=1,zorder=3))

def T(x,y,s_,size,color=cream,fam=SER,**kw): bg.text(x,y,s_,fontsize=size,color=color,family=fam,zorder=6,**kw)
# header
T(5,14.55,'OAZY  AI  RESEARCH   ·   OUROBOROS   ·   PROJECT 05',6.5,gold,SANS,ha='center',fontweight='medium')
T(5,13.95,'The Bee Pedigree Law',47,cream,ha='center',fontweight='bold')
T(5,13.52,'A drone has no father, so a bee’s ancestors multiply by the golden ratio.',17.5,teal,ha='center',style='italic')
T(5,13.18,'A whole hive then traces back to one shared ancestor about  ln N / ln φ = 2.078 ln N  generations ago.',13,dim,ha='center')
def rule(y,label):
    bg.plot([0.8,3.0],[y,y],color=gold,lw=0.6,alpha=0.7,zorder=4); bg.plot([7.0,9.2],[y,y],color=gold,lw=0.6,alpha=0.7,zorder=4)
    T(5,y-0.02,label,10.5,gold,SANS,ha='center',va='center',fontweight='medium')
rule(12.80,'I  ·  TWO WAYS TO BE BORN')

def tree(ax,start,title):
    ax.set_xlim(0,1); ax.set_ylim(-0.12,1.08); ax.axis('off')
    gens=[[(start,-1)]]
    for g in range(5):
        nxt=[]
        for i,(sx,_) in enumerate(gens[-1]):
            nxt.append(('f',i))
            if sx=='f': nxt.append(('m',i))
        gens.append(nxt)
    n=len(gens); G=[]
    for g,row in enumerate(gens):
        y=1-g*0.19; k=len(row)
        G.append([(sx,p,(i+0.5)/k if g>0 else 0.5,y) for i,(sx,p) in enumerate(row)])
    for g in range(1,n):
        for (sx,p,x,y) in G[g]:
            _,_,px,py=G[g-1][p]; ax.plot([px,x],[py-0.04,y+0.04],color=cream,lw=0.9,alpha=0.35,zorder=1)
    for g,row in enumerate(G):
        for (sx,p,x,y) in row:
            c=gold if sx=='f' else teal; r=0.046 if len(row)<9 else 0.034
            ax.add_patch(RegularPolygon((x,y),6,radius=r*1.9,orientation=0,fc=c,ec='none',alpha=0.16,zorder=2))
            ax.add_patch(RegularPolygon((x,y),6,radius=r,orientation=0,fc=c,ec=cream,lw=0.5,zorder=3))
        ax.text(-0.03,y,str(len(row)),ha='right',va='center',fontsize=15,color=cream,fontweight='bold',family=SER)
    ax.text(0.5,1.17,title,ha='center',fontsize=17,color=cream,style='italic',family=SER)
axT1=fig.add_axes([0.08,0.712,0.38,0.098]); tree(axT1,'m','a drone  ·  one parent')
axT2=fig.add_axes([0.56,0.712,0.38,0.098]); tree(axT2,'f','a worker or queen  ·  two parents')
T(5,10.48,'ancestors per generation:   drone  1 · 1 · 2 · 3 · 5 · 8      worker  1 · 2 · 3 · 5 · 8 · 13      not 2ⁿ',10,dim,SANS,ha='center')
T(5,10.26,'●  female (gold)     ●  male (teal)',8.5,dim,SANS,ha='center')

rule(9.98,'II  ·  A HIVE FOLDS BACK ON ITSELF')
# spiral pedigree
axA=fig.add_axes([0.04,0.325,0.92,0.335]); axA.set_aspect('equal'); axA.axis('off'); axA.patch.set_alpha(0)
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
th=np.linspace(0,1,3000)*((np.pi/2)*np.log(11.5/0.35)/lp); rs=0.35*phi**(th/(np.pi/2))
for lw,al in [(9,0.07),(5,0.12),(2.2,0.85)]:
    axA.plot(rs*np.cos(th),rs*np.sin(th),color=gold,lw=lw,alpha=al,zorder=1,solid_capstyle='round')
for g in range(1,D+1): axA.add_patch(plt.Circle((0,0),0.6+g*0.95,fill=False,ec=cream,lw=0.35,alpha=0.10,zorder=0))
axA.add_collection(LineCollection([[P[n[5]],P[i]] for i,n in enumerate(nodes) if n[5]>=0],colors=cream,linewidths=0.5,alpha=0.30,zorder=2))
seen={};dup=[]
for i,n in enumerate(nodes):
    k=(n[0],n[1],n[4])
    if k in seen: dup.append((seen[k],i))
    else: seen[k]=i
isd=np.zeros(len(nodes),bool)
for a,b in dup:
    isd[b]=True
    axA.add_patch(PathPatch(Path([P[a],0.25*(P[a]+P[b]),P[b]],[1,3,3]),fc='none',ec=mag,lw=0.7,alpha=0.45,zorder=3))
col=np.array([gold if n[1]=='f' else teal for n in nodes]); sz=np.array([160 if n[0]==0 else max(10,46-3.4*n[0]) for n in nodes])
cc=np.where(isd,mag,col)
axA.scatter(P[:,0],P[:,1],s=sz*3.2,c=cc,alpha=0.14,linewidths=0,zorder=4)
axA.scatter(P[:,0],P[:,1],s=sz,c=cc,marker='h',edgecolors=bgc,linewidths=0.4,zorder=5)
axA.scatter([0],[0],s=900,c=teal,alpha=0.25,zorder=4); axA.scatter([0],[0],s=240,c=teal,marker='h',edgecolors=cream,linewidths=1.2,zorder=6)
axA.annotate('one drone',xy=(0,0),xytext=(-5.4,-1.3),fontsize=11,color=cream,family=SER,style='italic',arrowprops=dict(arrowstyle='-',color=cream,lw=0.6,alpha=0.6),zorder=7)
axA.annotate('golden spiral\nφ per quarter turn',xy=(rs[2300]*np.cos(th[2300]),rs[2300]*np.sin(th[2300])),xytext=(-13.2,11.6),va='center',fontsize=11,color=gold,family=SER,style='italic',arrowprops=dict(arrowstyle='-',color=gold,lw=0.6,alpha=0.7),zorder=7)
axA.annotate('the same bee met again\n(pedigree collapse)',xy=(P[np.where(isd)[0][40]][0],P[np.where(isd)[0][40]][1]),xytext=(-13.2,-12.1),va='center',fontsize=11,color=mag,family=SER,style='italic',ha='left',arrowprops=dict(arrowstyle='-',color=mag,lw=0.6,alpha=0.8),zorder=7)
axA.set_xlim(-13.2,13.2); axA.set_ylim(-13.2,13.2)
T(5,4.72,'one simulated pedigree, N = 60 per sex:   %d ancestor slots over 11 generations  →  only %d distinct individuals'%(len(nodes),len(seen)),9.8,dim,SANS,ha='center')

rule(4.32,'III  ·  THE LAW, MEASURED')
axB=fig.add_axes([0.115,0.125,0.805,0.145]); axB.set_facecolor('#0b242b')
x=np.linspace(3.5,15.5,50)
for Tt,c,col_,lab in [(m,1/lp,teal,'MRCA:  predicted slope  1/ln φ = 2.078'),(i_,C2,mag,'IAP:  predicted slope  1/ln φ + 1/ln(1/ρ) = 3.827')]:
    b=np.mean(Tt-c*lnN); axB.plot(x,c*x+b,'--',color=col_,lw=1.6,alpha=0.9,label=lab+'  (offset fitted)')
axB.plot(lnN,m,'o',color=teal,ms=7.5,mec=cream,mew=0.7,zorder=5,label='time to a common ancestor (MRCA), exact pedigrees')
ex_=np.isin(Ns,[100,300,1000,3000,10000])
axB.plot(lnN[ex_],i_[ex_],'s',color=mag,ms=7,mec=cream,mew=0.7,zorder=5,label='all ancestors shared (IAP), sampled')
axB.plot(lnN[~ex_],i_[~ex_],'v',color=bgc,ms=8,mec=mag,mew=1.3,zorder=5,label='IAP at larger N: sampled lower bound')
axB.set_xlabel('ln N   (N = 10² … 10⁶ bees per sex)',fontsize=11); axB.set_ylabel('generations back',fontsize=11)
axB.grid(color=cream,alpha=0.08,lw=0.5); axB.legend(loc='upper left',fontsize=8.2,frameon=False,labelcolor=cream,prop={'family':SANS,'size':7.8})
axB.set_xlim(4,14.4); axB.set_ylim(0,66)
for sp in axB.spines.values(): sp.set_alpha(0.5)
axB.tick_params(labelsize=10)
# footer small print
T(5,1.05,'CONJECTURE, NOT A THEOREM.',8.6,gold,SANS,ha='center',fontweight='bold')
T(5,0.87,'Proved: the ancestor growth rate is φ for every sex ratio.  Simulated: the MRCA slope runs 5–7% above 2.078 (the diploid control shows the same 5%);',7.6,dim,SANS,ha='center')
T(5,0.71,'the IAP triangles are sampled lower bounds, not a test of 3.83.  No earlier statement found (Chang 1999 and Matsen–Evans opened; Rohde–Olson–Chang 2004 not opened).',7.6,dim,SANS,ha='center')
T(5,0.55,'Nothing here has been refereed.   12 December 2026   ·   council/sessions/20261211-bees/work/infographic_bees.py',7.6,dim,SANS,ha='center')
fig.savefig('figures/infographic_bee_pedigree.png',dpi=200,facecolor=bgc)
fig.savefig('figures/infographic_bee_pedigree.pdf',facecolor=bgc)
