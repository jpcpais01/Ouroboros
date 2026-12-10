# Check Parseval link: c_k = 3^k sum_x pi_k(x)^2 equals 1 + sum_{m<=k} S_m, S_m = sum_{units mod 3^m} |Phi_m|^2.
# pi_k = law of Syrac(Z/3^k), built by Tao's one-step recursion X = 2^{-a}(1+3X'), a~Geom(1/2).
import numpy as np
def syrac(k):
    if k==0: return np.array([1.0])
    prev=syrac(k-1); M=3**k; P=2*3**(k-1)
    x=np.arange(M); pi=np.zeros(M)
    inv2=pow(2,-1,M)
    w=np.array([0.5**a for a in range(1,P+1)]); w/= (1-0.5**P)/1.0; w*= (1-0.5**P)/w.sum()*1/(1-0.5**P)  # normalize
    w/=w.sum()
    t=1
    for a in range(1,P+1):
        t=(t*2)%M          # 2^a
        y=(t*x)%M          # 2^a x = 1+3X'
        ok=(y%3==1)
        pi[ok]+=w[a-1]*prev[((y[ok]-1)//3)%(3**(k-1))]
    return pi
K=8
pis=[syrac(k) for k in range(K+1)]
S=[None]
for m in range(1,K+1):
    F=np.fft.fft(pis[m]); u=[x for x in range(3**m) if x%3]
    S.append(float(np.sum(np.abs(F[u])**2)))
for k in range(1,K+1):
    ck=3**k*float(np.sum(pis[k]**2))
    print(f"k={k} sum pi={pis[k].sum():.15f} c_k={ck:.10f} 1+sum S={1+sum(S[1:k+1]):.10f} S_k={S[k]:.6f} incr={ck-(3**(k-1)*float(np.sum(pis[k-1]**2)) if k>1 else ck-1):.6f}")
