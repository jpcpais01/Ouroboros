"""SKEPTIC T013: independent audit checks of HERETIC's LINE A proof (work/heretic_lineA_proof.md).
Written from the statements only (no code reused from heretic_T010_*.py).
[S1] Lemma 8 (a),(b),(c),(d) + the case choice of Proposition B, EXACT, including intercepts with an exact
     integer hit z_{k0} in Z (where floor and ceiling words differ; HERETIC's checker excluded these by a guard),
     n = 1 included, slopes incl. alpha close to 1 (kappa -> log2 3: the thin margin), huge partial quotients,
     tiny alpha.  For each case: window inside [0,2Q+q), j<=Q, period q, |W|_1=p, and the combinatorial core
     L - kappa q - (kappa-1) j >= c_kappa Q - 3 (min slack reported); heights of W (Lemma 6).
[S2] Lemma 6 on ALL factors of lengths 1..300 (not only convergent windows).
[S3] End-to-end Proposition B for odd b <= 255 (HERETIC's C7 had b = 1): for every factor F of length 2Q+q of the
     slope-alpha language, the residue class R mod 2^ell with prefix F (built bit by bit by Terras, cross-checked
     against -sum 2^{k_i}/3^{i+1}); for each b, the a with a = bR (mod 2^ell) of least |a|; test (*) and, when it
     holds, the conclusion.  Report the margin in bits min(log2|x|) - log2(threshold).
"""
import math, random, sys
from fractions import Fraction as Fr
from mpmath import mp, mpf, log, sqrt, floor as mfloor
mp.dps = 400; P = 1200; ONE = 1 << P
LOG23 = math.log2(3)

def fix(a): return int(mfloor(a * mpf(2)**P))

class Mech:
    """z_k = (k-k0)*alpha + r, with r a fixed-point number or exactly 0 (exact integer hit at k=k0)."""
    def __init__(s, A, r, k0, upper):
        s.A, s.r, s.k0, s.upper = A, r, k0, upper
    def f(s, k):
        if s.r == 0 and k == s.k0: return 0                   # z exactly 0: floor = ceil = 0
        z = (k - s.k0) * s.A + s.r
        fl = z >> P
        fr = z - (fl << P)
        assert (1 << 40) < fr < ONE - (1 << 40), "too close to an integer"
        return fl + 1 if s.upper else fl
    def word(s, L):
        F = [s.f(k) for k in range(L + 1)]
        return [F[k+1] - F[k] for k in range(L)], F

def conv(alpha, nmax):
    out = []; p0, q0, p1, q1 = 0, 1, 1, 0; x = alpha
    for _ in range(nmax):
        ai = int(mfloor(x)); p0, q0, p1, q1 = p1, q1, ai*p1 + p0, ai*q1 + q0; out.append((p1, q1)); x = 1/(x - ai)
    return out  # out[n] = (p_n, q_n)

def rW(W):
    pos = [i for i, c in enumerate(W) if c]; m = len(pos); q = len(W)
    return sum(3**(m-1-i) * 2**pos[i] for i in range(m)), 2**q - 3**m

