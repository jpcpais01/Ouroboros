# Analysis of craftsman_T019_window.c: finite-window fat points A_X(u), u in [X,1.5X+1), and K-step gates.
import numpy as np
print("Columns: L | mean A | max A | maxA/sqrtX | Pareto: t^2 N(t)/X at t=2^4,2^6,2^8,2^10 | tail slope | q_X=sum A^2/X^2 | X*q_X/L")
G={}
for S in (1,-1,5):
    print(f"\n===== 3x{S:+d} =====")
    for L in range(14,29):
        X=2**L
        A=np.fromfile(f"/tmp/cr/win{S}_{L}_A.bin",dtype=np.uint32).astype(np.float64)
        st=np.fromfile(f"/tmp/cr/win{S}_{L}_stay.bin",dtype=np.uint8)
        u=X+np.arange(len(A)); el=(u%5!=0) if S==5 else np.ones(len(A),bool)
        A=A[el]; st=st[el]; Xe=X*(0.8 if S==5 else 1.0)
        As=np.sort(A)[::-1]
        def Nt(t): return np.searchsorted(-As,-t,side='right')
        par=[t*t*Nt(t)/Xe for t in (2**4,2**6,2**8,2**10)]
        ts=2.0**np.arange(4,np.log2(max(As[0],32))-1.5,0.5); Ns=np.array([Nt(t) for t in ts])
        g=Ns>0; sl=np.polyfit(np.log(ts[g]),np.log(Ns[g]),1)[0] if g.sum()>2 else np.nan
        q=(A**2).sum()/Xe**2
        print(f"L={L:2d} | {A.mean():6.3f} | {As[0]:9.0f} | {As[0]/np.sqrt(Xe):6.2f} | "+" ".join(f"{p:6.3f}" for p in par)+f" | {sl:6.3f} | {q:.3e} | {Xe*q/L:6.3f}")
        G[(S,L)]=(A,st,Xe)
print("\nGates: g_K=P(stay>K) over window; 2^{0.05K} g_K; flux Phi_K=sum_{stay>K}A/X; r_K=Phi_K/(g_K*mean-flux) [=1 if past (A) and future (stay) independent]")
for S in (1,-1,5):
    print(f"\n===== 3x{S:+d} =====")
    for L in (16,20,24,26,28):
        A,st,Xe=G[(S,L)]; tot=A.sum()/Xe
        row=[]
        for K in (4,8,12,16,20,24,32):
            gk=(st>K).mean(); ph=A[st>K].sum()/Xe; r=ph/(gk*tot) if gk>0 else np.nan
            row.append(f"K={K}: g={gk:.2e} ({gk*2**(0.05*K):.2f}) Phi={ph:.2e} r={r:.2f}")
        print(f"L={L} totflux={tot:.3f}\n   "+"\n   ".join(row))
