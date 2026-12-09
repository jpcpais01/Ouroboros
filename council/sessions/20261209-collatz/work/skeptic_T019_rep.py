"""SKEPTIC T019: independent check of HERETIC T017 d=7 failure claim and calibration (Fibonacci, BK extremal),
using my own C suffix-array/LPF code skeptic_T019_lpf.c (validated against brute force here)."""
import mpmath as mp, subprocess, random, math, sys, os
mp.mp.dps = 120
EXE = "/tmp/sk/lpf"
def cf_val(pre, per, reps=200):
    a = pre + per*reps; x = mp.mpf(0)
    for t in reversed(a[1:]): x = 1/(t + x)
    return a[0] + x
def word(alpha, rho, N):
    S = 2**380; A = int(mp.floor(alpha*S)); R = int(mp.floor(rho*S))
    out = bytearray(N); prev = R // S
    for k in range(1, N+1):
        v = k*A + R; fl = v // S
        fr = (v - fl*S)
        assert min(fr, S-fr) > S >> 250 or k < 1      # far from integer hits
        out[k-1] = 48 + (fl - prev); prev = fl
    return bytes(out)
def rfun(w):
    fn = "/tmp/sk/w.bin"; open(fn, "wb").write(w)
    o = subprocess.run([EXE, fn], capture_output=True, text=True).stdout.split("\n")
    r = {}
    for line in o:
        if line: n, v = map(int, line.split()); r[n] = v
    return r
def r_brute(w, n):
    seen = set()
    for p in range(len(w)-n+1):
        f = w[p:p+n]
        if f in seen: return p+n
        seen.add(f)
    return None
def main():
  # validation
  rnd = random.Random(19); bad = 0; tot = 0
  tests = [bytes(48+rnd.randint(0,1) for _ in range(rnd.randint(5,300))) for _ in range(150)]
  tests += [word(cf_val([0],[1]), mp.mpf(0), 400), word(cf_val([0,1,10],[2,1,1]), mp.mpf(13)/20, 500)]
  for w in tests:
      r = rfun(w)
      for n in range(1, len(w)):
          b = r_brute(w, n); tot += 1
          if b != r.get(n): bad += 1
  print(f"[V] C LPF r(n) vs brute force: {tot} (word,n) pairs, {bad} mismatches")
  def report(name, alpha, rho, N, kap_list=()):
      w = word(alpha, rho, N); r = rfun(w); nmax = max(r)
      print(f"{name}: N={N}, r(n) known for n<={nmax}")
      k = 10
      while 2**(k+1) <= nmax:
          blk = [(r[n]/n, n) for n in range(2**k, 2**(k+1))]
          mn = min(blk); s = f"  n in [2^{k},2^{k+1}): min r(n)/n = {mn[0]:.6f} at n={mn[1]}"
          for d, kap in kap_list:
              F = max(n - (kap-1)*(r[n]-n) for n in range(2**k, 2**(k+1)))
              s += f" | d={d} max F={F:.1f}"
          print(s); k += 1
      return r
  phi = (1+mp.sqrt(5))/2
  report("Fibonacci word (slope 1/phi^2, rho=alpha)", 1/phi**2, 1/phi**2, 2_000_000)
  print(f"   phi = {mp.nstr(phi,8)}")
  bk = (mp.sqrt(10)-2)/3
  report("BK slope (sqrt10-2)/3, rho=1/3", bk, mp.mpf(1)/3, 2_000_000)
  print(f"   sqrt10-3/2 = {mp.nstr(mp.sqrt(10)-1.5,8)}")
  al = cf_val([0,1,10],[2,1,1]); L7 = mp.log(7,2); L5 = mp.log(5,2)
  k7 = al*L7; k5 = al*L5
  print(f"alpha' = {mp.nstr(al,10)}, kappa7 = {mp.nstr(k7,8)}, kappa7/(kappa7-1) = {mp.nstr(k7/(k7-1),8)}, mu* = {mp.nstr((mp.sqrt(10)-1.5)/(mp.sqrt(10)-2.5),8)}, mu*/log2 7 = {mp.nstr((mp.sqrt(10)-1.5)/(mp.sqrt(10)-2.5)/L7,8)}")
  NN = int(sys.argv[1]) if len(sys.argv) > 1 else 4_000_000
  report("d=7 word alpha'=[0;1,10,(2,1,1)^inf], rho=13/20", al, mp.mpf(13)/20, NN, [(7, float(k7)), (5, float(max(1,k5)))])
  for rho in [mp.mpf(0), mp.mpf(1)/3, mp.mpf(1)/2, al]:
      report(f"   same slope, rho={mp.nstr(rho,6)}", al, rho, 1_000_000, [(7, float(k7))])

if __name__ == '__main__':
  main()
