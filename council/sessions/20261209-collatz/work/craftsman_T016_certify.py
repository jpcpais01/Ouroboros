"""CRAFTSMAN T016: certified mu^_n(u 2^s) in Arb ball arithmetic with TWO-SIDED band truncation.
Keeping only S_k in [Lo_k, Up_k] for every k computes EXACTLY E[e(phase); S_k in band for all k], so
|mu^ - computed| <= sum_k [P(S_k > Up_k) + P(S_k < Lo_k)],
P(S_k > U) = P(Bin(U,1/2) <= k-1),  P(S_k < Lo) = P(Bin(Lo-1,1/2) >= k)   (exact rationals, rounded up).
usage:  certify n s [u] [prec]          or      phi M [prec]  (phi(m)=mu^_m(1), m=1..M -> json)"""
import sys, math, json, time
from fractions import Fraction
from flint import arb, acb, fmpq, ctx
from craftsman_T016_scan import Up, Lo

def binom_cdf_tail(n, k_le=None, k_ge=None):
    # exact P(Bin(n,1/2) <= k_le) or P(Bin(n,1/2) >= k_ge) as Fraction
    if k_le is not None:
        if k_le < 0: return Fraction(0)
        c, s = 1, 0
        for j in range(0, min(k_le, n)+1): s += c; c = c*(n-j)//(j+1)
        return Fraction(s, 2**n)
    if k_ge > n: return Fraction(0)
    return binom_cdf_tail(n, k_le=n-k_ge)        # symmetry

def tail_bound(n):
    tot = Fraction(0)
    for k in range(1, n+1):
        tot += binom_cdf_tail(Up(k), k_le=k-1)
        if Lo(k) > k: tot += binom_cdf_tail(Lo(k)-1, k_ge=k)
    return tot

def mu_ball(n, s, u=1, prec=800):
    ctx.prec = prec
    N = 3**n; half = arb(fmpq(1, 2)); P = None; prevlo = None
    inv2 = pow(2, -1, N)
    for k in range(1, n+1):
        m = 3**(n+1-k); lo, up = Lo(k), Up(k)
        if k == 1:
            Q = []; w = arb(1)
            for t in range(1, up+1):
                w = w*half
                if t >= lo: Q.append(acb(w))
        else:
            Q = []; G = acb(0)
            for t in range(prevlo+1, up+1):          # G(t) = (G(t-1) + P(t-1))/2
                j = t-1-prevlo
                G = (G + P[j])*half if 0 <= j < len(P) else G*half
                if t >= lo: Q.append(G)
        # phases (u 2^{s-t} mod m)/m for t = lo..up
        d = s - lo
        y = (u*(pow(2, d, m) if d >= 0 else pow(pow(2, -1, m), -d, m))) % m
        inv2m = pow(2, -1, m); newP = []
        for i in range(up-lo+1):
            sn, cs = arb.sin_cos_pi_fmpq(fmpq(2*y, m)); newP.append(Q[i]*acb(cs, sn))
            y = (y*inv2m) % m
        P = newP; prevlo = lo
    tot = acb(0)
    for v in P: tot += v
    return tot

if __name__ == "__main__":
    if sys.argv[1] == "phi":
        M = int(sys.argv[2]); prec = int(sys.argv[3]) if len(sys.argv) > 3 else 700
        out = {}; fn = f"craftsman_T016_phi_{M}.json"
        for m in range(1, M+1):
            z = mu_ball(m, 0, 1, prec); tb = tail_bound(m)
            up_ = float((abs(z).upper())) + float(tb)*(1+1e-9)
            out[m] = dict(re=float(z.real.mid()), im=float(z.imag.mid()), rad=float(abs(z).rad()), tail=float(tb), abs_upper=up_)
            if m % 10 == 0:
                print(m, out[m], flush=True); json.dump(out, open(fn, "w"))
        json.dump(out, open(fn, "w"))
    else:
        n, s = int(sys.argv[2]), int(sys.argv[3]); u = int(sys.argv[4]) if len(sys.argv) > 4 else 1
        prec = int(sys.argv[5]) if len(sys.argv) > 5 else 800
        t0 = time.time(); z = mu_ball(n, s, u, prec); tb = tail_bound(n)
        a = abs(z); Lw = float((a.lower() - arb(float(tb)*(1+1e-9)+1e-300)).lower())
        print(json.dumps(dict(n=n, s=s, u=u, prec=prec, mid=float(a.mid()), rad=float(a.rad()), tail=float(tb),
                              L=Lw, secs=round(time.time()-t0, 1))), flush=True)
