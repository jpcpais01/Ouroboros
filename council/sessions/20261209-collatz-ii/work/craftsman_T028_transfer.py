# CRAFTSMAN T028: how deep does the Green law a*d(a) ~ kappa*g_K(a mod 3^K) hold?
# d(a) = #{m in (X/2,X]: orbit visits a}/(X/2), X=8e8 (Heretic's /tmp/hw/V8e8.bin, a <= 3.2e7).
# g_K from /tmp/cw/g_k{K}.bin (craftsman_T017_gk.c). For each dyadic block of a and each K:
#   L1 relative discrepancy  D_K = sum|w - lam g_K| / sum w,  w = a d(a), lam fitted per block,
#   and the Poisson noise floor of D.
import numpy as np, math
X=8e8; V=np.fromfile('/tmp/hw/V8e8.bin',dtype=np.uint32)
A=len(V)-1
Ks=[3,5,7,9,10,11,12,13,14,15,16,17]
G={K:np.memmap(f'/tmp/cw/g_k{K}.bin',dtype=np.float64,mode='r') for K in Ks}
kappa=2/math.log(4/3)
print("kappa=%.4f"%kappa)
blocks=[(2**e,2**(e+1)) for e in range(14,25)]
print("block      log3(a)  lam(K=17)  " + "  ".join("D_%d"%K for K in Ks) + "   noise")
for lo,hi in blocks:
    a=np.arange(lo,min(hi,A+1),dtype=np.int64); a=a[a%3!=0]
    cnt=V[a].astype(float); w=a*cnt/(X/2)
    row=[]
    for K in Ks:
        g=np.asarray(G[K][a%3**K])
        lam=w.sum()/g.sum()
        row.append((np.abs(w-lam*g).sum()/w.sum(),lam))
    noise=(np.sqrt(2/np.pi)*np.sqrt(cnt)*a/(X/2)).sum()/w.sum()
    print("[2^%d,2^%d) %5.2f  %7.3f  "%(int(math.log2(lo)),int(math.log2(lo))+1,math.log(lo*1.414,3),row[-1][1])+"  ".join("%.3f"%r[0] for r in row)+"   %.3f"%noise)
# spikes: a = t*3^j - 1 : ratio w/(lam g_K) for K=12,15,17 and full depth
# pointwise spread of w/(lam g_17) in the top block
lo,hi=2**23,2**24; a=np.arange(lo,hi,dtype=np.int64); a=a[a%3!=0]
w=a*V[a].astype(float)/(X/2); g=np.asarray(G[17][a%3**17]); lam=w.sum()/g.sum(); r=w/(lam*g)
print("\nblock [2^23,2^24): quantiles of w/(lam*g17):",np.round(np.quantile(r,[0,.001,.01,.1,.5,.9,.99,.999,1]),3))
print("max w/kappa in block = %.2f at a=%d ; max g17 over same a = %.2f"%(w.max()/kappa,a[w.argmax()],g.max()))
print("\nspikes a=t*3^j-1 (t small, a<=A): w=a d(a), compare kappa*g_K(a)")
for j in range(8,16):
    for t in [1,2,4,5,7]:
        a=t*3**j-1
        if a>A or a%3==0: continue
        w=float(a)*float(V[a])/(X/2)
        print("j=%2d t=%d a=%9d  w/kappa=%9.3f  g12=%9.3f g15=%9.3f g17=%9.3f  count=%d"%(j,t,a,w/kappa,G[12][a%3**12],G[15][a%3**15],G[17][a%3**17],V[a]))

# block maxima of w/kappa against the 3-adic model's maximum at depth k=log_3(a):
#   true model max  1.4621*1.5^k ; proven model bound 2*(11/7)^(k-1)
print("\nblock maxima vs 3-adic model at depth log_3 a")
print("block       argmax a     max w/kappa   model max   ratio   proven bound  ratio   max d*a^0.5")
for e in range(12,25):
    lo,hi=2**e,2**(e+1); a=np.arange(lo,min(hi,A+1),dtype=np.int64)
    w=a*V[a].astype(float)/(X/2); i=w.argmax(); am=a[i]; k=math.log(am,3)
    mm=1.4621*1.5**k; pb=2*(11/7)**(k-1)
    print("[2^%d,2^%d) %10d  %10.1f  %10.1f  %6.2f  %10.1f  %6.2f   %.2f"%(e,e+1,am,w[i]/kappa,mm,w[i]/kappa/mm,pb,w[i]/kappa/pb,w[i]/am*am**0.5))
