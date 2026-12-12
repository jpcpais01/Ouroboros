# C2 table: N = 10^2..10^9, r = 1 (N females, N males).  Lean bound, exact-tau bound, first-moment t1, session-I simulation.
# Bounds are P(T_MRCA<=t) <= B(t), increasing in t; "largest t with B<=1/2" = last t where the bound still certifies P<=1/2.
import numpy as np, math, json, csv, os
phi=(1+5**.5)/2; lphi=math.log(phi); HALF=math.log(0.5)
TAU=[1.0]
for _ in range(600): TAU.append(math.log1p(TAU[-1]/phi))
lnB_lean=lambda N,t: math.log(2*N)+1-N/phi**(t+1)           # theoremL (Lean), M=N: min(N,phi M)=N, (N+M)=2N
lnB_tau =lambda N,t: math.log(2*N)+1-TAU[t]*phi*N            # same Chernoff exponent with the exact tilt tau_t (X_full=phi*N)
def largest_t(lb,N):
    t=-1
    while lb(N,t+1)<=HALF: t+=1
    return t
def real_cross(lb,N):
    t=largest_t(lb,N); a,b=lb(N,t),lb(N,t+1)
    return t+(HALF-a)/(b-a)
def main():
    S1="/home/user/Ouroboros/council/sessions/20261211-bees/work/data/"
    sim={2:(10.857,10,12,300,"t16_haplo_r1_K2048.json (all individuals sampled, K>=N)"),
         3:(15.98,14,17,200,"t16_haplo_r1_K2048.json"),
         4:(20.95,20,21,60,"t16_haplo_r1_K2048.json (skeptic_T019 exact-verified: 21, n=8)"),
         5:(26.00,26,26,16,"t16_haplo_r1_K2048.json (16 runs, all 26); skeptic_T019 n=8 all 26"),
         6:(31.33,31,32,6,"t16_haplo_big.json (6 runs)")}
    dp={2:10.5543,2.477:12.9875,2.699:14.1471}
    for n in (300,500):
        f=f"craftsman_T016_dp{n}.log"
        if os.path.exists(f):
            l=open(f).readline().split()
            if len(l)>3 and l[0]=="N": dp[round(math.log10(n),3)]=float(l[3])
    W={d['e']:d['t1'] for d in json.load(open('craftsman_T016_t1_curve.json'))}
    rows=[]
    for e in range(2,10):
        N=10.0**e
        r=dict(log10N=e,N=int(N),lnN=round(math.log(N),4),log_phi_N=round(math.log(N)/lphi,3),
               lean_t_int=largest_t(lnB_lean,N),lean_t_real=round(real_cross(lnB_lean,N),3),
               tau_t_int=largest_t(lnB_tau,N),tau_t_real=round(real_cross(lnB_tau,N),3),
               t1_exactDP=dp.get(e,""),t1_Whybrid=round(W[e],3))
        r["t1_used"]=r["t1_exactDP"] if r["t1_exactDP"]!="" else r["t1_Whybrid"]
        r["t1_method"]="exact binomial DP" if r["t1_exactDP"]!="" else "W-hybrid (saddle-point tower MGF + mean field + exact last step)"
        s=sim.get(e)
        r.update(sim_mean=s[0] if s else "",sim_min=s[1] if s else "",sim_max=s[2] if s else "",sim_runs=s[3] if s else "",sim_source=s[4] if s else "not simulated in session I")
        rows.append(r)
    with open('craftsman_T016_C2_table.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    for r in rows: print(r["log10N"],r["log_phi_N"],r["lean_t_int"],r["lean_t_real"],r["tau_t_int"],r["tau_t_real"],r["t1_exactDP"],r["t1_Whybrid"],r["sim_mean"])

if __name__=='__main__': main()
