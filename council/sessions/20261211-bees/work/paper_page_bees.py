"""Scientific paper page around one visualisation: the haplodiploid (bee) pedigree law. 2000x3000 px.
Data: data/t16_haplo_*.json (exact pedigrees). Text claims come from writeup.md only."""
import json,numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import RegularPolygon,PathPatch,Rectangle
from matplotlib.path import Path
from matplotlib import font_manager as fm
for f in fm.findSystemFonts():
    if 'charis' in f.lower() or '/inter/' in f.lower(): fm.fontManager.addfont(f)
phi=(1+5**.5)/2; lp=np.log(phi); C2=3.8271231865
paper='#fbf8f0'; ink='#1d1a14'; gold='#b9780a'; teal='#0f7480'; mag='#b5174f'; grey='#6b6455'; light='#d9d0bb'
SER='Charis SIL'; SANS='Inter'
plt.rcParams.update({'font.family':SER,'mathtext.fontset':'stix','text.color':ink,'axes.edgecolor':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink})
def load(f):
    d=json.load(open('data/'+f)); return {int(k):v for k,v in d.items()}
H=load('t16_haplo_r1_K2048.json'); H.update(load('t16_haplo_big.json'))
Ns=sorted(H); m=np.array([np.mean(H[n]['mrca']) for n in Ns]); i_=np.array([np.mean(H[n]['iap']) for n in Ns]); lnN=np.log(Ns)

fig=plt.figure(figsize=(10,15),facecolor=paper)
bg=fig.add_axes([0,0,1,1]); bg.set_xlim(0,10); bg.set_ylim(0,15); bg.axis('off')
R=fig.canvas.get_renderer()
def T(x,y,s,size=11,color=ink,fam=SER,**kw): return bg.text(x,y,s,fontsize=size,color=color,family=fam,zorder=6,**kw)
def width_in(s,size,fam=SER,weight='normal',style='normal'):
    t=bg.text(0,0,s,fontsize=size,family=fam,fontweight=weight,fontstyle=style); w=t.get_window_extent(R).width/fig.dpi; t.remove(); return w
def para(x,y,w,text,size=10.6,lead=1.42,color=ink,justify=True,**kw):
    """greedy wrap to width w inches; returns y after last line. justify by spacing words."""
    words=text.split(); lines=[]; cur=[]
    for wd in words:
        trial=' '.join(cur+[wd])
        if width_in(trial,size)<=w or not cur: cur.append(wd)
        else: lines.append(cur); cur=[wd]
    lines.append(cur)
    lh=size*lead/72
    for k,l in enumerate(lines):
        yy=y-k*lh
        if justify and k<len(lines)-1 and len(l)>1:
            tot=sum(width_in(a,size) for a in l); gap=(w-tot)/(len(l)-1); xx=x
            for a in l:
                T(xx,yy,a,size,color,va='top',**kw); xx+=width_in(a,size)+gap
        else: T(x,yy,' '.join(l),size,color,va='top',**kw)
    return y-len(lines)*lh
