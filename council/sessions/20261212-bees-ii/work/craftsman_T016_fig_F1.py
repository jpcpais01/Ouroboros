# F1: the collapse of the pedigree: proved lower-bound band below simulated T_MRCA and the first-moment curve, vs ln N.
import numpy as np, math, json, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from craftsman_T016_style import *
import craftsman_T016_table as TB
setup()
phi=TB.phi; lphi=TB.lphi
def lean_real(N): return math.log(N/(1+math.log(4*N)))/lphi-1          # closed form of lnB_lean = ln(1/2)
def tau_real(N): return TB.real_cross(TB.lnB_tau,N)
dense=json.load(open('craftsman_T016_t1_dense.json'))
De=np.array([d['e'] for d in dense]); Dt=np.array([d['t1'] for d in dense]); ok=np.isfinite(Dt); De,Dt=De[ok],Dt[ok]
sim={2:(10.857,10,12),3:(15.98,14,17),4:(20.95,20,21),5:(26.0,26,26),6:(31.33,31,32)}
dp={2:10.5543}
import os
for n in (300,500):
    f=f"craftsman_T016_dp{n}.log"
    if os.path.exists(f):
        l=open(f).readline().split()
        if len(l)>3 and l[0]=="N": dp[round(math.log10(n),3)]=float(l[3])
fig=plt.figure(figsize=(10.6,5.9))
gs=fig.add_gridspec(1,2,width_ratios=[1.55,1],wspace=0.20,left=0.065,right=0.985,top=0.865,bottom=0.19)
ax=fig.add_subplot(gs[0]); bx=fig.add_subplot(gs[1])
# ---------------- main panel: generations back vs ln N (time runs downward)
lnN=np.linspace(math.log(1e2),math.log(1e9),300); Ns=np.exp(lnN)
lean=np.array([lean_real(N) for N in Ns]); tau=np.array([tau_real(N) for N in Ns]); asym=lnN/lphi
m=De<=9.0001
ax.fill_between(lnN,0,lean,color=TEAL_XL,lw=0,zorder=0)
ax.fill_between(lnN,lean,tau,color=TEAL_L,alpha=0.75,lw=0,zorder=1)
ax.plot(lnN,lean,color=TEAL,lw=2.0,zorder=4)
ax.plot(lnN,tau,color=TEAL,lw=1.0,zorder=4)
ax.plot(lnN,asym,color=AMBER,lw=1.6,ls=(0,(5,3)),zorder=3)
ax.plot(De[m]*math.log(10),Dt[m],color=SLATE,lw=1.8,zorder=5)
# exact DP points and simulation
for e,v in dp.items(): ax.plot(e*math.log(10),v,marker="s",ms=5,mfc="white",mec=SLATE,mew=1.3,zorder=7)
for e,(mu,lo,hi) in sim.items():
    ax.plot([e*math.log(10)]*2,[lo,hi],color=INK,lw=1.2,zorder=6); ax.plot(e*math.log(10),mu,marker="o",ms=5.5,color=INK,zorder=8)
ax.set_xlim(4.4,21.2); ax.set_ylim(48,0)
ax.set_xlabel(r"$\ln N$   (N females and N males; top axis: N)"); ax.set_ylabel("generations back  t   (time runs downward)")
sec=ax.secondary_xaxis("top"); sec.set_xticks([math.log(10.0**e) for e in range(2,10)]); sec.set_xticklabels([f"$10^{e}$" for e in range(2,10)]); sec.spines["top"].set_visible(True); sec.tick_params(length=3,labelsize=8)
ax.text(4.75,0.7,"PROVED (Lean): in the shaded zone, fewer than t generations back, no single individual\n"
        r"can be an ancestor of everybody:  $P(T_{\rm MRCA}\leq t)\ \leq\ (N+M)\,e^{\,1-\min(N,\varphi M)/\varphi^{t+1}}$  (here $\leq 1/2$)",fontsize=8.0,color=TEAL,va="top",fontweight="bold",linespacing=1.5)
ax.text(20.9,47.7,r"BELIEVED: $T_{\rm MRCA}\sim\ln N/\ln\varphi$ (slope 2.078)",ha="right",va="bottom",fontsize=7.8,color=AMBER,fontweight="bold")
xg=10.2; yt=tau[np.argmin(abs(lnN-xg))]; ya=asym[np.argmin(abs(lnN-xg))]
ax.annotate("",xy=(xg,ya-0.3),xytext=(xg,yt+0.3),arrowprops=dict(arrowstyle="<->",color=SLATE,lw=0.9),zorder=9)
ax.annotate("the gap: price of saturation,\n"+r"$\log_\varphi\ln N+O(1)$ generations",xy=(xg,(ya+yt)/2),xytext=(4.7,29.5),fontsize=7.6,color=SLATE,ha="left",va="center",linespacing=1.4,
            arrowprops=dict(arrowstyle="-",color=SLATE,lw=0.7,shrinkA=2,shrinkB=3))
