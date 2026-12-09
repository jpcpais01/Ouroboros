"""HERETIC T010 [C7]: effective consequences of Proposition B for integers, slope theta = log_3 2.
(i) For each convergent level n, list all length-q_n factors W of the slope-theta Sturmian language with p_n ones
    and test whether r_W = c_W/D_W is an integer (an integer r_W would be an integer cycle of length q_n).
(ii) Independent consistency check via Terras: for ell = 2q_{n+1}+q_n, every factor F of length ell of the
    slope-theta language is the parity prefix of exactly one residue class mod 2^ell; let N_F be its representative
    of least absolute value. Proposition B (b=1) predicts |N_F| > B_n := max{N : (*) holds}, unless some r_W is an
    integer. We print min_F log2|N_F| next to log2 B_n.
Exact integers; theta via 800-bit fixed point (guarded)."""
import math
from mpmath import mp, mpf, log, floor
mp.dps=300; P=800
theta=log(2)/log(3); A=int(floor(theta*mpf(2)**P)); ONE=1<<P
def conv(a,n):
    out=[];p0,q0,p1,q1=0,1,1,0;x=a
    for _ in range(n):
        ai=int(floor(x));p0,q0,p1,q1=p1,q1,ai*p1+p0,ai*q1+q0;out.append((p1,q1));x=1/(x-ai)
    return out
def factors(ell):
    # breakpoints of rho: {-k theta}, k=0..ell ; midpoints of arcs give all ell+1 factors (lower words)
    pts=sorted(((-k*A) % ONE) for k in range(ell+1)); pts.append(pts[0]+ONE)
    out=set()
    for a,b in zip(pts,pts[1:]):
        R=(a+b)//2
        out.add(tuple(((k+1)*A+R>>P)-((k*A+R)>>P) for k in range(ell)))
    return out
def residue(F):
    # unique r mod 2^ell with parity prefix F: x = -sum 2^{k_i}/3^{i+1} mod 2^ell
    ell=len(F); M=1<<ell; inv3=pow(3,-1,M); x=0; pw=inv3
    for k,c in enumerate(F):
        if c: x=(x-(pw<<k))%M; pw=pw*inv3%M
    return x if x < M//2 else x-M
def rW(W):
    pos=[i for i,c in enumerate(W) if c]; m=len(pos); q=len(W)
    return sum(3**(m-1-i)*2**pos[i] for i in range(m)), 2**q-3**m
C=conv(theta,14)
print(" n  q_n  p_n  q_n+1 | #W  integer r_W | ell=2Q+q  #F  min log2|N_F|  log2 B_n (Prop B, b=1)")
for n in range(2,10):
    p,q=C[n]; Q=C[n+1][1]
    Ws=[W for W in factors(q) if sum(W)==p]
    ints=[ (c//D) for W in Ws for (c,D) in [rW(W)] if c% D==0]
    ell=2*Q+q
    if ell<=2500:
        Fs=factors(ell); mn=min(math.log2(abs(residue(F))) if residue(F)!=0 else -1 for F in Fs)
        # B_n: largest N with Q-3 >= log2(3(3N+2Q))
        B=( (2**(Q-3))//3 - 2*Q)//3
        lb=math.log2(B) if B>0 else float('-inf')
        print(f"{n:2d} {q:4d} {p:4d} {Q:5d} | {len(Ws):3d} {str(ints):10s} | {ell:6d} {len(Fs):5d} {mn:10.1f}   {lb:10.1f}")
    else:
        print(f"{n:2d} {q:4d} {p:4d} {Q:5d} | {len(Ws):3d} {str(ints):10s} | (ell={ell} skipped)")
