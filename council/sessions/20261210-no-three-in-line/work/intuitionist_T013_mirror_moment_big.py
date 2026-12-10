# Same exact first moment as intuitionist_T013_mirror_moment.py, vectorised (numpy) for larger n.
import numpy as np, math, sys
def moment(n):
    K=n//2; W=np.arange(1,n,2)
    pd=(2/n)*(2/(n-1))*(2/(n-2)); pe=(2/n)*(1/(n-1))*(2/(n-2))
    W1=W[:,None]; W3=W[None,:]; E=0.0
    for p in range(1,n-1):
        for q in range(1,n-p):
            m=n-p-q; s=p+q; A=W1*q; C=W3*p
            tot=0.0
            for t in (A+C, np.abs(A-C)):
                ok=(t%s==0); w2=t//s; ok&=(w2%2==1)&(w2>=1)&(w2<=n-1)
                if p*W1.shape[0]==0: pass
                eq=(w2==W1)|(w2==W3)|(W1==W3)
                # all-equal can't be degenerate-with-ok except t=A+C with w1=w3=w2 (column triple): exclude
                alleq=(w2==W1)&(W1==W3)
                both=ok&~alleq
                tot+=pd*np.sum(both&~eq)+pe*np.sum(both&eq)
            # avoid double counting when A+C == |A-C| (impossible since A,C>0)
            E+=m*tot
    return E, math.lgamma(n+1)-K*math.log(2)
for n in [int(a) for a in sys.argv[1:]]:
    E,L=moment(n); print(f'n={n} E={E:.2f} ln#={L:.2f} ratio={E/L:.4f} ln(E#sol)={L-E:.2f}',flush=True)
