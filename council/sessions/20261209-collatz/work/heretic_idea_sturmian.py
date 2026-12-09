"""HERETIC, opening idea round. The 'critical' candidate counterexample:
parity sequence = Sturmian word of slope theta = log 2/log 3 (density of odd steps in the
accelerated map exactly at the growth/decay threshold => orbit would grow only linearly).
x(v) = -sum_i 2^{k_i}/3^{i+1} in Z_2 is the unique 2-adic integer with parity sequence v.
Checks:
 (a) characteristic word c_theta begins with squares of period q_n (convergent denominators).
 (b) every Sturmian word s_{theta,rho} contains a square of period q_n at a position j <= J(n): report max j/q_n
     over random intercepts (uniform recurrence).
 (c) rational reconstruction of x(c_theta) mod 2^K: smallest-height a/b with a = b x mod 2^K has height ~2^{K/2}
     (a rational would give a stable small solution) -> numerical irrationality, as the theorem predicts.
"""
import math, random
from mpmath import mp, mpf, log, floor
mp.dps = 200
theta = log(2)/log(3)

def sturm(alpha, rho, L):   # lower mechanical word s(n) = floor((n+1)a+rho) - floor(n a + rho)
    return [int(floor((n+1)*alpha+rho) - floor(n*alpha+rho)) for n in range(L)]

def convergents(a, nmax=20):
    qs=[]; p0,q0,p1,q1 = 0,1,1,0; x=a
    for _ in range(nmax):
        ai = int(floor(x)); p0,q0,p1,q1 = p1,q1,ai*p1+p0,ai*q1+q0; qs.append((p1,q1))
        x = 1/(x-ai)
    return qs
conv = convergents(theta, 16)
print("convergents p/q of log_3 2:", conv[:12])

L = 20000
c = sturm(theta, theta, L)      # characteristic word c_alpha = s_{alpha,alpha}
print("density check:", sum(c)/L, float(theta))
# (a)
for p,q in conv[1:10]:
    if 2*q <= L:
        print(f"  (a) q={q:5d}: c_theta has square prefix of period q: {c[:q]==c[q:2*q]}, ones in period = {sum(c[:q])} (p={p})")

# (b)
def first_square(s, q, jmax):
    for j in range(jmax):
        if s[j:j+q] == s[j+q:j+2*q]:
            return j
    return None
random.seed(1)
for p,q in conv[2:8]:
    worst = 0
    for _ in range(40):
        rho = mpf(random.random())
        s = sturm(theta, rho, 12*q + 50)
        j = first_square(s, q, 10*q + 1)
        worst = max(worst, j if j is not None else 10**9)
    print(f"  (b) q={q:4d}: max over 40 random intercepts of first position of a period-q square = {worst}  (ratio {worst/q:.2f})")

# (c) 2-adic number with parity sequence c_theta, mod 2^K
K = 4096
M = 1 << K
inv3 = pow(3, -1, M)
x = 0; pw = inv3; i = 0
for kpos, b in enumerate(c[:K]):
    if b:
        x = (x - (pw << kpos)) % M
        pw = pw * inv3 % M
# sanity: parity sequence of x mod 2^K reproduces c for K steps (T on residues: valid for first K steps)
def check_parity(x, K, v):
    n = x; mod = 1 << K
    for t in range(K-1):
        if (n & 1) != v[t]: return t
        n = (3*n+1)>>1 if n & 1 else n >> 1   # exact integer arithmetic on the representative
    return K
print("  (c) parity of representative x mod 2^K agrees with c_theta for", check_parity(x, K, c), "of", K, "steps")
# rational reconstruction: shortest vector of lattice {(a,b): a = b x mod 2^K}
def ratrec(x, K):
    # 2D Gauss reduction on basis (2^K,0),(x,1)
    u = [1 << K, 0]; v = [x % (1 << K), 1]
    def n2(w): return w[0]*w[0]+w[1]*w[1]
    if n2(u) < n2(v): u, v = v, u
    while True:
        mu = (u[0]*v[0]+u[1]*v[1] + n2(v)//2) // n2(v)
        u = [u[0]-mu*v[0], u[1]-mu*v[1]]
        if n2(u) >= n2(v):
            cands = [w for w in (v, u, [u[0]+v[0],u[1]+v[1]], [u[0]-v[0],u[1]-v[1]]) if w[1] % 2]
            return min(cands, key=n2)        # b odd: a genuine 2-adic approximation
        u, v = v, u
for KK in (128, 256, 512, 1024, 2048, 3072, 4096):
    a, b = ratrec(x % (1 << KK), KK)
    h = max(abs(a), abs(b))
    # identify with the rational cycle point r_W of W = prefix of period q (a convergent denominator)?
    tag = ""
    for p,q in conv:
        if q > KK: break
        W = c[:q]; m = sum(W); D = 2**q - 3**m
        ones = [i for i,bb in enumerate(W) if bb]; cw = sum(3**(m-1-i)*2**ki for i,ki in enumerate(ones))
        if a*D == b*cw or a*D == -b*cw*(-1): tag = f"= r_W for W = c[:{q}] (period-{q} cycle point, agreement length {next((t for t in range(len(c)) if c[t]!=c[t%q]), '>'+str(len(c)))})"
    v2b = (b & -b).bit_length()-1 if b else None
    ok = (a - b*x) % (1<<KK) == 0
    print(f"      [b has 2-adic valuation {v2b}; congruence holds: {ok}; gcd={math.gcd(a,b)}]")
    print(f"  (c) K={KK:5d}: smallest a/b (b odd) with a = b*x mod 2^K: log2 height {math.log2(h):8.1f}  (K/2 = {KK//2}) {tag}")
# compare: a genuine rational, e.g. x = -1/7 + noise-free
y = (-pow(7, -1, M)) % M
a, b = ratrec(y, K); print("  control: x=-1/7 reconstructs to", a, "/", b)

# (d) the proof in numbers: if x(c_theta) were an integer N >= 1, the shadowing lemma applied to the
# square/power prefix W^w (W = c[:q]) would force log2 N >= agreement_length - log2|D_W| - small.
print("  (d) forced lower bound on N if x(c_theta) were a positive integer N (shadowing lemma):")
c2 = sturm(theta, theta, 60000)
for p,q in conv[3:11]:
    W = c2[:q]; m = sum(W); D = 2**q - 3**m
    ones = [i for i,bb in enumerate(W) if bb]; cw = sum(3**(m-1-i)*2**ki for i,ki in enumerate(ones))
    Lag = next((t for t in range(len(c2)) if c2[t]!=c2[t%q]), len(c2))
    # need 2^Lag <= |N D - c_W| <= N|D| + |c_W|  =>  N >= (2^Lag - |c_W|)/|D|
    lb = Lag - math.log2(abs(D)) if Lag > math.log2(abs(cw))+1 else float('nan')
    print(f"      q={q:6d} m={m:6d}: agreement with W^inf = {Lag:6d} steps, log2|D|={math.log2(abs(D)):9.1f}, log2|c_W|={math.log2(cw):9.1f}  => log2 N >= {lb:9.1f}")
