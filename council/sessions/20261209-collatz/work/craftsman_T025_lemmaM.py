"""CRAFTSMAN T025: independent audit of HERETIC T022 Lemma M / Theorem F / Corollary L (C-007, C-010).
Independent of heretic_T022_morph.py and skeptic_T019_*: words from exact isqrt floors AND from Bugeaud-Kim's
own M_k recursion; repetitions from my own online suffix automaton (craftsman_T025_sam.c), which gives
ell[j] = longest suffix of x[0..j] occurring earlier; the window it defines has s+P = j+1-ell[j], overhang ell[j],
so E(x) = limsup_j ell[j]/(j+1-ell[j]) exactly (dio = 1+E).
[A] constants (60 digits)  [B] BK convention  [C] SAM vs brute force  [D] theta, parsing, mechanical/balance
[E] E-block maxima for u*, theta_10 u*, w'=theta_1 theta_10 u*, controls  [F] window lifts  [G] rep blocks."""
import mpmath as mp, numpy as np, subprocess, math, random, sys
from math import isqrt
mp.mp.dps = 60
SAM = "/tmp/cr/sam"
out = lambda *a: print(*a, flush=True)

# ---------- [A] constants
b = (mp.sqrt(10)-2)/3; rep = mp.sqrt(10)-mp.mpf(3)/2; mu = rep/(rep-1)
out("[A] beta*=", mp.nstr(b,20), " fixed pt of [0;2,1,1,x]:", mp.nstr(b - 1/(2+1/(1+1/(1+b))),5))
out("    mu*=rep*/(rep*-1)=", mp.nstr(mu,20), " 5/3+4sqrt10/15 diff", mp.nstr(mu-(mp.mpf(5)/3+4*mp.sqrt(10)/15),5))
L7 = mp.log(7,2); a7 = mu/L7
out("    alpha_7=mu*/log2 7=", mp.nstr(a7,15), "  alpha_9=", mp.nstr(mu/mp.log(9,2),6), " alpha_11=", mp.nstr(mu/mp.log(11,2),6),
    " alpha_5=", mp.nstr(mu/mp.log(5,2),6))
for a in range(6,13):
    al = (a+b)/(a+1+b)
    out(f"    prefix (1,{a}): slope {mp.nstr(al,10)}  kappa7-mu* = {mp.nstr(al*L7-mu,6)}")
ap = (10+b)/(11+b); out("    alpha'=", mp.nstr(ap,12), " kappa_7(alpha')=", mp.nstr(ap*L7,10), " 1/(1+1/(10+b)) diff", mp.nstr(ap-1/(1+1/(10+b)),5))
out("    kappa/(kappa-1) at alpha'=", mp.nstr(ap*L7/(ap*L7-1),8), " vs rep*", mp.nstr(rep,8))

