# F2: exact binomial chain, descendants of ONE founder (female) vs generation, N=1000 females + 1000 males; Fibonacci mean.
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from craftsman_T016_style import *
setup()
rng=np.random.default_rng(20261212)
N=1000; M=1000; K=24; R=4000; phi=(1+5**.5)/2
F=np.zeros((R,K+1),int); Ms=np.zeros((R,K+1),int); F[:,0]=1
for k in range(K):
    f=F[:,k]; m=Ms[:,k]
    p=1-(1-f/N)*(1-m/M)
    F[:,k+1]=rng.binomial(N,p); Ms[:,k+1]=rng.binomial(M,f/N)
D=F+Ms; Z=(F+Ms/phi)/phi**np.arange(K+1)
fib=[1,1]
for _ in range(K+2): fib.append(fib[-1]+fib[-2])
fibmean=np.array([fib[k+1] for k in range(K+1)],float)   # E[F_k+M_k] = Fib(k+2) with Fib(1)=Fib(2)=1  -> list index k+1
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.2,4.6),gridspec_kw=dict(width_ratios=[1.55,1],wspace=0.28))
ks=np.arange(K+1)
# cloud
jit=rng.uniform(-0.28,0.28,size=D.shape)
alive=D>0
for k in ks:
    d=D[:,k]; a=d>0
    ax.scatter(k+jit[a,k],d[a],s=4,color=TEAL,alpha=0.10,lw=0,rasterized=True,zorder=2)
# extinct strip (y=0.35)
ext=(D==0).mean(0)
ax.axhspan(0.05,0.62,color="#F1F5F9",zorder=0)
ax.scatter(ks[ext>0],np.full((ext>0).sum(),0.14),s=6+160*ext[ext>0],color=SLATE,alpha=0.6,lw=0,zorder=3)
ax.text(-0.4,0.37,f"extinct lineages: marker area = share of paths ({ext[-1]*100:.0f}% at the end; q_F = 0.300)",va="center",ha="left",fontsize=7.2,color=SLATE)
# quantiles of survivors
qs=[np.percentile(D[D[:,k]>0,k],[5,50,95]) if (D[:,k]>0).sum()>20 else [np.nan]*3 for k in ks]
qs=np.array(qs)
ax.fill_between(ks,qs[:,0],qs[:,2],color=TEAL_L,alpha=0.45,lw=0,zorder=1,label="5-95% of surviving lineages")
ax.plot(ks,qs[:,1],color=TEAL,lw=1.0,ls=(0,(1,1.5)),zorder=4,label="median of survivors")
ax.plot(ks,fibmean,color=INK,lw=2.0,zorder=5,label=r"exact mean $\mathrm{Fib}(k+2)$, rate $\varphi$ (infinite population)")
ax.plot(ks,D.mean(0),color=AMBER,lw=1.4,ls="--",zorder=6,label=f"mean of {R} exact-chain paths, N = {N}")
ax.axhline(N+M,color=GREY,lw=0.9,ls=(0,(4,3)),zorder=1); ax.text(K+3.2,N+M*1.12,"everybody: 2N = 2000",ha="right",fontsize=7.5,color=SLATE)
ax.set_yscale("log"); ax.set_ylim(0.05,3e5); ax.set_xlim(-0.6,K+3.4)
ax.set_yticks([1,10,100,1000,10000]); ax.set_yticklabels(["1","10","100","1000","10000"])
ax.set_xlabel("generation k after the founder"); ax.set_ylabel("descendants of one founder, F_k + M_k")
ax.set_title("(a) the descendant cloud: golden growth, then saturation",loc="left",fontweight="bold")
leg=ax.legend(loc="upper left",bbox_to_anchor=(0.0,1.0),fontsize=7.6,handlelength=2.2)
# (b) tail of W_k: exact Poisson-chain pmf (C1, K=2500) vs saddle point of the tower MGF
from craftsman_T016_tower import br_neglogP
R=np.load("craftsman_T010_wtail_K2500.npy"); xs_=np.array([2,3,5,8,10,12,15,20,25,30,40,50,60])
for k,c in {6:GREY,8:SLATE,10:TEAL}.items():
    m=(xs_*phi**k<0.8*1.39*2500)&(xs_<=20)
    bx.plot(xs_[m],-np.log(R[k-1][m]),color=c,lw=1.6,marker="o",ms=3,label=f"exact pmf of the Poisson chain, k = {k}")
xb=np.linspace(4,20,30); bx.plot(xb,[br_neglogP(x)[0] for x in xb],color=AMBER,lw=1.8,ls="--",label=r"saddle point of the tower MGF ($k=\infty$)")
bx.set_xlim(0,21); bx.set_ylim(0,25)
bx.set_xlabel("x"); bx.set_ylabel(r"$-\ln P(W_k>x)$"); 
bx.set_title("(b) the tail of the normalised count",loc="left",fontweight="bold")
bx.legend(loc="upper left",fontsize=7.4)
bx.text(0.98,0.05,"W_k = (F_k+M_k/phi)/phi^k, E W_k = 1.\nThe heavy right tail of W sets the offset\nof the first-moment curve (Fig. F1).",transform=bx.transAxes,ha="right",va="bottom",fontsize=7.4,color=SLATE)
fig.text(0.012,0.012,"proved: E[F_k+M_k]=Fib(k+2) (Lean, Bees/Fib.lean: mean matrix power); the kernel F'~Bin(N,1-(1-F/N)(1-M/N)), M'~Bin(N,F/N) (N females, N males) is exact.   "
         "checked: 4000 sampled chain paths (this figure; seed 20261212).",fontsize=7.2,color=SLATE)
fig.suptitle("Descendants of one founder in the haplodiploid pedigree: the exact binomial chain",x=0.012,ha="left",fontsize=11.5,fontweight="bold",y=0.995)
fig.subplots_adjust(left=0.07,right=0.985,top=0.88,bottom=0.15)
for ext_ in ("svg","png"): fig.savefig(f"figures/craftsman_T016_F2_descendant_cloud.{ext_}",dpi=300 if ext_=="png" else None)
print("ext frac last",ext[-1],"mean last",D.mean(0)[-1],"mean at 10",D.mean(0)[10],fibmean[10])
