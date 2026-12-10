# INTUITIONIST T013: exact first moment for the TWO-mirror class "+" (folded twice).
# w palindromic: w_y = w_{n-1-y}; (w_0..w_{n/2-1}) is a uniformly random permutation of the K=n/2 odd values.
# Events = degenerate row triples of the full folded sequence, counted once per orbit under y -> n-1-y.
import numpy as np, math, sys
def moment(n):
    K=n//2; W=np.arange(1,n,2); E=0.0
    W1=W[:,None]; W3=W[None,:]
    def r(y): return min(y,n-1-y)   # representative half-row
    for y1 in range(n):
        for y2 in range(y1+1,n):
            for y3 in range(y2+1,n):
                p,q=y2-y1,y3-y2; s=p+q; A=W1*q; C=W3*p
                R=[r(y1),r(y2),r(y3)]
                cnt=0.0
                for t in (A+C,np.abs(A-C)):
                    ok=(t%s==0); w2=t//s; ok&=(w2%2==1)&(w2>=1)&(w2<=n-1)
                    # consistency: rows with same representative must carry same value; different reps -> different values
                    vals=[W1+0*W3, w2, W3+0*W1]
                    good=ok.copy()
                    for i in range(3):
                        for j in range(i+1,3):
                            if R[i]==R[j]: good&=(vals[i]==vals[j])
                            else: good&=(vals[i]!=vals[j])
                    # probability: number of distinct reps d -> 1/(K)_d
                    d=len(set(R))
                    pr=1.0
                    for i in range(d): pr/= (K-i)
                    # each (w1,w3) pair counted; w2 determined
                    cnt+=pr*np.sum(good)
                E+=cnt
    E/=2   # each event counted twice (triple and its mirror image)
    return E, math.lgamma(K+1)
print(' n    E    ln#(=lnK!)  ratio   ln(E#sol)')
for n in [int(a) for a in sys.argv[1:]]:
    E,L=moment(n); print(f'{n:3d} {E:8.2f} {L:8.2f} {E/L:7.3f} {L-E:8.2f}',flush=True)