LM,RM=0.75,9.25; W=RM-LM
# ---------- header
bg.plot([LM,RM],[14.55,14.55],color=ink,lw=1.4); bg.plot([LM,RM],[14.5,14.5],color=ink,lw=0.4)
T(LM,14.72,'OAZY AI RESEARCH   ·   OUROBOROS COUNCIL   ·   Report 2026-8',7.4,grey,SANS,va='center')
T(RM,14.72,'12 December 2026   ·   not refereed',7.4,grey,SANS,va='center',ha='right')
T(LM,14.2,'Where does a hive’s ancestry meet?',27,ink,va='center',fontweight='bold')
T(LM,13.75,'A golden-ratio law for haplodiploid pedigrees',19.5,teal,va='center',style='italic')
T(LM,13.38,'The Ouroboros council (seven Claude agents), Oazy AI Research   ·   status: conjecture with simulations',9,grey,SANS,va='center')
# abstract
y=13.16
bg.add_patch(Rectangle((LM-0.12,12.17),W+0.24,1.04,fc='#f1ead8',ec='none',zorder=1))
T(LM,y-0.02,'Abstract',10.5,ink,va='top',fontweight='bold')
para(LM+0.85,y,W-0.9,'In honeybees and other Hymenoptera a drone develops from an unfertilised egg and has a mother but no father, so the number of his ancestors grows like the Fibonacci numbers. We conjecture that in a population with this structure the most recent common ancestor of everyone lies ln N / ln φ = 2.078 ln N generations back for every sex ratio, and the point where every ancestor of anyone is shared lies 3.83 ln N back (equal sex numbers). The growth rate φ is proved; the constants are derived heuristically. The first is tested on exact simulated pedigrees up to a million bees per sex, the second only through sampled lower bounds.',9.4,1.34)
# ---------- theory, two columns
y0=11.98
T(LM,y0,'1   Setting and growth rate',11.5,ink,va='top',fontweight='bold')
cw=(W-0.4)/2
ya=para(LM,y0-0.3,cw,'Each generation has N females and rN males. Every bee has its parents drawn at random from the previous generation: a female has a mother (one of the females) and a father (one of the males); a male, grown from an unfertilised egg, has a mother only. Followed backwards from one drone, the ancestor counts per generation are 1, 1, 2, 3, 5, 8, …, and from a worker or queen 1, 2, 3, 5, 8, 13, … (Fig. 1a): Fibonacci, not 2ⁿ. For large N a female has Poisson(1) daughters and Poisson(r) sons, a male Poisson(1/r) daughters. The mean offspring matrix',9.3,1.36)
bg.text(LM+cw/2,ya-0.1,r'$M=\begin{pmatrix}1 & r\\ 1/r & 0\end{pmatrix}$' if False else r'$M\;=\;[\,[\,1,\;r\,],\;[\,1/r,\;0\,]\,]$',fontsize=12.5,ha='center',va='top',color=ink,zorder=6)
ya=para(LM,ya-0.5,cw,'has trace 1 and determinant −1, so its characteristic polynomial is λ² = λ + 1 for every r: the growth rate of the pedigree is the golden ratio φ = 1.618 (proved, and independent of the sex ratio).',9.3,1.36)
xb=LM+cw+0.4
T(xb,y0,'2   The conjecture',11.5,ink,va='top',fontweight='bold')
yb=para(xb,y0-0.3,cw,'The most recent common ancestor (MRCA) is one bee who is an ancestor of everyone alive; the identical-ancestors point (IAP) is the generation after which every ancestor of anyone is an ancestor of everyone. Ancestor numbers multiply by φ per generation, so one ancestor’s descendants can cover all N bees only around the generation where φᵗ ≈ N. We conjecture, with a branching-process derivation but no proof,',9.3,1.36)
bg.text(xb+cw/2,yb-0.08,r'$T_{\mathrm{MRCA}}\;\sim\;\ln N\,/\,\ln\varphi\;=\;2.078\,\ln N$',fontsize=12.5,ha='center',va='top',color=teal,zorder=6)
bg.text(xb+cw/2,yb-0.42,r'$T_{\mathrm{IAP}}\;\sim\;\ln N\,[\,1/\ln\varphi+1/\ln(1/\rho)\,]\;=\;3.83\,\ln N$',fontsize=12.5,ha='center',va='top',color=mag,zorder=6)
yb=para(xb,yb-0.85,cw,'with ρ = 0.5645 the decay rate of lineages that keep a single descendant. The same recipe applied to the sexless two-parent model returns the 1.77 log₂N reported by Chang and by Rohde, Olson and Chang.',9.3,1.36)
ytop_fig=min(ya,yb)-0.22
# ---------- Figure 1: trees + spiral
bg.plot([LM,RM],[ytop_fig,ytop_fig],color=light,lw=0.8)
def tree(ax,start,title):
    ax.set_xlim(0,1); ax.set_ylim(-0.1,1.1); ax.axis('off')
    gens=[[(start,-1)]]
    for g in range(5):
        nxt=[]
        for i,(sx,_) in enumerate(gens[-1]):
            nxt.append(('f',i))
            if sx=='f': nxt.append(('m',i))
        gens.append(nxt)
    G=[]
    for g,row in enumerate(gens):
        yv=1-g*0.19; k=len(row)
        G.append([(sx,p,(i+0.5)/k if g>0 else 0.5,yv) for i,(sx,p) in enumerate(row)])
    for g in range(1,len(G)):
        for (sx,p,x,yv) in G[g]:
            _,_,px,py=G[g-1][p]; ax.plot([px,x],[py-0.04,yv+0.04],color=grey,lw=0.7,alpha=0.7,zorder=1)
    for g,row in enumerate(G):
        for (sx,p,x,yv) in row:
            c=gold if sx=='f' else teal; r=0.046 if len(row)<9 else 0.034
            ax.add_patch(RegularPolygon((x,yv),6,radius=r,orientation=0,fc=c,ec=ink,lw=0.4,zorder=3))
        ax.text(-0.03,yv,str(len(row)),ha='right',va='center',fontsize=10,family=SER,fontweight='bold')
    ax.text(0.5,1.22,title,ha='center',fontsize=10.5,family=SER,style='italic')
