# SCHOLAR T025: test the Mandelbrot-cascade reading of Heretic's end measure mu_r.
# d(a) = visits/(X/2) (window (X/2,X]), accelerated T. Tree: kids(x) = 2x, and (2x-1)/3 if x%3==2.
# (1) mu-typical rays: from root 4 choose child w.p. d(child)/sum d(children). Prediction (cascade
#     entropy = forward Haar drift): -(1/N) log d(x_N) -> (1/2) log(4/3) = 0.1438 per accelerated step,
#     and log x_N / N -> same constant (so x_N d(x_N) stays O(1): Green law).
# (2) local-dimension spread: distribution of -(log d)/N at fixed N over sampled rays (multifractality);
#     greedy ray (Heretic) gave ~0.075.
import numpy as np, sys, math, random
X=int(sys.argv[1]); fn=sys.argv[2]; AREL=int(sys.argv[3]) if len(sys.argv)>3 else 4_000_000
V=np.fromfile(fn,dtype=np.uint32).astype(np.float64); A=len(V)-1
d=V/(X/2); kap=2/math.log(4/3); pred=0.5*math.log(4/3)
def kids(x):
    k=[2*x]
    if x%3==2: k.append((2*x-1)//3)
    return k
random.seed(1)
R=20000; Ns=[int(v) for v in (sys.argv[4].split(",") if len(sys.argv)>4 else "20,40,60,80".split(","))]
res={N:[] for N in Ns}; xs={N:[] for N in Ns}; Ld={N:[] for N in Ns}
stopped=0
for r in range(R):
    x=4; N=0
    while N<max(Ns):
        ks=kids(x)
        if max(ks)>AREL: break
        w=[d[k] for k in ks]; s=sum(w)
        if s<=0: break
        u=random.random()*s
        x = ks[0] if u<w[0] else ks[1]
        N+=1
        if N in res:
            res[N].append(-math.log(d[x])/N); xs[N].append(math.log(x)/N); Ld[N].append(x*d[x]/kap)
    if N<max(Ns): stopped+=1
print("# X=%d  rays=%d  stopped early (left table)=%d  prediction (1/2)log(4/3)=%.4f"%(X,R,stopped,pred))
print("# N  #rays  mean -logd/N  sd   q01  q50  q99 | mean logx/N | median x*d/kappa  q05 q95")
for N in Ns:
    a=np.array(res[N]); b=np.array(xs[N]); c=np.array(Ld[N])
    if len(a)==0: continue
    print("%3d %6d  %.4f  %.4f  %.4f %.4f %.4f | %.4f | %.3f %.3f %.3f"%(N,len(a),a.mean(),a.std(),*np.quantile(a,[.01,.5,.99]),b.mean(),*np.quantile(c,[.5,.05,.95])))
