"""INTUITIONIST T013 (a2): adversarial threshold kappa_c(alpha) of the single-window game
(see intuitionist_T013_window_game.py).  Coarse rho grid at N0, refine around the worst rhos,
then follow the worst rhos to larger N.  Growth of min_rho B_N with N  <=> method works."""
import numpy as np, math, sys
from intuitionist_T013_window_game import word, best_margin
phi=(1+5**.5)/2
def worst(al,kappa,N,rhos):
    l=kappa/al; v=np.array([best_margin(word(al,r,N),l,N//2) for r in rhos]); return v
def scan(name,al,kappas,N0=600,Ns=(600,1200,2400),nr=1500):
    print(f"== {name} alpha={al:.6f}")
    for kappa in kappas:
        rh=(np.arange(nr)+.5)/nr
        v=worst(al,kappa,N0,rh); idx=np.argsort(v)[:6]
        cand=np.unique(np.concatenate([rh[i]+np.linspace(-1/nr,1/nr,9) for i in idx])%1)
        out=[]
        for N in Ns:
            w=worst(al,kappa,N,cand); out.append(w.min())
        print(f"  kappa={kappa:5.3f}: min_rho B_N = "+"  ".join(f"{N}:{x:7.1f}" for N,x in zip(Ns,out)),flush=True)
if __name__=="__main__":
    th=math.log(2)/math.log(3)
    which=sys.argv[1] if len(sys.argv)>1 else "golden"
    if which=="golden": scan("golden 1/phi^2",1/phi**2,[2.2,2.4,2.5,2.6,2.7,2.8])
    if which=="theta":  scan("theta",th,[2.4,2.6,2.8,3.0,3.2])
    if which=="silver": scan("silver [0;2,2,2,..]",2**.5-1,[2.2,2.4,2.5,2.6,2.7,2.8],Ns=(600,1200,2400))
    if which=="bronze": scan("[0;3,3,3,..]",( -3+13**.5)/2,[2.2,2.4,2.5,2.6,2.7,2.8,3.0],Ns=(600,1200,2400))
