import json,os,numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import PathPatch
from matplotlib.path import Path
from craftsman_T016_analysis import load, wfit
phi=(1+5**.5)/2; lp=np.log(phi); l2=np.log(2)
C2H=3.8271231865; C2D=2.5531832
paper='#fbf6e9'; ink='#2b2112'; gold='#d99a00'; teal='#1b7f8f'; mag='#c2185b'; grey='#8a7f6c'
plt.rcParams.update({'font.family':'DejaVu Sans','axes.edgecolor':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'text.color':ink})
fig=plt.figure(figsize=(15,9.2),facecolor=paper)
gs=fig.add_gridspec(2,3,width_ratios=[1.25,1,1],height_ratios=[1,1],left=0.03,right=0.985,top=0.93,bottom=0.075,wspace=0.24,hspace=0.30)

# ---------- A: golden-spiral pedigree of a drone in a small population
axA=fig.add_subplot(gs[:,0]); axA.set_facecolor(paper); axA.set_aspect('equal'); axA.axis('off')
rng=np.random.default_rng(7); NP=70; D=11
# leaves count to weight angular sectors
Lf=np.zeros(D+2);Lm=np.zeros(D+2); Lf[0]=Lm[0]=1
for k in range(1,D+2): Lf[k]=Lf[k-1]+Lm[k-1]; Lm[k]=Lf[k-1]
nodes=[]   # (gen, sex, a0,a1, indiv, parent_index)
nodes.append((0,'m',0,2*np.pi,rng.integers(NP),-1))  # the drone, gen 0
def expand(i):
    g,sx,a0,a1,ind,_=nodes[i]
    if g==D: return
    if sx=='m':
        nodes.append((g+1,'f',a0,a1,rng.integers(NP),i)); expand(len(nodes)-1)
    else:
        wf=Lf[D-g-1]; wm=Lm[D-g-1]; mid=a0+(a1-a0)*wf/(wf+wm)
        nodes.append((g+1,'f',a0,mid,rng.integers(NP),i)); expand(len(nodes)-1)
        nodes.append((g+1,'m',mid,a1,rng.integers(NP),i)); expand(len(nodes)-1)
expand(0)
def pos(n):
    g,sx,a0,a1=n[:4]; a=(a0+a1)/2+0.0; r=0.0 if g==0 else 0.6+g*0.95
    return r*np.cos(a),r*np.sin(a)
P=np.array([pos(n) for n in nodes])
# golden spiral (quarter-turn growth factor phi)
th=np.linspace(0,1,2000)*((np.pi/2)*np.log(11.5/0.35)/lp); rs=0.35*phi**(th/(np.pi/2))
axA.plot(rs*np.cos(th),rs*np.sin(th),color=gold,lw=0.9,alpha=0.35,zorder=0)
for g in range(1,D+1): axA.add_patch(plt.Circle((0,0),0.6+g*0.95,fill=False,ec='#d9cfb4',lw=0.4,zorder=0))
# tree edges
segs=[[P[n[5]],P[i]] for i,n in enumerate(nodes) if n[5]>=0]
axA.add_collection(LineCollection(segs,colors='#cdbf9c',linewidths=0.5,zorder=1))
# collapse: first occurrence per (gen,sex,indiv)
seen={}; dup=[]
for i,n in enumerate(nodes):
    key=(n[0],n[1],n[4])
    if key in seen: dup.append((seen[key],i))
    else: seen[key]=i
isdup=np.zeros(len(nodes),bool)
for a,b in dup: isdup[b]=True
# duplicate links: arcs through interior, one per duplicate
for a,b in dup:
    p0,p1=P[a],P[b]; c=0.25*(p0+p1)
    axA.add_patch(PathPatch(Path([p0,c,p1],[Path.MOVETO,Path.CURVE3,Path.CURVE3]),fc='none',ec=mag,lw=0.5,alpha=0.35,zorder=2))
col=np.where(np.array([n[1] for n in nodes])=='f',gold,teal)
sz=np.array([60 if n[0]==0 else max(10,34-2.4*n[0]) for n in nodes])
axA.scatter(P[~isdup,0],P[~isdup,1],s=sz[~isdup],c=col[~isdup],edgecolors=paper,linewidths=0.4,zorder=3)
axA.scatter(P[isdup,0],P[isdup,1],s=sz[isdup]*1.1,c=mag,edgecolors=paper,linewidths=0.4,zorder=4)
tot=len(nodes); ndist=len(seen)
axA.set_xlim(-12.6,12.6); axA.set_ylim(-15.5,12.6)
axA.set_title('A   One drone, 11 generations: %d slots, %d individuals'%(tot-1,ndist-1),loc='left',fontsize=11.5,fontweight='bold')
axA.text(0,-13.6,'gold: female   teal: male   magenta: same individual met again\n(population 70 females + 70 males)\nring n holds F$_{n+1}$ slots; a drone has no father, so slots grow as $\\varphi^n$\n(faint spiral: radius x$\\varphi$ per quarter turn)',ha='center',va='top',fontsize=8.6,color=ink)

# ---------- B: T vs ln N
def merged(f1,f2):
    d=json.load(open(f1))
    if os.path.exists(f2): d.update(json.load(open(f2)))
    N=np.array(sorted(map(int,d))); return N,[np.array(d[str(n)]['mrca'],float) for n in N],[np.array(d[str(n)]['iap'],float) for n in N]
