#!/usr/bin/env python3
"""HERETIC T016: repetition (Liouville) criterion for T_d, exact checks.

[K1] exact Sturmian words (quadratic slopes, rational intercepts, exact floors via isqrt);
     r(n) = shortest prefix with two occurrences of a length-n factor (Bugeaud-Kim);
     computed from the longest-previous-factor array (suffix array + LCP), cross-checked
     by brute force for n <= 40.
[K2] Fibonacci word: rep -> phi; BK extremal slope [0;2,1,1,...] intercept scan: max rep -> sqrt(10)-3/2.
[K3] the ledger F(n) = n - (kappa-1)(r(n)-n) for d=5 (grows) and d=7 at slope [0;1,10,(2,1,1)^inf] (decays).
[K4] self-contained bound (Lemma 8 windows): for every level m, some n has n/(r(n)-n) >= y_a - 3/q_m,
     y_a = (sqrt(1+4a)-1)/2, a = a_{m+1}.
[K5] Lemma R end to end on genuine rationals for d = 3,5,7 (exact): size and height bounds, and every
     firing of the criterion gives x_s = r_W exactly.
"""
import sys, random, math
from fractions import Fraction
from math import isqrt

sys.setrecursionlimit(10000)

# ---------- exact quadratic numbers (A + B sqrt(D)) / C, C > 0 ----------
def qfloor(A, B, D, C):
    """floor((A + B*sqrt(D))/C), D not a square, C>0."""
    assert C > 0
    if B >= 0:
        s = isqrt(B * B * D)           # floor(B sqrt D)
    else:
        s = -isqrt(B * B * D) - 1      # floor(-|B| sqrt D) (irrational)
    return (A + s) // C

def cf_quadratic(A, B, D, C, nterms):
    """continued fraction of (A+B sqrt D)/C (exact)."""
    out = []
    for _ in range(nterms):
        a = qfloor(A, B, D, C)
        out.append(a)
        # x - a = (A - aC + B sqrt D)/C ; invert: C/(A' + B sqrt D) = C(A' - B sqrt D)/(A'^2 - B^2 D)
        A1 = A - a * C
        den = A1 * A1 - B * B * D
        A, B, C = C * A1, -C * B, den
        if C < 0:
            A, B, C = -A, -B, -C
        g = math.gcd(math.gcd(A, B), C)
        A, B, C = A // g, B // g, C // g
    return out

def periodic_cf_value(prefix, period):
    """return (A,B,D,C) with value [0; prefix, period, period, ...] exactly (sympy-free)."""
    import sympy as sp
    y = sp.symbols('y', positive=True)
    # tail t = [period; t] solves t = period-cf with t
    expr = y
    for a in reversed(period):
        expr = a + 1 / expr
    sol = [s for s in sp.solve(sp.Eq(y, expr), y) if s.is_positive][0]
    val = sol
    for a in reversed(prefix):
        val = a + 1 / val
    val = sp.nsimplify(sp.radsimp(1 / val))
    return val

def to_ABDC(val):
    import sympy as sp
    val = sp.radsimp(sp.together(val))
    num, den = sp.fraction(val)
    num = sp.expand(num); den = sp.expand(den)
    assert den.is_integer, (val, den)
    # num = A + B sqrt(D)
    terms = sp.Add.make_args(num)
    A = 0; B = 0; D = None
    for t in terms:
        if t.is_integer:
            A += int(t)
        else:
            c, r = t.as_coeff_Mul()
            r2 = r ** 2
            assert r2.is_integer
            if D is None:
                D = int(r2)
            assert D == int(r2)
            B += int(c)
    C = int(den)
    if C < 0:
        A, B, C = -A, -B, -C
    return A, B, D, C

