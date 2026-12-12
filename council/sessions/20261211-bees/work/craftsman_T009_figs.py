import json, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.collections import PolyCollection
from scipy.spatial import Voronoi
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,
    'axes.edgecolor':'#4a4a4a','axes.labelcolor':'#2b2b2b','xtick.color':'#4a4a4a','ytick.color':'#4a4a4a',
    'figure.facecolor':'white','axes.facecolor':'white','savefig.dpi':300})
WAX='#F3DE9F'; C5='#C8553D'; C7='#2F6E9E'; CO='#7A4E9E'; INK='#3b2f1d'
col=lambda n: {6:WAX,5:C5,7:C7}.get(n,CO)

def cells(x,box,nsides,shifts=(-1,0,1)):
    Lx,Ly=box; N=len(x); x=np.array(x)
    P=[];idx=[]
    for sx in range(-1,2):
        for sy in range(-1,2):
            P.append(x+np.array([sx*Lx,sy*Ly])); idx+= [(i,sx,sy) for i in range(N)]
    P=np.concatenate(P); vor=Voronoi(P)
    polys=[]
    for k,(i,sx,sy) in enumerate(idx):
        if sx!=0 or sy!=0: pass
        reg=vor.regions[vor.point_region[k]]
        if -1 in reg or len(reg)==0: continue
        polys.append((i,sx,sy,vor.vertices[reg]))
    return polys

def draw_comb(ax,x,box,nsides,xlim,ylim,lw=0.6,seam_x=None,alpha=1.0):
    Lx,Ly=box
    pcs=[];fc=[]
    for sx in range(-1,2):
        for sy in range(-1,2):
            pass
    pol=cells(x,box,nsides)
    for (i,sx,sy,v) in pol:
        # polygon from Voronoi of 9 tiles: central tile (sx=sy=0) is exact; other tiles are exact copies when interior
        pass
    # build explicit: use only (0,0) tile polygons and translate by multiples
    base={i:v for (i,sx,sy,v) in pol if sx==0 and sy==0}
    for tx in range(-1,2):
        for ty in range(-1,2):
            for i,v in base.items():
                vv=v+np.array([tx*Lx,ty*Ly])
                if vv[:,0].max()<xlim[0] or vv[:,0].min()>xlim[1] or vv[:,1].max()<ylim[0] or vv[:,1].min()>ylim[1]: continue
                pcs.append(vv); fc.append(col(nsides[i]))
    pc=PolyCollection(pcs,facecolors=fc,edgecolors=INK,linewidths=lw,alpha=alpha)
    ax.add_collection(pc); ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.set_aspect('equal')

# ---------------- Figure 1: hero ------------------
s2=json.load(open('craftsman_T009_scan2.json'))
d=[q for q in s2 if q['nw']==16 and q['nd']==13 and q['ncol']==6 and q['K']==100.0][0]
x=np.array(d['x']); box=d['box']; ns=np.array(d['nsides']); A0=np.array(d['A0']); Lx,Ly=box
x1=6*np.sqrt(3)/2
cw=x1/2
fig=plt.figure(figsize=(9.2,6.6)); gs=fig.add_gridspec(1,3,width_ratios=[1.55,0.55,1.0],wspace=0.12)
ax=fig.add_subplot(gs[0]); 
draw_comb(ax,x,box,ns,(cw-5.9,cw+5.9),(-0.1,Ly+0.1))
ax.axvline(x1,color=INK,lw=0.8,ls=(0,(4,3)),alpha=0.6); ax.axvline(0,color=INK,lw=0.8,ls=(0,(4,3)),alpha=0.6)
ax.set_xticks([]);ax.set_yticks([]);
for s in ax.spines.values(): s.set_visible(False)
ax.text(cw,Ly+0.35,'worker\na = 5.2 mm (16 cells)',ha='center',va='bottom',fontsize=9,color=INK)
ax.text(cw-4.5,Ly+0.35,'drone\na = 6.4 mm',ha='center',va='bottom',fontsize=9,color=INK)
ax.text(cw+4.5,Ly+0.35,'drone\n(13 cells)',ha='center',va='bottom',fontsize=9,color=INK)
ax.set_title('a   relaxed foam, 16 : 13  (width ratio 1.23, area ratio 1.51)',loc='left',fontsize=10.5,fontweight='bold',color=INK,pad=36)
# legend
import matplotlib.patches as mp
h=[mp.Patch(fc=WAX,ec=INK,label='6-sided'),mp.Patch(fc=C5,ec=INK,label='5-sided'),mp.Patch(fc=C7,ec=INK,label='7-sided')]
ax.legend(handles=h,loc='lower center',ncol=3,frameon=False,bbox_to_anchor=(0.5,-0.06),fontsize=9)
# Vernier panel
axv=fig.add_subplot(gs[1]); 
w=x[(A0<1.0)&(x[:,0]>x1-0.9)&(x[:,0]<x1+0.2)]; dr=x[(A0>1.0)&(x[:,0]<x1+1.1)&(x[:,0]>x1-0.2)]
yw=np.sort(w[:,1]); yd=np.sort(dr[:,1])
axv.set_xlim(-1,1); axv.set_ylim(-0.1,Ly+0.1)
for y in yw: axv.plot([-0.9,-0.35],[y,y],color=INK,lw=1.1)
for y in yd: axv.plot([0.35,0.9],[y,y],color='#8a5a00',lw=1.1)
# connect
for y in yw:
    j=np.argmin(abs(yd-y)); axv.plot([-0.35,0.35],[y,yd[j]],color='#9a9a9a',lw=0.5)
