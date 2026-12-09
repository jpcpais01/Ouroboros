"""HERETIC T022: exact checks for Lemma M (dio is invariant under theta_a: 0->0^{a-1}1, 1->0^a 1)
and Theorem F (C-007 made rigorous mod Bugeaud-Kim).
[M0] constants: slope of theta_1 theta_10 (u*), kappa_7 vs mu*, thresholds (exact / 60 digits).
[M1] parsing: boundary rule {0} U {j+1: w[j]=1} decodes theta_a(x) back to x exactly (both levels).
[M2] lift lemma: for every sampled window realising r_Y(n) in Y=theta_a(X), the lifted window in X is a true
     repetition and the two length inequalities of the proof hold with the measured discrepancy D of X;
     also the push-forward direction (overhang >= lam*n' - D).
[M3] ratios: n/(s+P) in Y versus n'/(s'+p) in X along the r(n)-optimal windows (dio comparison).
Uses SKEPTIC's validated LPF code (skeptic_T019_lpf.c, compiled to /tmp/her/lpf)."""
import mpmath as mp, subprocess, sys, os, math
mp.mp.dps = 60
EXE = "/tmp/her/lpf"
def word(alpha, rho, N):                       # lower mechanical word, exact integer arithmetic (as SKEPTIC T019)
    S = 2**380; A = int(mp.floor(alpha*S)); R = int(mp.floor(rho*S))
    out = bytearray(N); prev = R // S
    for k in range(1, N+1):
        v = k*A + R; fl = v // S; fr = v - fl*S
        assert min(fr, S-fr) > S >> 250
        out[k-1] = 48 + (fl - prev); prev = fl
    return bytes(out)
def theta(x, a):
    m = {48: b"0"*(a-1)+b"1", 49: b"0"*a+b"1"}
    return b"".join(m[c] for c in x)
def parse(y, a):                               # boundaries: 0 and j+1 for every 1 at j; block length a -> 0, a+1 -> 1
    bnd = [0] + [j+1 for j in range(len(y)) if y[j] == 49]
    return bnd, bytes(48 + (bnd[k+1]-bnd[k]-a) for k in range(len(bnd)-1))
def rfun(w):
    fn = "/tmp/her/w.bin"; open(fn, "wb").write(w)
    o = subprocess.run([EXE, fn], capture_output=True, text=True).stdout.split("\n")
    r = {}
    for line in o:
        if line: n, v = map(int, line.split()); r[n] = v
    return r
def disc(x, beta):                              # sup over factors of ||X|_1 - beta|X|| = max - min of prefix errors
    e = 0.0; lo = hi = 0.0; c = 0; b = float(beta)
    for k, ch in enumerate(x, 1):
        c += ch - 48; e = c - b*k; lo = min(lo, e); hi = max(hi, e)
    return hi - lo
def overhang(y, s, P):
    n = 0
    while s+P+n < len(y) and y[s+n] == y[s+P+n]: n += 1
    return n

# ---------------- M0 constants
b_ = (mp.sqrt(10)-2)/3; mu = mp.mpf(5)/3 + 4*mp.sqrt(10)/15; rep_ = mp.sqrt(10) - mp.mpf(3)/2
x = mp.mpf('0.4')
for _ in range(200): x = 1/(2 + 1/(1 + 1/(1 + x)))
print(f"[M0] beta*=(sqrt10-2)/3 is the fixed point of x->[0;2,1,1,x]: |diff|={mp.nstr(abs(x-b_),3)}")
print(f"[M0] mu* = rep*/(rep*-1): |diff|={mp.nstr(abs(mu - rep_/(rep_-1)),3)};  mu*={mp.nstr(mu,15)}")
al = (10 + b_)/(11 + b_); x = b_
for a in (10, 1): x = 1/(a + x)
print(f"[M0] slope of theta_1 theta_10(u*) = 1/(1+1/(10+beta*)) = {mp.nstr(x,15)} = (10+b)/(11+b): |diff|={mp.nstr(abs(x-al),3)}")
for d in (7, 9, 11, 13):
    print(f"     d={d}: alpha_d = mu*/log2 d = {mp.nstr(mu/mp.log(d,2),12)}")
