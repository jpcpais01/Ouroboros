"""SKEPTIC T016: test C-005 (C-I3: inf over Sturmian words of E(u)=phi, threshold kappa_c=phi^2=2.618)
against Bugeaud-Kim (Trans. AMS 371 (2019), arXiv:1510.00279): Thm 3.4 rep(s)<=sqrt(10)-3/2 for every Sturmian s,
equality for slope (sqrt10-2)/3=[0;2,1,1,2,1,1,...], intercept 1/3; Lemma 10.3 rep=dio/(dio-1).
So inf dio = 5/3+4sqrt(10)/15 = 2.50997 and inf E = dio-1 = 1.50997 < phi.
We (1) compute E_N(u)=max over maximal periodic windows [s,s+L) (period P, s+P>=Pmin) of (L-P)/(s+P) directly,
(2) run INTUITIONIST's own game (same code) at kappa=2.45, 2.55 on the Bugeaud-Kim word, vs golden slope."""
import numpy as np, math, sys
from intuitionist_T013_window_game import word, best_margin
phi=(1+5**.5)/2
aBK=(10**.5-2)/3
def Eprofile(u, Pmin_list):
    N=len(u); out={}
    best={pm:0.0 for pm in Pmin_list}
    for q in range(1,N//2+1):
        eq=(u[:-q]==u[q:]).astype(np.int8)
        d=np.diff(np.concatenate([[0],eq,[0]])); st=np.nonzero(d==1)[0]; en=np.nonzero(d==-1)[0]
        if len(st)==0: continue
        L=(en-st)+q; ok=(st+L)<N   # window must be maximal inside the prefix (not truncated)
        st,L=st[ok],L[ok]
        if len(st)==0: continue
        r=(L-q)/(st+q)
        for pm in Pmin_list:
            sel=(st+q)>=pm
            if sel.any(): best[pm]=max(best[pm],r[sel].max())
    return best
if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 6000
    print("target inf E = 2/3+4sqrt10/15 =",2/3+4*10**.5/15, " phi =",phi)
    cands={"BK slope, rho=1/3":(aBK,1/3),"BK slope, rho=1/3+a":(aBK,1/3+aBK),"BK slope, rho=1/3-a":(aBK,1/3-aBK),
           "BK slope, rho=2/3":(aBK,2/3),"BK slope, rho=0":(aBK,0.0)}
    Pm=[50,200,800]
    for name,(a,r) in cands.items():
        print(f"{name:22s} E_N (s+P>=50,200,800):", {k:round(v,4) for k,v in Eprofile(word(a,r%1,N),Pm).items()},flush=True)
    # adversarial intercept scan at BK slope and golden slope
    for name,a in [("BK slope",aBK),("golden 1/phi^2",1/phi**2)]:
        rh=(np.arange(300)+.5)/300
        vals=[(Eprofile(word(a,r,2000),[200])[200],r) for r in rh]
        vals.sort(); print(f"{name}: min_rho E_2000(s+P>=200) over 300-pt grid = {vals[0][0]:.4f} at rho={vals[0][1]:.4f}; median {vals[150][0]:.4f}",flush=True)
