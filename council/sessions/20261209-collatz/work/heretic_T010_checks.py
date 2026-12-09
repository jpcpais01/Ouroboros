"""HERETIC T010: numerical sanity checks for the LINE A proof (work/heretic_lineA_proof.md).
Theorem A: no x in Q cap Z_2 has an eventually Sturmian parity word (any irrational slope).
Checks (labels match the proof):
 [C1] Lemma 2 (affine identity) + Lemma 1' (Terras congruence) + Lemma 3 (rational shadowing), exact, small rationals.
 [C2] Lemma 5 (spacing of hits >= q_{n+1}) and Lemma 6 (the two windows, period q_n, lengths h-1+q, Q+q-2,
      ones-count p_n), lower AND upper mechanical words, several slopes, random intercepts. Tightness: period breaks
      exactly at the end of each window.
 [C3] Lemma 4 (size) |x_j| <= 2^{(kappa-1)j}(3|x_0|+j), exact rationals, forced affine orbit.
 [C4] Lemma 7 (heights) |D_W| < 3*2^{kappa q}, c_W < q*2^{kappa q} for the windows of C2.
 [C5] Main inequality: first n where Q(1/kappa-kappa+1)-3 >= log2(3b(3|x0|+2Q)); kappa<phi margin.
 [C6] Consistency/barrier test: x = r_V for a long Christoffel-type period V (a rational whose parity word agrees
      with a Sturmian word for a long time): the proof's inequality must FAIL on every window inside the agreement
      region, and the true |aD_W-bc_W| must be >= 2^L there (otherwise Lemma 3 would give a false conclusion).
Exact integer arithmetic throughout; slopes represented by 600-bit dyadic approximations (errors only if some
k*alpha+rho is within 2^-580 of an integer; checked not to happen by a guard)."""
import math, random
from fractions import Fraction as F
from mpmath import mp, mpf, log as mlog, sqrt as msqrt, floor as mfloor
mp.dps = 250
P = 600
theta = mlog(2)/mlog(3)
LOG23 = math.log2(3)

def to_fix(a): return int(mfloor(a * (mpf(2)**P)))

def cf_convergents(a, nmax):
    out=[]; p0,q0,p1,q1 = 0,1,1,0; x=a
    for _ in range(nmax):
        ai=int(mfloor(x)); p0,q0,p1,q1 = p1,q1,ai*p1+p0,ai*q1+q0; out.append((p1,q1)); x = 1/(x-ai)
    return out

def mech(A, R, L, upper=False):
    """u_k = f(z_{k+1}) - f(z_k), z_k = k*alpha+rho, f = floor or ceil; A,R fixed-point."""
    one = 1 << P
    def f(z):
        fl = z >> P
        if abs(z - (fl << P)) < (1 << 20) or abs(z - ((fl+1) << P)) < (1 << 20):
            raise ValueError("too close to an integer")
        return fl + 1 if upper else fl   # ceil = floor+1 off integers
    zs = [f(k*A + R) for k in range(L+1)]
    return [zs[k+1]-zs[k] for k in range(L)], zs

# ---------- [C1]
def parity_word_rat(x, L):
    w=[]
    for _ in range(L):
        a, b = x.numerator, x.denominator
        if a % 2: w.append(1); x = (3*x+1)/2
        else: w.append(0); x = x/2
    return w, x
def rW(W):
    k=len(W); pos=[i for i,c in enumerate(W) if c]; m=len(pos)
    c=sum(3**(m-1-i)*2**pos[i] for i in range(m)); D=2**k-3**m
    return c, D