k7 = al*mp.log(7, 2)
print(f"[M0] kappa_7(alpha') = {mp.nstr(k7,15)}  > mu* by {mp.nstr(k7-mu,6)};  kappa/(kappa-1)={mp.nstr(k7/(k7-1),10)} < rep*={mp.nstr(rep_,10)}")
for a in range(6, 12):
    aa = (a + b_)/(a + 1 + b_); print(f"     prefix (1,{a}): alpha={mp.nstr(aa,10)}  kappa_7-mu*={mp.nstr(aa*mp.log(7,2)-mu,5)}")

# ---------------- build words
NU = int(sys.argv[1]) if len(sys.argv) > 1 else 300_000
u = word(b_, mp.mpf(1)/3, NU); v = theta(u, 10); w = theta(v, 1)
bv = 1/(10 + b_)
Du, Dv = disc(u, b_), disc(v, bv)
print(f"[M1] |u*|={len(u)}, |v|={len(v)}, |w'|={len(w)}; discrepancy D(u*)={Du:.6f} (<1: Sturmian), D(v)={Dv:.6f} (proof bound D(u)+2)")
_, u2 = parse(v, 10); _, v2 = parse(w, 1)
print(f"[M1] parse(theta_10(u*))==u*: {u2 == u};  parse(theta_1(v))==v: {v2 == v}")

# ---------------- M2/M3 lift lemma along r(n)-optimal windows, both levels
def lift_check(X, a, beta, D, name):
    Y = theta(X, a); bnd, _ = parse(Y, a); idx = {t: k for k, t in enumerate(bnd)}
    lam = a + float(beta); r = rfun(Y); nmax = max(r)
    ns = list(range(2*a+2, min(4000, nmax))) + sorted({int(nmax*(1.03)**(-k)) for k in range(0, 400)} - set(range(4000)))
    ns = [n for n in ns if n in r and n >= 2*a+2]
    bad = 0; tot = 0; worst = []
    for n in ns:
        j = r[n] - n; i = Y.find(Y[j:j+n]); assert 0 <= i < j
        s, P = i, j - i; nn = overhang(Y, s, P)            # maximal overhang of this window
        t0 = next(t for t in range(s+1, s+a+3) if t in idx)
        t1 = max(t for t in range(s+nn-a-1, s+nn+1) if t in idx)
        I0, I1, J0 = idx[t0], idx[t1], idx[t0+P]
        p = J0 - I0; n1 = I1 - I0
        ok = p >= 1 and X[I0:I1] == X[I0+p:I1+p] and idx.get(t1+P) == I1 + p
        ok &= (s+P) >= lam*(I0+p) - D - a - 1 - 1e-9
        ok &= nn <= lam*n1 + D + 2*a + 1 + 1e-9
        ok &= (s+P) <= lam*(I0+p) + D + 1e-9
        n1m = overhang(X, I0, p)                           # push-forward: maximal X-window -> Y-window
        S0 = bnd[I0]; PP = bnd[I0+p] - bnd[I0]; nY = overhang(Y, S0, PP)
        ok &= nY >= lam*n1m - D - 1e-9
        tot += 1; bad += (not ok)
        if n > nmax/40: worst.append((nn/(s+P), n1m/(I0+p), n, s, P, I0, p, n1m))
    print(f"[M2] {name}: {tot} r(n)-optimal windows (n up to {nmax}), lift+inequalities+push-forward: {bad} violations")
    worst.sort(reverse=True)
    for q in worst[:3]:
        print(f"[M3] {name}: Y-window n/(s+P)={q[0]:.6f}  lifted X-window n'/(s'+p)={q[1]:.6f}  (n={q[2]}, s={q[3]}, P={q[4]} -> s'={q[5]}, p={q[6]}, n'={q[7]})")
    E = max(q[0] for q in worst); print(f"[M3] {name}: max n/(s+P) over large windows = {E:.6f}  (mu*-1 = {mp.nstr(mu-1,8)})")
lift_check(u, 10, b_, Du, "u*->theta_10(u*)")
lift_check(v, 1, bv, Dv, "v->theta_1(v)=w'")