# ---------- [B] words
def mech(N, c):   # x_n = F(n+1)-F(n), F(k)=floor(k*beta*+c/3)=(isqrt(10k^2)-2k+c)//3, n=0..N-1 ; exact (k sqrt10 irrational)
    F = [(isqrt(10*k*k)-2*k+c)//3 for k in range(N+1)]
    return bytes(48+F[k+1]-F[k] for k in range(N))
NU = 400000
u = mech(NU, 1)                     # our standard lower mechanical s_{beta*,1/3}, index from 0
def bk_word(N):                     # BK: M0=0, M1=0^{a1-1}1, M_{k+1}=M_k^{a_{k+1}} M_{k-1}; s'=1 M0 M1 M2 ...
    A = [2,1,1]*200; M = [b"0", b"0"*(A[0]-1)+b"1"]; W = b"1"+M[0]+M[1]; k = 1
    while len(W) < N:
        M.append(M[k]*A[k] + M[k-1]); k += 1; W += M[k]
    return W[:N]
s_bk = bk_word(NU-1)
out("[B] BK s' first 12:", s_bk[:12].decode(), "(paper: 100101001001)")
out("    BK formula n>=1 == our u*[1:] :", s_bk == u[1:], "; u*[0]=", chr(u[0]), " so u* = 0.s' (one-letter prefix; E is tail-invariant)")
out("    freq of '1' in u*:", u.count(b"1")/NU, " beta*=", float(b))

# ---------- [C] SAM
def ell(x):
    open("/tmp/cr/w.bin","wb").write(x); subprocess.run([SAM,"/tmp/cr/w.bin","/tmp/cr/e.bin"],check=True)
    return np.fromfile("/tmp/cr/e.bin", dtype=np.int32)
def ell_brute(x):
    r=[]
    for j in range(len(x)):
        L=0
        for l in range(j,0,-1):
            if x.find(x[j-l+1:j+1]) < j-l+1: L=l; break
        r.append(L)
    return r
random.seed(1); bad=0
for t in range(300):
    n=random.randint(1,70); x=bytes(random.choice(b"01") for _ in range(n)) if t%2 else u[random.randint(0,999):][:n]
    bad += list(ell(x)) != ell_brute(x)
out("[C] SAM vs brute force on 300 words (random + Sturmian factors):", bad, "mismatches")

# ---------- [D] theta / parse / balance / mechanical
def theta(x,a): m={48:b"0"*(a-1)+b"1",49:b"0"*a+b"1"}; return b"".join(m[c] for c in x)
def parse(y,a):
    B=[0]+[j+1 for j in range(len(y)) if y[j]==49]
    gaps=np.diff(B); assert set(gaps.tolist()) <= {a,a+1}
    return B, bytes((48+g-a) for g in gaps.tolist())
v = theta(u,10); w = theta(v,1)
Bv, uu = parse(v,10); Bw, vv = parse(w,1)
out("[D] |u*|,|v|,|w'| =", len(u), len(v), len(w), "; parse(theta_10 u*)==u*:", uu==u, " parse(w')==v:", vv==v)
def disc(x, beta):
    c=np.cumsum(np.frombuffer(x,dtype=np.uint8)-48); e=c-beta*np.arange(1,len(x)+1); e=np.concatenate([[0.0],e]); return e.max()-e.min()
bv = 1/(10+float(b))
out("    freq: v", v.count(b"1")/len(v), "vs 1/(10+b)", bv, ";  w'", w.count(b"1")/len(w), "vs alpha'", float(ap))
out("    discrepancy D: u*", round(disc(u,float(b)),6), " v", round(disc(v,bv),6), " w'", round(disc(w,float(ap)),6))
def balanced(x, Lmax):
    c=np.concatenate([[0],np.cumsum(np.frombuffer(x,dtype=np.uint8)-48)]); worst=0
    for L in range(1,Lmax+1):
        d=c[L:]-c[:-L]; worst=max(worst,int(d.max()-d.min()))
    return worst
out("    balance (max over lengths<=1500 of max-min #1s) on 1e6-prefix of w':", balanced(w[:10**6],1500))
# intercept interval: c_n = #1 in w[0,n) must equal floor(n alpha'+rho), rho in [0,1)
c=np.concatenate([[0],np.cumsum(np.frombuffer(w,dtype=np.uint8)-48)]).astype(np.float64)
nn=np.arange(len(w)+1,dtype=np.float64); apf=float(ap)
lo=(c-nn*apf).max(); hi=(c+1-nn*apf).min()
out(f"    w' lower mechanical slope alpha': intercept in [{lo:.9f},{hi:.9f})  nonempty={lo<hi};  1-5(1-alpha')/3={float(1-5*(1-ap)/3):.9f}")

# ---------- [E] E block maxima
def eblocks(x, name, j0=2**8):
    e=ell(x).astype(np.int64); j=np.arange(len(x)); sp=j+1-e; g=e/sp
    rows=[]; k=int(math.log2(j0))
    while 2**(k+1) <= len(x):
        sel=(sp>=2**k)&(sp<2**(k+1))
        if sel.any():
            i=np.argmax(np.where(sel,g,-1)); rows.append((k,float(g[i]),int(sp[i]),int(e[i])))
        k+=1
    out(f"  {name}: E-block maxima over s+P in [2^k,2^(k+1)) (target mu*-1={float(mu-1):.7f})")
    for k,gv,s_,n_ in rows: out(f"     k={k:2d}  max n/(s+P)={gv:.7f}  at s+P={s_}, n={n_}")
    return e
out("[E]")
eu=eblocks(u,"u*=s_{b*,1/3}")
eblocks(s_bk,"BK s' (formula n>=1)")
ev=eblocks(v,"v=theta_10 u*")
ew=eblocks(w,"w'=theta_1 theta_10 u*")
eblocks(mech(NU,2),"control s_{b*,2/3} (intercept sign flipped)")
# Fibonacci control: E(f)=phi (rep=phi -> dio=phi^2)
f=b"0"; g_=b"01"
while len(g_)<300000: f,g_=g_,g_+f
fib=g_[:300000]
eblocks(fib,"control Fibonacci (target E=phi=1.618034)")
eblocks(theta(theta(fib,1),10)[:3000000],"control theta_10 theta_1 Fib (Lemma M => 1.618034)")

# ---------- [F] lifts of the block-maximal windows of w' and v, plus random large windows
def lift(y, a, B, X, s, P, n, D):
    # boundaries of y inside [s+1, s+n]
    import bisect
    lam = a + (X.count(b"1")/len(X))
    i0 = bisect.bisect_left(B, s+1); i1 = bisect.bisect_right(B, s+n)-1
    t0, t1 = B[i0], B[i1]; assert t0 <= s+a+1 and t1 >= s+n-a and t0 <= t1
    ip = bisect.bisect_left(B, t0+P); assert B[ip] == t0+P, "shifted boundary missing"
    p = ip - i0; assert p >= 1
    ok_rep = X[i0:i1] == X[i0+p:i1+p]
    nprime = 0
    while i0+nprime+p < len(X) and X[i0+nprime]==X[i0+nprime+p]: nprime += 1
    C = D + 2*a + 1
    return ok_rep, (s+P >= lam*(i0+p)-C), (n <= lam*nprime + C), (s+P <= lam*(i0+p)+D), nprime/(i0+p)
def check_lifts(y, a, B, X, e, D, name, nsamp=400):
    j=np.arange(len(y)); sp=j+1-e; g=e/np.maximum(sp,1)
    cand=set()
    for k in range(10, int(math.log2(len(y)))):
        sel=np.where((sp>=2**k)&(sp<2**(k+1)))[0]
        if len(sel): cand.add(int(sel[np.argmax(g[sel])]))
    big=np.where((e>=2*a+1)&(sp>=1000))[0]
    rng=np.random.default_rng(7); cand |= set(rng.choice(big, size=min(nsamp,len(big)), replace=False).tolist())
    viol=0; worst=[]
    for jj in sorted(cand):
        n=int(e[jj]); st=jj-n+1; occ=y.find(y[st:jj+1])
        assert 0<=occ<st; P=st-occ; s=occ
        r=lift(y,a,B,X,s,P,n,D); viol += not all(r[:4])
        worst.append((n/(s+P), r[4], s+P))
    worst.sort(reverse=True)
    out(f"  {name}: {len(cand)} windows lifted, violations={viol}; top 3 (n/(s+P) in Y, n'/(s'+p) in X, s+P):",
        [(round(a_,6),round(b_,6),c_) for a_,b_,c_ in worst[:3]])
out("[F]")
check_lifts(w,1,Bw,v,ew,disc(v,bv)+1e-9,"w' -> v")
check_lifts(v,10,Bv,u,ev,disc(u,float(b))+1e-9,"v -> u*")

# ---------- [G] rep blocks via r(n)=1+min{j: ell[j]>=n}
def repblocks(e,name):
    N=len(e); r=np.zeros(N+1,dtype=np.int64); M=0
    for jj in np.where(e > np.maximum.accumulate(np.concatenate([[0],e[:-1]])))[0]:
        if e[jj]>M: r[M+1:e[jj]+1]=jj+1; M=int(e[jj])
    res=[]
    for k in range(10,int(math.log2(M))):
        nn_=np.arange(2**k,min(2**(k+1),M+1)); q=r[nn_]/nn_; i=np.argmin(q); res.append((k,round(float(q[i]),6),int(nn_[i])))
    out(f"  {name}: min r(n)/n per n-block [2^k,2^(k+1)):", res)
out("[G] (rep*=", mp.nstr(rep,9), ")")
repblocks(eu,"u*"); repblocks(ev,"v"); repblocks(ew,"w'")