axv.axis('off'); axv.set_title('b   Vernier\nrows at the seam',fontsize=10.5,fontweight='bold',color=INK,loc='center',pad=36)
axv.text(-0.62,-1.0,'%d'%len(yw),ha='center',color=INK,fontsize=11,fontweight='bold'); axv.text(0.62,-1.0,'%d'%len(yd),ha='center',color='#8a5a00',fontsize=11,fontweight='bold')
axv.text(0,-2.2,'16 − 13 = 3\nslipped rows\n= 3 pentagon–\nheptagon pairs',ha='center',va='top',fontsize=8.5,color=INK)
axv.set_ylim(-4.6,Ly+0.1)
# panel c: zoom of one seam
axz=fig.add_subplot(gs[2])
draw_comb(axz,x,box,ns,(x1-2.6,x1+2.6),(2.5,10.5),lw=1.0)
for i in np.where(ns!=6)[0]:
    for tx in (-1,0,1):
        p=x[i]+np.array([tx*Lx,0])
        if x1-2.6<p[0]<x1+2.6 and 2.5<p[1]<10.5:
            axz.text(p[0],p[1],str(ns[i]),ha='center',va='center',fontsize=9,color='white',fontweight='bold')
axz.set_xticks([]);axz.set_yticks([])
for s in axz.spines.values(): s.set_visible(False)
axz.set_title('c   zoom: 5–7 dislocations',loc='left',fontsize=10.5,fontweight='bold',color=INK,pad=36)
fig.text(0.5,0.02,'Voronoi foam, perimeter + area-stiffness energy, periodic box; seam along the cell-row direction. '
    'Defect count = row-count difference, with no other defects.',ha='center',fontsize=8.5,color='#555')
fig.savefig('figures/craftsman_T009_fig1_seam.png',bbox_inches='tight'); fig.savefig('figures/craftsman_T009_fig1_seam.svg',bbox_inches='tight'); plt.close(fig)

# ---------------- Figure 2: laws -------------------
o=json.load(open('craftsman_T009_scan.json'))
best={}
for q in o:
    k=q['nw']-q['nd']
    if k==0: continue
    key=(q['nw'],q['nd'])
    if key not in best or q['gamma']<best[key]['gamma']: best[key]=q
Mcol={12:'#C8553D',18:'#E1A100',24:'#3E8E7E',36:'#2F6E9E'}
fig,axs=plt.subplots(1,3,figsize=(11.5,3.9),gridspec_kw=dict(wspace=0.32))
ax=axs[0]
kk=np.arange(0,13)
ax.plot(kk,kk,color='#999',lw=1,ls=(0,(4,3)),label='$k$ (row counting)')
for q in o:
    k=q['nw']-q['nd']
    if k==0: continue
    ax.scatter(k,q['n5']/2,s=26,color=Mcol[q['nw']],alpha=0.55 if q['seed']>0 else 0.95,edgecolor='white',lw=0.4,zorder=3)
ax.set_xlabel('rows to absorb  $k=n_w-n_d$'); ax.set_ylabel('5–7 pairs per seam')
ax.set_title('Vernier count is exact for $r\\lesssim1.6$',loc='left',fontsize=10,fontweight='bold',color=INK)
for M,c in Mcol.items(): ax.scatter([],[],color=c,s=26,label='$M$ = %d cells'%M)
ax.legend(frameon=False,fontsize=7.5,loc='upper left')
ax.text(12.5,0.3,'above the line: extra pairs, r > 1.6\n(faded: other seeds)',fontsize=7.5,color='#777',ha='right')
ax.set_xlim(-0.3,12.6); ax.set_ylim(-0.3,17)
ax=axs[1]
for (nw,nd),q in best.items():
    k=nw-nd; rho=k/nw
    ax.scatter(rho,q['gamma'],s=30,color=Mcol[nw],edgecolor='white',lw=0.4,zorder=3)