def S1(alpha, label, Lmax=20000, trials=16, seed=1):
    rnd = random.Random(seed); A = fix(alpha); C = conv(alpha, 60)
    kap = max(1.0, float(alpha) * LOG23); ck = 1/kap - kap + 1
    cases = bad = 0; minslack = 1e9; mingap = 1e9; hgt = 0; case_ct = [0, 0]; inthit = 0
    for n in range(1, len(C) - 1):
        p, q = C[n]; Q = C[n+1][1]
        if 3*Q + q + 5 > Lmax: break
        for t in range(trials):
            upper = t % 2 == 1
            if t % 4 < 2:   # exact integer hit at k0 (k0=0 gives the characteristic-type words)
                k0 = [0, 1, q, Q - 1, Q, rnd.randrange(0, 2*Q)][t // 4 % 6] if t < 24 else rnd.randrange(0, 2*Q)
                M = Mech(A, 0, k0, upper); inthit += 1
            else:
                M = Mech(A, rnd.randrange(1 << (P-1), ONE - (1 << (P-1)) + (1 << (P-1))) % ONE or 1, 0, upper)
            Ltot = 3*Q + q + 5
            u, Fv = M.word(Ltot)
            e = [Fv[k+q] - p - Fv[k] for k in range(len(Fv) - q)]      # f(z_k+delta)-f(z_k), delta=q alpha-p
            ok = all(u[k+q] - u[k] == e[k+1] - e[k] for k in range(len(e) - 1))          # 8(a)
            ok &= all(v in (-1, 0, 1) for v in e)
            E = [k for k, v in enumerate(e) if v]
            for a_, b_ in zip(E, E[1:]):
                mingap = min(mingap, (b_ - a_) / Q); ok &= (b_ - a_ >= Q)               # 8(b)
            h = E[0] if E else 10**9
            if h >= Q / kap:
                j = 0; L = min(h, Q) - 1 + q; case_ct[0] += 1
            else:
                j = h + 1; L = Q + q - 2; case_ct[1] += 1
            ok &= (j <= Q) and (j + L <= 2*Q + q) and L >= q
            W = u[j:j+q]
            ok &= all(u[j+i] == W[i % q] for i in range(L))                              # 8(c)
            ok &= sum(W) == p                                                            # 8(d)
            slack = L - kap*q - (kap - 1)*j - (ck*Q - 3); minslack = min(minslack, slack)
            ok &= slack >= -1e-9
            c, D = rW(W)
            if not (abs(D) < 3 * 2**(kap*q) if q < 900 else math.log2(abs(D)) < LOG23 + kap*q): hgt += 1
            if c and not (math.log2(c) < math.log2(q) + kap*q): hgt += 1
            cases += 1; bad += (not ok)
    print(f"[S1] {label:18s} kappa={kap:.4f} c_k={ck:.4f}: {cases} cases ({inthit} with exact integer hit), "
          f"case1/case2 = {case_ct}, failures = {bad}, min gap/Q = {mingap:.3f}, height failures = {hgt}, "
          f"min slack of L-kq-(k-1)j-(c_k Q-3) = {minslack:.3f}")
    return bad + hgt

def factors(A, ell):
    """all ell+1 factors of length ell of the slope language (lower words, midpoint intercepts)."""
    pts = sorted(((-k*A) % ONE) for k in range(ell + 1)); pts.append(pts[0] + ONE)
    out = set()
    for a, b in zip(pts, pts[1:]):
        R = (a + b) // 2
        out.add(tuple(((k+1)*A + R >> P) - ((k*A + R) >> P) for k in range(ell)))
    return out

def residue_terras(F):
    x = 0
    for L in range(len(F)):
        for cand in (x, x + (1 << L)):
            y = cand; okc = True
            for i in range(L + 1):
                if (y & 1) != F[i]: okc = False; break
                y = (3*y + 1) >> 1 if y & 1 else y >> 1
            if okc: x = cand; break
        else: raise RuntimeError
    return x

def residue_BL(F):
    ell = len(F); M = 1 << ell; inv3 = pow(3, -1, M); x = 0; pw = inv3
    for k, c in enumerate(F):
        if c: x = (x - (pw << k)) % M; pw = pw * inv3 % M
    return x

def T(x): return (3*x + 1) / 2 if x.numerator % 2 else x / 2

def S3(alpha, label, nlevels, B=255):
    A = fix(alpha); C = conv(alpha, 40); kap = max(1.0, float(alpha)*LOG23); ck = 1/kap - kap + 1
    for n in nlevels:
        p, q = C[n]; Q = C[n+1][1]; ell = 2*Q + q
        Fs = factors(A, ell); assert len(Fs) == ell + 1
        if ell <= 160:
            for F in list(Fs)[:40]: assert residue_terras(F) == residue_BL(F)
        held = 0; worst = 1e9; viol = 0
        for F in Fs:
            R = residue_BL(F)
            for b in range(1, B + 1, 2):
                a0 = (b * R) % (1 << ell)
                for a in (a0, a0 - (1 << ell)):
                    x = Fr(a, b)
                    thr = ck*Q - 3                          # (*) : thr >= log2(3b(3|x|+2Q))
                    lam = math.log2(3*b*(3*abs(a)/b + 2*Q))
                    worst = min(worst, lam - thr)
                    if thr >= lam:
                        held += 1
                        y = x; found = False
                        for jj in range(Q + 1):
                            z = y
                            for _ in range(q): z = T(z)
                            if z == y: found = True; break
                            y = T(y)
                        viol += (not found)
        print(f"[S3] {label:10s} n={n} q={q} Q={Q} ell={ell}: {len(Fs)} factors x 128 odd b<=255: (*) held in {held} "
              f"cases, conclusion violated in {viol}; min over (F,b) of Lambda - (c_k Q - 3) = {worst:.1f} bits")

if __name__ == "__main__":
    theta = log(2)/log(3)
    slopes = [(theta, 'theta'), (1 - theta, '1-theta'), ((sqrt(5)-1)/2, '1/phi'), (1/sqrt(2), '1/sqrt2'),
              (1 - 1/(1000 + sqrt(2)), '1-1/(1000+sqrt2)'), (1 - 1/(3 + 1/(1 + 1/(400 + sqrt(3)))), 'big pq 400'),
              (1/(500 + sqrt(3)), '1/(500+sqrt3)'), (mpf(1)/mpf(3)**0.5, '1/sqrt3'), (theta*theta, 'theta^2')]
    tot = 0
    for a, lab in slopes: tot += S1(a, lab)
    # [S2] heights over all factors
    hb = 0; worstD = -1e9; worstC = -1e9
    for a, lab in slopes:
        Aa = fix(a); kap = max(1.0, float(a)*LOG23)
        for q in list(range(1, 60)) + [97, 150, 233, 300]:
            for W in factors(Aa, q):
                c, D = rW(W)
                wd = math.log2(abs(D)) - kap*q; wc = (math.log2(c) - kap*q - math.log2(q)) if c else -1e9
                worstD = max(worstD, wd); worstC = max(worstC, wc)
                hb += (wd >= LOG23) + (wc >= 0)
    print(f"[S2] Lemma 6 on all factors (9 slopes, |W|<=300): failures = {hb}; max log2|D_W|-kq = {worstD:.3f} (<1.585), "
          f"max log2 c_W - kq - log2 q = {worstC:.3f} (<0)")
    S3(theta, 'theta', [4, 5, 6])
    S3((sqrt(5)-1)/2, '1/phi', [6, 7, 8])
    S3(1/sqrt(2), '1/sqrt2', [3, 4])
    print("TOTAL S1 failures:", tot)