def check_C1():
    random.seed(10); bad=0; tested=0; tight=0
    # affine identity
    for _ in range(300):
        x0 = F(random.randint(-10**6,10**6), random.choice([1,3,5,7,9,11,13,15,101,1001]))
        w, xj = parity_word_rat(x0, 60)
        j=60; m=sum(w); H=0; mm=0
        for i in range(j):
            if w[i]: mm+=1
        # H = sum_{i odd-step} 3^{m_j - m_{i+1}} 2^i
        mi=0
        for i in range(j):
            if w[i]:
                mi+=1; H += 3**(m-mi) * 2**i
        if 2**j * xj != 3**m * x0 + H: bad+=1
    print(f"[C1] affine identity 2^j x_j = 3^m_j x_0 + H_j: 300 random rationals, failures = {bad}")
    # Terras congruence for rationals: same first L parities iff congruent mod 2^L
    bad=0
    for _ in range(3000):
        b = random.choice([1,3,5,7,9,15,21]); L = random.randint(1,12)
        x = F(random.randint(-500,500), b); y = F(random.randint(-500,500), random.choice([1,3,5,7,9,15,21]))
        same = parity_word_rat(x,L)[0]==parity_word_rat(y,L)[0]
        d = x - y; cong = (d.numerator % (2**L) == 0)
        if same != cong: bad+=1
    print(f"[C1] Terras: equal first L parities <=> x = y mod 2^L Z_2: 3000 random rational pairs, failures = {bad}")
    # Lemma 3 (shadowing) for rationals, all primitive-or-not W of length <= 7
    bad=0; cnt=0; sharp=0
    Ws=[[int(c) for c in format(t, f'0{k}b')] for k in range(1,8) for t in range(2**k)]
    for b in [1,3,5,7,9,11,13,15]:
        for a in range(-300,301):
            x=F(a,b); w,_=parity_word_rat(x,40)
            for W in Ws:
                c,D=rW(W); per=(W*(40//len(W)+1))[:40]
                L=0
                while L<40 and w[L]==per[L]: L+=1
                M=abs(a*D-b*c); cnt+=1
                if M < 2**L and F(c,D)!=x: bad+=1
                if M>0 and M < 2**(L+1) and L<40: sharp+=1
    print(f"[C1] Lemma 3 (rational shadowing): {cnt} (x=a/b, W) pairs, b<=15,|a|<=300,|W|<=7: violations = {bad}; "
          f"cases with 2^L <= |aD-bc| < 2^(L+1) (bound tight to 1 bit): {sharp}")

# ---------- [C2]-[C4]
def windows_check(alpha, label, ntrials=25, nmin=2, nmax=None, Lmax=60000):
    A = to_fix(alpha); conv = cf_convergents(alpha, 40)
    kap = max(1.0, float(alpha)*LOG23)
    random.seed(hash(label) & 0xffff)
    worst_space=10**9; bad=0; rows=0; hgt_bad=0; maxratioD=-1e9; maxratioC=-1e9; tight_bad=0
    for n in range(nmin, len(conv)-1):
        p,q = conv[n]; Pn,Q = conv[n+1]
        if Q + q + 3*Q > Lmax or (nmax and n>nmax): break
        if q == Q: continue
        for t in range(ntrials):
            upper = (t % 2 == 1)
            R = to_fix(mpf(random.random()))
            u, zs = mech(A, R, 3*Q + 2*q + 5, upper)
            # e_k = f(z_k+delta)-f(z_k) <=> u_{k-1+q}-u_{k-1} ... compute hits directly from definition
            e = [ (zs[k+q] - p) - zs[k] for k in range(len(zs)-q) ]   # f(z_k + q alpha) - p - f(z_k) = f(z_k+delta)-f(z_k)
            hits=[k for k,v in enumerate(e) if v!=0]
            for a_,b_ in zip(hits,hits[1:]): worst_space=min(worst_space,(b_-a_)/Q)
            h = hits[0] if hits else 10**9
            # window A: u[0, h-1+q) has period q   (if h>=1); window B: u[h+1, h+Q-1+q) has period q
            def per(s,e_):
                return all(u[i]==u[i+q] for i in range(s, e_-q))
            ok=True
            if h>=1:
                hh=min(h,Q); ok &= per(0, hh-1+q)
                if h<Q and h-1+q < len(u): ok &= (u[h-1] != u[h-1+q])        # breaks exactly here
            if h < Q:
                ok &= per(h+1, h+Q-1+q)
                nxt = hits[1]
                ok &= (nxt >= h+Q)
                if nxt-1+q < len(u): ok &= (u[nxt-1]!=u[nxt-1+q])
                j = h+1
            else:
                j = 0
            W = u[j:j+q]; ok &= (sum(W)==p)
            if not ok: bad+=1
            c,D = rW(W)
            rD = math.log2(abs(D)) - kap*q; rC = (math.log2(c) if c>0 else -1e9) - kap*q - math.log2(q)
            maxratioD=max(maxratioD,rD); maxratioC=max(maxratioC,rC)
            if not (math.log2(abs(D)) < LOG23 + kap*q and (c==0 or math.log2(c) < math.log2(q) + kap*q)): hgt_bad+=1
            rows+=1
    print(f"[C2/C4] slope {label}: {rows} (n,intercept) cases (lower+upper words): window/period/ones-count failures = {bad};"
          f" min hit spacing / q_(n+1) = {worst_space:.3f} (must be >= 1); height-bound failures = {hgt_bad};"
          f" max log2|D_W|-kappa q = {maxratioD:.2f} (< log2 3=1.585), max log2 c_W - kappa q - log2 q = {maxratioC:.2f} (< 0)")

def growth_check(alpha, label, J=3000, trials=6):
    A = to_fix(alpha); kap=max(1.0,float(alpha)*LOG23); bad=0; worst=-1e9
    random.seed(7)
    for t in range(trials):
        u,_ = mech(A, to_fix(mpf(random.random())), J, upper=(t%2==1))
        x0 = F(random.randint(-10**4,10**4), random.choice([1,3,7,99]))
        x=x0
        for j in range(1,J+1):
            x = (3*x+1)/2 if u[j-1] else x/2
            if j % 50 == 0 or j<50:
                bound_log = (kap-1)*j + math.log2(3*abs(x0)+j)
                lx = (math.log2(abs(x.numerator)) - math.log2(x.denominator)) if x!=0 else -1e9
                worst=max(worst, lx-bound_log)
                if lx > bound_log: bad+=1
    print(f"[C3] slope {label}: |x_j| <= 2^((kappa-1)j)(3|x0|+j) on forced orbits (j<={J}, {trials} words): "
          f"violations = {bad}, max log2(|x_j|/bound) = {worst:.2f}")

def margin_table():
    phi=(1+5**0.5)/2
    print(f"[C5] log2 3 = {LOG23:.6f} < phi = {phi:.6f};  c(kappa)=1/kappa-kappa+1 at kappa=log2 3: {1/LOG23-LOG23+1:.5f}"
          f" (= log3 2 - log2 3 + 1)")
    for alpha,lab in [(theta,'theta'),(1/mpf(2)**0.5,'1/sqrt2'),((msqrt(5)-1)/2,'1/phi'),(1-1/(100+msqrt(2)),'1-1/(100+sqrt2)')]:
        kap=max(1.0,float(alpha)*LOG23); c=1/kap-kap+1
        conv=cf_convergents(alpha,60)
        for b,x0 in [(1,1),(1,10**6),(1,2**100),(10**6+1,10**6)]:
            for n in range(1,len(conv)-1):
                q=conv[n][1]; Q=conv[n+1][1]
                if Q*c - 3 >= math.log2(3*b*(3*x0+2*Q)): break
            print(f"   slope {lab:16s} kappa={kap:.4f}  b={b:<8d} |x0|={x0:.3g}: first n with margin>=0: n={n}, q_n={q}, q_n+1={Q}")

# ---------- [C6]
def barrier():
    A = to_fix(theta); conv=cf_convergents(theta,20); random.seed(3)
    R = to_fix(mpf(random.random()))
    N = 8; pN,qN = conv[N]; QN=conv[N+1][1]
    u,_ = mech(A,R,6*QN)
    # pick V = a length-qN window of u that starts a long period-qN run (window B of level N)
    zsA=None
    best=None
    for j in range(0, 2*QN):
        L=0
        while j+L+qN < len(u) and u[j+L]==u[j+L+qN]: L+=1
        if best is None or L>best[1]: best=(j,L)
    j0,Lrun = best; V=u[j0:j0+qN]; cV,DV=rW(V); x=F(cV,DV)
    w,_=parity_word_rat(x, Lrun+qN+5)
    agree=0
    while agree < len(w) and w[agree]==u[j0+agree]: agree+=1
    print(f"[C6] x = r_V, |V|=q_{N}={qN}, height ~2^{math.log2(abs(DV)):.1f}; parity word of x agrees with u[{j0}:] for {agree} letters")
    b=abs(DV); a0=cV if DV>0 else -cV; fails=0; total=0
    for n in range(2,N):
        p,q=conv[n]; Q=conv[n+1][1]
        if 2*Q+q > agree: continue
        # windows inside the agreement region: apply the proof to the sub-word u[j0:]
        uu=u[j0:]
        e=[i for i in range(2*Q) if any(uu[i+t]!=uu[i+t+q] for t in (-1,0) if i+t>=0)]
        # proof inequality (Lemma 8 form):
        kap=1.0; lhs = Q*(1/kap-kap+1)-3; rhs = math.log2(3*b*(3*abs(x)+2*Q))
        total+=1
        if lhs < rhs: fails+=1
        # true Lemma-3 quantity at every start j<=Q of a period-q run of length L
        for j in range(0,Q+1):
            L=0
            while L < agree-j-q and uu[j+L]==uu[j+L+q]: L+=1
            L+=q
            W=uu[j:j+q]; c,D=rW(W)
            # x_j
            xj=x
            for i in range(j): xj = (3*xj+1)/2 if uu[i] else xj/2
            a=xj.numerator*(b//xj.denominator)
            if F(c,D)!=xj and abs(a*D-b*c) < 2**L:
                print("   !!! Lemma 3 would be violated at n",n,"j",j)
    print(f"[C6] proof inequality on {total} levels n<{N} whose windows lie in the agreement region: it fails on {fails}/{total}"
          f" (must be all: x is rational); no false Lemma-3 conclusion found (scan of all starts j<=q_(n+1)).")

if __name__=="__main__":
    check_C1()
    for alpha,lab in [(theta,'theta'),(1/mpf(2)**0.5,'1/sqrt2'),((msqrt(5)-1)/2,'1/phi'),(mpf(1)/mpf(3)**0.5,'1/sqrt3'),
                      (1-1/(10+msqrt(2)),'1-1/(10+sqrt2)'),(mpf('0.0123')+msqrt(2)/1000,'0.0137..')]:
        windows_check(alpha,lab)
    for alpha,lab in [(theta,'theta'),(1/mpf(2)**0.5,'1/sqrt2'),(1-1/(10+msqrt(2)),'1-1/(10+sqrt2)'),(mpf(1)/mpf(3)**0.5,'1/sqrt3')]:
        growth_check(alpha,lab)
    margin_table()
    barrier()