hy=ytop_fig-0.12
T(LM,hy,'Figure 1',10,ink,va='top',fontweight='bold')
yc=para(LM+0.75,hy,W-0.75,'The pedigree of a bee. (a) Ancestors by generation; gold = female, teal = male. (b) One simulated hive (60 per sex): a drone at the centre, 11 generations outward; 376 ancestor slots but only 273 distinct bees, and magenta marks a bee met again. The gold curve is a golden spiral.',9.2,1.34,justify=False)
fy=yc-0.12
# (a) trees stacked on the right, (b) spiral on the left
spiral_d=3.3
axA=fig.add_axes([LM/10-0.02,(fy-spiral_d-0.15)/15,(spiral_d+0.3)/10,(spiral_d+0.3)/15]); axA.set_aspect('equal'); axA.axis('off'); axA.patch.set_alpha(0)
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
axA.plot(rs*np.cos(th),rs*np.sin(th),color=gold,lw=2.0,alpha=0.9,zorder=1,solid_capstyle='round')
for g in range(1,D+1): axA.add_patch(plt.Circle((0,0),0.6+g*0.95,fill=False,ec=light,lw=0.4,zorder=0))
axA.add_collection(LineCollection([[P[n[5]],P[i]] for i,n in enumerate(nodes) if n[5]>=0],colors=grey,linewidths=0.35,alpha=0.45,zorder=2))
seen={};dup=[]
for i,n in enumerate(nodes):
    k=(n[0],n[1],n[4])
    if k in seen: dup.append((seen[k],i))
    else: seen[k]=i
isd=np.zeros(len(nodes),bool)
for a,b in dup:
    isd[b]=True; axA.add_patch(PathPatch(Path([P[a],0.25*(P[a]+P[b]),P[b]],[1,3,3]),fc='none',ec=mag,lw=0.6,alpha=0.5,zorder=3))
col=np.array([gold if n[1]=='f' else teal for n in nodes]); sz=np.array([120 if n[0]==0 else max(7,34-2.5*n[0]) for n in nodes]); cc=np.where(isd,mag,col)
axA.scatter(P[:,0],P[:,1],s=sz,c=cc,marker='h',edgecolors=paper,linewidths=0.3,zorder=5)
axA.set_xlim(-12.9,12.9); axA.set_ylim(-12.9,12.9)
T(LM+0.05,fy-0.02,'(b)',10.5,ink,va='top',fontweight='bold')
# (a) trees right
tx=LM+spiral_d+0.45; tw=RM-tx-0.2
T(tx,fy-0.02,'(a)',10.5,ink,va='top',fontweight='bold')
ax1=fig.add_axes([(tx+0.35)/10,(fy-1.7)/15,(tw-0.35)/10,1.25/15]); tree(ax1,'m','a drone: one parent')
ax2=fig.add_axes([(tx+0.35)/10,(fy-3.3)/15,(tw-0.35)/10,1.3/15]); tree(ax2,'f','a worker or queen: two parents')
yy=para(tx,fy-5.0,tw,'Why it matters: a bee’s ancestors outgrow the hive. After about 11 generations at N = 60 the tree has folded back on itself.',9.2,1.3,color=grey,justify=False) if False else None
fy2=fy-spiral_d-0.25
# ---------- Figure 2: law
bg.plot([LM,RM],[fy2,fy2],color=light,lw=0.8)
hy2=fy2-0.12
T(LM,hy2,'Figure 2',10,ink,va='top',fontweight='bold')
T(LM+0.75,hy2,'Generations back to the most recent common ancestor (MRCA) and to the identical-ancestors point (IAP) in simulated haplodiploid',10,ink,va='top')
T(LM+0.75,hy2-0.19,'pedigrees, N = 10² … 10⁶ per sex. Dashed: predicted slopes, intercepts fitted. Hollow triangles: sampled lower bounds.',10,ink,va='top')
axB=fig.add_axes([(LM+0.5)/10,(hy2-0.45-1.7)/15,5.2/10,1.7/15]); axB.set_facecolor('#fffdf7')
x=np.linspace(3.5,15.5,50)
for Tt,c,col_,lab in [(m,1/lp,teal,'MRCA, slope 1/ln φ = 2.078'),(i_,C2,mag,'IAP, slope 1/ln φ + 1/ln(1/ρ) = 3.827')]:
    b=np.mean(Tt-c*lnN); axB.plot(x,c*x+b,'--',color=col_,lw=1.2,label=lab)