import matplotlib.lines as ml
hs=[ml.Line2D([],[],color=TEAL,lw=2.0,label="Lean theoremL bound = 1/2 (constant phi^-2)"),
    ml.Line2D([],[],color=TEAL,lw=1.0,label="same Chernoff bound at the exact tilt tau_t (Lean count_ua)"),
    ml.Line2D([],[],color=AMBER,lw=1.6,ls=(0,(5,3)),label="ln N / ln phi  (believed asymptote)"),
    ml.Line2D([],[],color=INK,marker="o",ms=5,lw=1.2,label="simulated T_MRCA, session I (mean, min-max)"),
    ml.Line2D([],[],color=SLATE,lw=1.8,label="first-moment t1: N(P_F+P_M)=1 (checked)"),
    ml.Line2D([],[],color=SLATE,marker="s",mfc="white",lw=0,ms=5,label="t1 by exact binomial DP")]
ax.legend(handles=hs,loc="lower left",bbox_to_anchor=(0.0,0.0),fontsize=7.3)
ax.set_title("(a) one pedigree, one threshold: collapse at the golden-ratio time",loc="left",fontweight="bold",pad=24)
# ---------------- right panel: offset  t - log_phi N  out to N = 10^100
lnN2=np.linspace(math.log(1e2),math.log(1e100),400); N2=np.exp(lnN2)
def off(f): return np.array([f(N)-math.log(N)/lphi for N in N2])
bx.plot(lnN2,off(lean_real),color=TEAL,lw=2.0)
bx.plot(lnN2,off(tau_real),color=TEAL,lw=1.0)
bx.fill_between(lnN2,off(lean_real),off(tau_real),color=TEAL_L,alpha=0.75,lw=0)
bx.plot(De*math.log(10),Dt-De*math.log(10)/lphi,color=SLATE,lw=1.6)
for e,(mu,lo,hi) in sim.items(): bx.plot(e*math.log(10),mu-e*math.log(10)/lphi,marker="o",ms=4.5,color=INK)
for e,v in dp.items(): bx.plot(e*math.log(10),v-e*math.log(10)/lphi,marker="s",ms=4.5,mfc="white",mec=SLATE,mew=1.2)
bx.axhline(0,color=AMBER,lw=1.4,ls=(0,(5,3)))
bx.set_xscale("log"); bx.set_xlim(4.2,260); bx.set_ylim(-10.5,5)
bx.set_xticks([5,10,20,50,100,230]); bx.set_xticklabels(["5","10","20","50","100","230"])
bx.set_xlabel(r"$\ln N$  (right end: $N=10^{100}$)"); bx.set_ylabel(r"offset  $t-\log_\varphi N$  (generations)")
bx.text(240,0.25,r"believed: $T_{\rm MRCA}-\log_\varphi N=O(1)$",ha="right",fontsize=7.6,color=AMBER,fontweight="bold")
bx.text(240,2.95,"first moment: +1.1 (N=100)\nto +2.5 (N=10^100), slowly rising",ha="right",va="bottom",fontsize=7.4,color=SLATE)
bx.text(4.6,-10.3,"proved bound:\noffset = -log_phi(1+ln 4N) + c\n(right slope, loses a log log)",ha="left",va="bottom",fontsize=7.2,color=TEAL,fontweight="bold")
bx.set_title("(b) the offset, from N = 100 to 10^100",loc="left",fontweight="bold",pad=24)
fig.suptitle("The collapse of the haplodiploid pedigree: no universal ancestor before $\\log_\\varphi N$ generations",x=0.012,ha="left",y=0.985,fontsize=12.5,fontweight="bold")
fig.text(0.012,0.048,"proved (Lean, Bees/Lower.lean, no sorry): the shaded bound, hence T_MRCA >= (1-o(1)) log_phi N for every sex ratio (c_1 >= 1/ln phi).",fontsize=7.0,color=SLATE)
fig.text(0.012,0.029,"checked (computation, r = 1): first-moment curve t1 (S(t)=N(P_F+P_M)=1; S is an exact union bound on P(T<=t), so t1 is rigorous where S is exact: DP at N="+", ".join(str(int(round(10**k))) for k in sorted(dp))+"), session-I simulation.",fontsize=7.0,color=SLATE)
fig.text(0.012,0.010,"believed, not proved: the matching upper half T_MRCA <= (1+o(1)) log_phi N, the bounded offset in (b), and the exact growth law of the offset (values beyond N=10^9: saddle-point method, validated against DP).",fontsize=7.0,color=SLATE)
for e_ in ("svg","png"): fig.savefig(f"figures/craftsman_T016_F1_collapse.{e_}",dpi=300 if e_=="png" else None)