rows=np.load('craftsman_T009_rows.npy')
ok=np.array([abs(r[5]-r[2])<1e-9 and r[7]==0 for r in rows])
rho=rows[:,3]; g=rows[:,6]
sel=ok&(rho<=0.3)
X=np.vstack([np.ones(sel.sum()),-np.log(rho[sel])]).T
cf=np.linalg.lstsq(X,g[sel]/rho[sel],rcond=None)[0]
rr=np.linspace(0.02,0.42,200)
ax.plot(rr,rr*(cf[0]-cf[1]*np.log(rr)),color=INK,lw=1.3,label=r'$\rho\,(A-B\ln\rho)$, $A$=%.2f, $B$=%.3f'%(cf[0],cf[1]))
ax.axvline(0.375,color='#bbb',lw=0.8,ls=(0,(2,2)))
ax.text(0.38,0.015,'row count\nfails',fontsize=7.5,color='#777',va='bottom')
ax.set_xlabel(r'dislocation density  $\rho=(1/a_w-1/a_d)\,a_w$'); ax.set_ylabel(r'seam energy  $\gamma/\Gamma$  [per length, units $a_w$]')
ax.set_title('Seam energy: smooth, no staircase',loc='left',fontsize=10,fontweight='bold',color=INK)
ax.legend(frameon=False,fontsize=7.5,loc='upper left')
ax=axs[2]
# energy per defect vs defect spacing D=1/rho
for (nw,nd),q in best.items():
    k=nw-nd; r=k/nw
    if abs(q['n5']/2-k)>1e-9 or q['oth']>0: continue
    ax.scatter(1/r,q['gamma']/r,s=30,color=Mcol[nw],edgecolor='white',lw=0.4,zorder=3)
D=np.linspace(2.2,40,200)
ax.plot(D,(cf[0]+cf[1]*np.log(D)),color=INK,lw=1.3,label=r'$A+B\ln D$')
ax.set_xscale('log'); ax.set_xticks([3,5,10,20,40]); ax.set_xticklabels(['3','5','10','20','40']); ax.minorticks_off(); ax.set_xlabel('defect spacing  $D=1/\\rho$  [cells]'); ax.set_ylabel(r'energy per dislocation  $\gamma/(\Gamma\rho)$')
ax.set_title('Per-defect energy grows ~ log D',loc='left',fontsize=10,fontweight='bold',color=INK)
ax.legend(frameon=False,fontsize=8,loc='lower right')
fig.savefig('figures/craftsman_T009_fig2_laws.png',bbox_inches='tight'); fig.savefig('figures/craftsman_T009_fig2_laws.svg',bbox_inches='tight'); plt.close(fig)

# ---------------- Figure 3: gallery of ratios -------------------
sel=[(24,23),(24,21),(24,18),(24,15),(24,14),(24,12)]
fig,axs=plt.subplots(1,6,figsize=(12,4.8),gridspec_kw=dict(wspace=0.04))
for ax,(nw,nd) in zip(axs,sel):
    q=[z for z in o if z['nw']==nw and z['nd']==nd and z['seed']==0][0]
    x=np.array(q['x']); box=q['box']; ns=np.array(q['nsides']); cs=6*np.sqrt(3)/2
    draw_comb(ax,x,box,ns,(cs-3.2,cs+3.2),(4,16),lw=0.5)
    ax.set_xticks([]);ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    r=nw/nd; k=nw-nd
    ax.set_title('$a_d/a_w$ = %.2f\n$k$ = %d,  pairs/seam = %g'%(r,k,q['n5']/2),fontsize=8.5,color=INK,pad=3)
    if q['n5']/2!=k: ax.set_title('$a_d/a_w$ = %.2f\n$k$ = %d,  pairs/seam = %g'%(r,k,q['n5']/2),fontsize=8.5,color=C5,pad=3)
fig.suptitle('Same seam, growing mismatch: dislocations crowd until the row count breaks',fontsize=11,fontweight='bold',color=INK,y=1.0)
fig.savefig('figures/craftsman_T009_fig3_gallery.png',bbox_inches='tight'); fig.savefig('figures/craftsman_T009_fig3_gallery.svg',bbox_inches='tight'); plt.close(fig)
print('ok')