def sturmian(ABDC, rho, N, upper=False):
    """u_k = f((k+1)alpha+rho) - f(k alpha + rho), alpha=(A+B sqrt D)/C, rho=Fraction."""
    A, B, D, C = ABDC
    r, s = rho.numerator, rho.denominator
    # k alpha + rho = (k A s + r C + k B s sqrt D)/(C s)
    def fl(k):
        v = qfloor(k * A * s + r * C, k * B * s, D, C * s)
        return v  # never an integer hit for k>=1 (irrational); k=0 rho rational
    def f(k):
        if k == 0:
            x = rho
            return math.floor(x) if not upper else math.ceil(x)
        v = fl(k)
        return v if not upper else v + 1
    vals = [f(k) for k in range(N + 1)]
    return [vals[k + 1] - vals[k] for k in range(N)]

# ---------- r(n) via longest previous factor ----------
def suffix_array(s):
    n = len(s)
    k = 1
    rank = list(s)
    sa = list(range(n))
    tmp = [0] * n
    while True:
        key = lambda i: (rank[i], rank[i + k] if i + k < n else -1)
        sa.sort(key=key)
        tmp[sa[0]] = 0
        for i in range(1, n):
            tmp[sa[i]] = tmp[sa[i - 1]] + (key(sa[i - 1]) < key(sa[i]))
        rank = tmp[:]
        if rank[sa[-1]] == n - 1:
            break
        k <<= 1
    return sa, rank

def lcp_array(s, sa, rank):
    n = len(s); h = 0; lcp = [0] * n
    for i in range(n):
        if rank[i] > 0:
            j = sa[rank[i] - 1]
            while i + h < n and j + h < n and s[i + h] == s[j + h]:
                h += 1
            lcp[rank[i]] = h
            if h > 0: h -= 1
        else:
            h = 0
    return lcp

def lpf_array(s):
    """lpf[i] = max_{j<i} LCP(s[i:], s[j:])  (overlaps allowed)."""
    n = len(s)
    sa, rank = suffix_array(s)
    lcp = lcp_array(s, sa, rank)
    # sparse-table-free approach: for each i, nearest j<i in SA order on both sides, min lcp between
    lpf = [0] * n
    # sweep left to right in SA order with a stack (previous smaller index)
    stack = []  # (index_in_text, running_min_lcp)
    prev_val = [0] * n
    for r in range(n):
        i = sa[r]
        cur = lcp[r] if r > 0 else 0
        best = 0
        # maintain stack of candidates with text index < i ... use O(n log n) simple method below instead
    # simple method: process suffixes in increasing text order is hard; do quadratic-safe two-pass:
    PSV = [-1] * n; NSV = [-1] * n
    st = []
    for r in range(n):
        while st and sa[st[-1]] > sa[r]:
            st.pop()
        PSV[r] = st[-1] if st else -1
        st.append(r)
    st = []
    for r in range(n - 1, -1, -1):
        while st and sa[st[-1]] > sa[r]:
            st.pop()
        NSV[r] = st[-1] if st else -1
        st.append(r)
    # range-min of lcp via sparse table
    LOG = max(1, n.bit_length())
    sp_ = [lcp[:]]
    j = 1
    while (1 << j) <= n:
        prev = sp_[-1]; half = 1 << (j - 1)
        sp_.append([min(prev[i], prev[i + half]) for i in range(n - (1 << j) + 1)])
        j += 1
    def rmq(a, b):  # min lcp[a..b], a<=b
        k = (b - a + 1).bit_length() - 1
        return min(sp_[k][a], sp_[k][b - (1 << k) + 1])
    for r in range(n):
        v = 0
        if PSV[r] >= 0:
            v = max(v, rmq(PSV[r] + 1, r))
        if NSV[r] >= 0:
            v = max(v, rmq(r + 1, NSV[r]))
        lpf[sa[r]] = v
    return lpf

def r_function(u, nmax):
    """r[n] for 1<=n<=nmax (None if not within the word). T(n)=min k' with lpf[k']>=n; r=T+n."""
    lpf = lpf_array(u)
    r = [None] * (nmax + 1)
    best = math.inf
    # T(n) nondecreasing: scan positions
    ptr = 0
    for n in range(1, nmax + 1):
        while ptr < len(u) and lpf[ptr] < n:
            ptr += 1
        if ptr < len(u) and ptr + n <= len(u):
            r[n] = ptr + n
    return r