axB.plot(lnN,m,'o',color=teal,ms=5.5,mec=ink,mew=0.5,zorder=5,label='MRCA, exact pedigrees')
ex_=np.isin(Ns,[100,300,1000,3000,10000])
axB.plot(lnN[ex_],i_[ex_],'s',color=mag,ms=5,mec=ink,mew=0.5,zorder=5,label='IAP, sampled (N ≤ 10⁴)')
axB.plot(lnN[~ex_],i_[~ex_],'v',color=paper,ms=6,mec=mag,mew=1.1,zorder=5,label='IAP at larger N: lower bound')
axB.text(0.99,0.05,'ln N',transform=axB.transAxes,ha='right',fontsize=10); axB.set_ylabel('generations back',fontsize=10); axB.grid(color=light,lw=0.4)
axB.legend(loc='upper left',fontsize=7,frameon=False,prop={'family':SANS,'size':6.4}); axB.set_xlim(4,14.4); axB.set_ylim(0,66); axB.tick_params(labelsize=8.5)
for sp in ('top','right'): axB.spines[sp].set_visible(False)
# slope table
tx2=LM+5.95; ty=hy2-0.5
T(tx2,ty,'Fitted slopes against ln N',9.6,ink,va='top',fontweight='bold')
rows=[('','fit','theory'),('MRCA, haplodiploid','2.19 ± 0.01','2.078'),('MRCA, diploid control','1.52 ± 0.01','1.443'),('IAP, haplodiploid','3.68 ± 0.07*','3.827'),('IAP, diploid control','2.54 ± 0.04*','2.553')]
for k,(a,b_,c_) in enumerate(rows):
    yy=ty-0.3-k*0.24
    T(tx2,yy,a,8.6,ink if k else grey,SANS if False else SER,va='top',style='italic' if k==0 else 'normal')
    T(tx2+1.85,yy,b_,8.6,ink if k else grey,va='top',ha='left'); T(tx2+2.7,yy,c_,8.6,ink if k else grey,va='top',ha='left')
bg.plot([tx2,RM],[ty-0.32]*2,color=light,lw=0.6)
para(tx2,ty-1.6,RM-tx2,'* Sampled IAP is a lower bound, not a test. The MRCA runs 5–7% high (diploid control: 5%); slow convergence is believed, not shown.',8.2,1.32,color=grey,justify=False)
yS=hy2-0.45-1.7-0.6
# ---------- status
bg.plot([LM,RM],[yS+0.1,yS+0.1],color=light,lw=0.8)
T(LM,yS,'3   Status and novelty',11,ink,va='top',fontweight='bold')
y3=para(LM,yS-0.28,cw,'Proved: the growth rate φ for every sex ratio. Checked: exact simulation to N = 10⁶ (6 runs there); the X-chromosome genealogy of an XY population is the same graph, with predicted MRCA ratio 1.44 to the autosomal one and simulated slope ratio 1.46 (N up to 10⁵). Not proved: both constants, and the pedigree-versus-branching coupling that a proof needs. No Lean.',8.7,1.34)
para(LM+cw+0.4,yS-0.28,cw,'We found no earlier statement of this law; that is not a claim to be first. Opened: Chang 1999 (diploid, sexless), Matsen & Evans 2008, Derrida et al. 2000, Buffalo et al. 2016 (Fibonacci X counts). Not opened: Rohde, Olson & Chang 2004. Fibonacci ancestor counts are classical (Laughlin 1920, Basin 1963). Nothing here has been refereed.',8.7,1.34)
T(LM,0.2,'Files: council/sessions/20261211-bees (writeup.md, work/paper_page_bees.py, data/t16_*.json)   ·   Oazy AI Research',7.2,grey,SANS,va='center')
bg.plot([LM,RM],[0.35,0.35],color=ink,lw=0.4)
fig.savefig('figures/paper_page_bee_pedigree.png',dpi=200,facecolor=paper)
fig.savefig('figures/paper_page_bee_pedigree.pdf',facecolor=paper)
print('yS',yS,'y3',y3)
