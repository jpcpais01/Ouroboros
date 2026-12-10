# ARCHITECT idea round: test the "first-moment randomness principle" on orbits that (empirically) diverge:
# T_d(x)=x/2 (x even), (d x+1)/2 (x odd). For d=5,7,9,11 typical orbits grow; record density of odd steps,
# normalized deviation (m_k-k/2)/sqrt(k/4), LIL ratio, block frequencies (length 1..8, chi^2 per dof).
import math, sys
def run(d, x0, K):
    x=x0; m=0; bits=[]; maxlil=0.0; checkpoints={}
    for k in range(1,K+1):
        b=x&1; bits.append(b)
        if b: x=(d*x+1)>>1; m+=1
        else: x>>=1
        if x<=1: return None
        if k>=100:
            dev=(m-k/2)/math.sqrt(k/4)
            lil=abs(m-k/2)/math.sqrt(2*(k/4)*math.log(math.log(k)))
            maxlil=max(maxlil,lil) if k>=1000 else maxlil
        if k in (10**3,10**4,10**5,K): checkpoints[k]=(m/k,(m-k/2)/math.sqrt(k/4))
    # block frequencies
    chis=[]
    for L in range(1,9):
        cnt=[0]*(1<<L); w=0
        for i,b in enumerate(bits):
            w=((w<<1)|b)&((1<<L)-1)
            if i>=L-1: cnt[w]+=1
        N=sum(cnt); E=N/(1<<L)
        chis.append(sum((c-E)**2/E for c in cnt)/((1<<L)-1))
    return checkpoints, maxlil, chis, x.bit_length()
K=int(sys.argv[1]) if len(sys.argv)>1 else 200000
for d in (5,7,9,11):
    thr=math.log(2)/math.log(d)
    for x0 in (7,9,17,27,31):
        r=run(d,x0,K)
        if r is None: print(f"d={d} x0={x0}: reached 1 (or cycle<=1)"); continue
        cp,lil,chis,bl=r
        s=" ".join(f"k={k}:dens={a:.5f},z={z:+.2f}" for k,(a,z) in sorted(cp.items()))
        print(f"d={d} thr=log_d2={thr:.4f} x0={x0} bits(x_K)={bl} | {s} | maxLIL(k>=1e3)={lil:.3f} | chi2/dof L1..8: "+",".join(f"{c:.2f}" for c in chis))