def r_brute(u, n):
    seen = set()
    for k in range(len(u) - n + 1):
        w = tuple(u[k:k + n])
        if w in seen:
            return k + n
        seen.add(w)
    return None

# ---------- T_d dynamics ----------
def parity_word(a, b, d, N):
    out = []; x = a
    for _ in range(N):
        if x % 2 == 0:
            out.append(0); x //= 2
        else:
            out.append(1); x = (d * x + b) // 2
    return out

def cycle_data(W, d):
    m = sum(W); P = len(W)
    D = 2 ** P - d ** m
    c = 0; mm = 0
    for i, w in enumerate(W):
        if w:
            mm += 1
            c += d ** (m - mm) * 2 ** i
    return D, c

def main():
    out = []
    pr = lambda *a: (print(*a), out.append(' '.join(map(str, a))))
    phi = (1 + 5 ** 0.5) / 2
    mustar = 5 / 3 + 4 * 10 ** 0.5 / 15
    repBK = 10 ** 0.5 - 1.5
    pr(f"constants: phi={phi:.6f} phi^2={phi*phi:.6f} BK rep*={repBK:.7f} mu*={mustar:.7f} 1/(rep*-1)={1/(repBK-1):.6f}")

    # [K1] brute cross-check of r(n)
    fails = 0
    gold = to_ABDC(periodic_cf_value([], [1]))
    for rho in [Fraction(0), Fraction(1, 3), Fraction(2, 7)]:
        u = sturmian(gold, rho, 600)
        r = r_function(u, 40)
        for n in range(1, 41):
            if r[n] != r_brute(u, n): fails += 1
    rnd = random.Random(1)
    for t in range(30):
        u = [rnd.randint(0, 1) for _ in range(300)]
        r = r_function(u, 12)
        for n in range(1, 13):
            if r[n] != r_brute(u, n): fails += 1
    pr(f"[K1] r(n) via lpf vs brute force (Fibonacci-slope words n<=40, random words n<=12): {fails} failures")

    parts = sys.argv[1:] or ['K2','K3','K4','K5']
    if 'K2' in parts:
     pass
    # [K2a] Fibonacci word (characteristic: rho = alpha, lower) rep -> phi
    N = 30000
    A, B, D, C = gold  # alpha = 1/phi ... check
    pr(f"golden alpha cf: {cf_quadratic(A,B,D,C,8)}")
    # characteristic word c_alpha = s_{alpha,alpha}: rho=alpha is irrational; shift by one: s_{alpha,0} = 0 c_alpha
    u = sturmian(gold, Fraction(0), N + 1)[1:]
    r = r_function(u, N // 3)
    ratios = [(r[n] / n, n) for n in range(50, N // 3) if r[n]]
    # liminf estimate: min over n in last third
    tail = [x for x in ratios if x[1] > N // 12]
    pr(f"[K2a] Fibonacci word: min r(n)/n over n in ({N//12},{N//3}) = {min(tail)[0]:.6f} at n={min(tail)[1]} (phi={phi:.6f})")

    # [K2b] BK extremal slope [0; 2,1,1, 2,1,1, ...]: scan intercepts, report max over rho of liminf-estimate
    bk = to_ABDC(periodic_cf_value([], [2, 1, 1]))
    pr(f"BK slope (A,B,D,C)={bk}, cf={cf_quadratic(*bk, 9)}, value={(bk[0]+bk[1]*bk[3]**0 * bk[2]**0.5)/bk[3]:.9f}")
    N = 20000
    best = None
    for num in range(0, 60):
        rho = Fraction(num, 60)
        for upper in (False, True):
            u = sturmian(bk, rho, N)
            r = r_function(u, N // 3)
            tail = [r[n] / n for n in range(N // 12, N // 3) if r[n]]
            est = min(tail)
            if best is None or est > best[0]:
                best = (est, rho, upper)
    pr(f"[K2b] slope [0;(2,1,1)^inf], 120 intercepts: max_rho min_{{n in ({N//12},{N//3})}} r(n)/n = {best[0]:.6f} at rho={best[1]} upper={best[2]}  (BK: sqrt10-3/2={repBK:.6f})")
    rho_star, up_star = best[1], best[2]

    # [K3] ledger for d=5, d=7 at slope alpha' = [0;1,10,(2,1,1)^inf] (alpha' > 0.894)
    sl = to_ABDC(periodic_cf_value([1, 10], [2, 1, 1]))
    aval = (sl[0] + sl[1] * sl[2] ** 0.5) / sl[3]
    pr(f"[K3] slope alpha'={aval:.6f} cf={cf_quadratic(*sl, 10)}; alpha' log2 7={aval*math.log2(7):.5f} vs mu*={mustar:.5f}")
    N = 60000
    best3 = None
    for num in range(0, 40):
        rho = Fraction(num, 40)
        for upper in (False, True):
            u = sturmian(sl, rho, N)
            r = r_function(u, N // 3)
            tail = [r[n] / n for n in range(N // 12, N // 3) if r[n]]
            est = min(tail)
            if best3 is None or est > best3[0]:
                best3 = (est, rho, upper, r)
    est, rho3, up3, r3 = best3
    pr(f"      max over 80 intercepts of min r(n)/n (n in ({N//12},{N//3})): {est:.6f} at rho={rho3} upper={up3}")
    for d in (5, 7):
        kap = max(1.0, aval * math.log2(d))
        F = [n - (kap - 1) * (r3[n] - n) for n in range(1, N // 3) if r3[n]]
        blocks = [max(F[i:i + 2000]) for i in range(0, len(F), 4000)]
        pr(f"      d={d}: kappa={kap:.5f}; max F(n) over successive n-blocks: " + ", ".join(f"{b:.1f}" for b in blocks))
    # same at BK extremal word (slope ~0.3874 and its complement): d=5 margin
    for comp in (False, True):
        u = sturmian(bk, rho_star, 20000, up_star)
        if comp: u = [1 - x for x in u]
        al = sum(u) / len(u)
        r = r_function(u, 20000 // 3)
        for d in (5, 7):
            kap = max(1.0, al * math.log2(d))
            F = [n - (kap - 1) * (r[n] - n) for n in range(1, 20000 // 3) if r[n]]
            pr(f"      BK word{' (complemented)' if comp else ''} density {al:.4f}, d={d}, kappa={kap:.4f}: max F on n<=6666 = {max(F):.1f}, on last quarter = {max(F[len(F)*3//4:]):.1f}")

    # [K4] self-contained level bound
    slopes = {'golden': gold, 'BK': bk, 'sqrt2-1': to_ABDC(periodic_cf_value([], [2])),
              '[0;3^inf]': to_ABDC(periodic_cf_value([], [3])), '[0;1,4,1,4..]': to_ABDC(periodic_cf_value([], [1, 4])),
              '[0;5,1,1,5,1,1]': to_ABDC(periodic_cf_value([], [5, 1, 1]))}
    k4fail = 0; k4cases = 0
    for name, S in slopes.items():
        cf = cf_quadratic(*S, 40)
        q = [1, cf[1]]
        for a in cf[2:]:
            q.append(a * q[-1] + q[-2])
        N = 9000
        for num in range(0, 24):
            for upper in (False, True):
                u = sturmian(S, Fraction(num, 24), N, upper)
                r = r_function(u, N // 2)
                for m in range(1, len(q) - 1):
                    qm, a = q[m], cf[m + 1]
                    if 3 * q[m + 1] + qm > N // 2: break
                    y = (math.sqrt(1 + 4 * a) - 1) / 2
                    lo, hi = max(1, int(0.5 * y * qm)), min(N // 2, 3 * q[m + 1])
                    best_ratio = max((n / (r[n] - n), n) for n in range(lo, hi) if r[n])
                    k4cases += 1
                    target = min(y - 1.0 / qm, (a * qm - 2) / ((y + 1) * qm + 1))
                    if best_ratio[0] < target - 1e-12:
                        k4fail += 1
                        pr(f"   K4 FAIL {name} rho={num}/24 m={m} q={qm} a={a} best={best_ratio} target={target}")
    pr(f"[K4] Lemma-8 level bound max_n n/(r(n)-n) >= min(y_a-1/q, (aq-2)/((y_a+1)q+1)): {k4cases} (slope,intercept,level) cases, {k4fail} failures")

    # [K5] Lemma R on genuine rationals, exact
    rnd = random.Random(20261209)
    for d in (3, 5, 7):
        fired = 0; bad_size = 0; bad_fire = 0; windows = 0; ntr = 0
        while ntr < 40:
            if ntr % 2 == 0:
                b = rnd.choice([1, 1, 1, 3, 5, 7, 9, 11, 13, 15, 27, 33, 101, 255])
                a = rnd.randint(-10 ** 6, 10 ** 6)
                if math.gcd(a, b) != 1: continue
            else:
                # eventually periodic rational with word V W^inf: x = (2^|V| r_W - c_V)/d^{|V|_1}
                W = [rnd.randint(0, 1) for _ in range(rnd.randint(1, 14))]
                V = [rnd.randint(0, 1) for _ in range(rnd.randint(0, 30))]
                Dw, cw = cycle_data(W, d)
                Dv, cv = cycle_data(V, d) if V else (0, 0)
                x = (2 ** len(V) * Fraction(cw, Dw) - cv) / d ** sum(V)
                a, b = x.numerator, x.denominator
                if b < 0: a, b = -a, -b
                assert b % 2 == 1
                assert parity_word(a, b, d, len(V) + 3 * len(W)) == (V + W * 3)
            ntr += 1
            N = 200
            u = parity_word(a, b, d, N)
            pref = [0]
            for x in u: pref.append(pref[-1] + x)
            beta = min(Fraction(1), Fraction(max(1, sum(u)), N))
            c = max(Fraction(pref[j] - pref[i]) - beta * (j - i) for i in range(N + 1) for j in range(i, N + 1))
            c = math.ceil(c)
            kap = max(1.0, float(beta) * math.log2(d))
            xs = [Fraction(a, b)]
            for k in range(N):
                x = xs[-1]
                xs.append(x / 2 if u[k] == 0 else (d * x + 1) / 2)
            for s in range(N):
                if abs(xs[s]) > d ** c * 2 ** ((kap - 1) * s) * (abs(xs[0]) + s) * (1 + 1e-12):
                    bad_size += 1
            # common-extension table ext[k][kp] = length of agreement of u[k:] and u[kp:]
            ext = [[0] * (N + 1) for _ in range(N + 1)]
            for k in range(N - 1, -1, -1):
                for kp in range(N - 1, k, -1):
                    if u[k] == u[kp]:
                        ext[k][kp] = ext[k + 1][kp + 1] + 1
            for k in range(N):
                cw = 0; m = 0
                aS = xs[k] * b
                assert aS.denominator == 1
                aS = int(aS)
                for P in range(1, N - k):
                    if u[k + P - 1]:
                        cw = d * cw + 2 ** (P - 1); m += 1
                    kp = k + P
                    n = ext[k][kp]
                    if n == 0: continue
                    L = P + n
                    Dw = 2 ** P - d ** m
                    val = aS * Dw - b * cw
                    windows += 1
                    if val % (2 ** L) != 0:
                        bad_fire += 1
                    bound = b * d ** (2 * c) * 2 ** (kap * P + (kap - 1) * k) * (abs(xs[0]) + k + P)
                    if abs(val) >= bound:
                        bad_size += 1
                    Lam = math.log2(b * d ** (2 * c)) + math.log2(abs(float(xs[0])) + k + P)
                    if L - P > (kap - 1) * (k + P) + Lam:
                        fired += 1
                        if xs[k] != Fraction(cw, Dw):
                            bad_fire += 1
        pr(f"[K5] d={d}: {windows} windows on 40 rationals; criterion fired {fired} times; size/height-bound violations {bad_size}; shadowing or false-firing errors {bad_fire}")
    with open(__file__.replace('.py', '.out'), 'w') as fh:
        fh.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    main()