Nh,Mh,Ih=merged('data/t16_haplo_r1_K2048.json','data/t16_haplo_big.json'); Nd,Md,Id=merged('data/t16_dip_K2048.json','data/t16_dip_big.json')
def mean(ys): return np.array([y.mean() for y in ys]),np.array([y.std(ddof=1)/np.sqrt(len(y)) for y in ys])
axB=fig.add_subplot(gs[0,1:]); axB.set_facecolor(paper)
xs=np.linspace(np.log(60),np.log(2e6),50)
for N,ys,c1,c2,cc,lab in [(Nh,Mh,1/lp,C2H,gold,'haplodiploid'),(Nd,Md,1/l2,C2D,teal,'diploid')]:
    m,e=mean(ys); axB.errorbar(np.log(N),m,e,fmt='o',ms=5,color=cc,mfc=cc,ecolor=cc,capsize=2,label='MRCA, '+lab+' (exact)')
    sel=N>=1000; b=np.mean(m[sel]-c1*np.log(N[sel])); axB.plot(xs,c1*xs+b,'-',color=cc,lw=1.3,alpha=.85)
for N,ys,c2,cc,lab in [(Nh,Ih,C2H,gold,'haplodiploid'),(Nd,Id,C2D,teal,'diploid')]:
    m,e=mean(ys); x=np.log(N)
    axB.errorbar(x,m,e,fmt='s',ms=5,color=cc,mfc=paper,mec=cc,ecolor=cc,capsize=2,label='IAP, '+lab+' (sampled lower bound)')
    sel=N>=1000; b=np.mean(m[sel]-c2*x[sel]); axB.plot(xs,c2*xs+b,'--',color=cc,lw=1.3,alpha=.85)
axB.set_xlabel('ln N  (N = females per generation; males = N for the haplodiploid case)'); axB.set_ylabel('generations back')
axB.set_title('B   MRCA and IAP; theory slopes 2.078 and 3.827, fitted offset',loc='left',fontsize=11,fontweight='bold')
axB.legend(frameon=False,fontsize=8.5,loc='upper left'); axB.grid(color='#e6dcc0',lw=0.5); axB.set_xlim(4,14.4)
for s in ['top','right']: axB.spines[s].set_visible(False)

# ---------- C: scaling collapse
axC=fig.add_subplot(gs[1,1]); axC.set_facecolor(paper)
mh,eh=mean(Mh); md,ed=mean(Md)
axC.errorbar(np.log(Nh),mh*lp-np.log(Nh),eh*lp,fmt='o',color=gold,ms=5,capsize=2,label='haplodiploid')
axC.errorbar(np.log(Nd),md*l2-np.log(Nd),ed*l2,fmt='o',color=teal,ms=5,capsize=2,label='diploid')
axC.set_xlabel('ln N'); axC.set_ylabel('MRCA * ln(growth) - ln N')
axC.set_title('C   MRCA excess over ln N, in e-folds',loc='left',fontsize=11,fontweight='bold')
axC.legend(frameon=False,fontsize=8.5); axC.grid(color='#e6dcc0',lw=0.5)
for s in ['top','right']: axC.spines[s].set_visible(False)

# ---------- D: pedigree collapse curve, simulated one drone, N=10^4 each sex
axD=fig.add_subplot(gs[1,2]); axD.set_facecolor(paper)
def ancestors(N,G,rng):
    f=np.array([],int); m=np.array([0]); # drone: male gen0 -> need start: his mother
    cnt=[]; fset=np.array([],int); mset=np.array([0])
    for g in range(1,G+1):
        nf=np.concatenate([rng.integers(0,N,len(mset)),rng.integers(0,N,len(fset))])      # mothers of males and females
        nm=rng.integers(0,N,len(fset))                                                       # fathers of females
        cnt.append((len(nf)+len(nm), len(np.unique(nf))+len(np.unique(nm))))
        fset=nf; mset=nm
    return np.array(cnt)
G=34; reps=[ancestors(10000,G,np.random.default_rng(s)) for s in range(1)]
g=np.arange(1,G+1); fib=np.array([1,2]+[0]*(G-2)); 
for i in range(2,G): fib[i]=fib[i-1]+fib[i-2]
axD.semilogy(g,fib,color=gold,lw=2,label='slots: Fibonacci $F_{n+2}\\sim\\varphi^n$')
axD.semilogy(g,2.0**g,color=teal,lw=1.2,ls='--',label='diploid slots $2^n$')
axD.semilogy(g,reps[0][:,1],'o-',color=mag,ms=3.5,lw=1.2,label='distinct ancestors, $N=10^4$ per sex')
axD.axhline(2e4,color=grey,lw=0.8,ls=':'); axD.text(1,2.4e4,'population 2N',fontsize=8,color=grey)
axD.set_ylim(0.8,1e7); axD.set_xlabel('generations back n'); axD.set_ylabel('ancestors of one drone')
axD.set_title('D   Pedigree collapse',loc='left',fontsize=11,fontweight='bold'); axD.legend(frameon=False,fontsize=8.2,loc='lower right'); axD.grid(color='#e6dcc0',lw=0.5)
for s in ['top','right']: axD.spines[s].set_visible(False)
fig.suptitle('A drone has no father: the pedigree grows by the golden ratio, and a colony shares an ancestor after $\\ln N/\\ln\\varphi$ generations',fontsize=14,fontweight='bold',x=0.03,ha='left',y=0.985)
for ext in ['png','svg']: fig.savefig('figures/craftsman_T016_haplodiploid_pedigree.'+ext,dpi=170,facecolor=paper)
print('slots',tot-1,'distinct',ndist-1)
