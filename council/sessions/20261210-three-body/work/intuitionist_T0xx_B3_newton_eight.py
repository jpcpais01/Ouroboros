# Model prediction transplanted to Newton (a test, not a theorem): in the strong-force pants
# pi < l/n_s <= l_8/6, with equality on the right only for the figure-eight.  Newton analogue: is T*/n_s maximal at
# the eight among STUTTER-FREE orbits (the model has no stutters)?  Data: Hristov-Hristova 2024 (arXiv 2404.16526),
# 12,431 Euler-configuration i.c.s, raw syzygy strings (same files and parsing as craftsman_T018_euler6333.py).
# usage: python3 intuitionist_T0xx_B3_newton_eight.py /tmp/sofia
import sys, numpy as np
D = sys.argv[1] if len(sys.argv) > 1 else '/tmp/sofia'
nums = [l.split() for l in open(D + '/e_100_12431.txt') if l.strip()]
syz = [l.split() for l in open(D + '/e_syz_12431.txt') if l.strip()]
out = {}
for (vx, vy, T, Ts), (st, cnt) in zip(nums, syz):
    raw = list(st)
    if not (raw[0] == raw[-1] and len(raw) - 1 == int(cnt)): continue
    raw = raw[:-1]; n = len(raw)
    if any(raw[i] == raw[(i+1) % n] for i in range(n)): continue          # keep stutter-free only
    key = round(float(Ts), 7)
    out[key] = (float(Ts), n, ''.join(raw))
L = sorted(out.values(), key=lambda r: -r[0]/r[1])
r8 = [r for r in L if r[1] == 6][0][0]/6
print(f"stutter-free distinct orbits: {len(L)};  eight: T*/n_s = {r8:.6f}")
print(f"orbits with T*/n_s > eight's: {sum(r[0]/r[1] > r8*(1+1e-7) for r in L)}")
print("largest T*/n_s:")
for Ts, n, s in L[:8]: print(f"   T*={Ts:9.4f} n_s={n:4d} T*/n_s={Ts/n:.5f}  syz={s[:48]}")
print("smallest T*/n_s:")
for Ts, n, s in L[-3:]: print(f"   T*={Ts:9.4f} n_s={n:4d} T*/n_s={Ts/n:.5f}")
print(f"pi/4 = {np.pi/4:.5f}")

# second, independent set: Li-Liao 2017 (695 orbits; reduced syzygy count via the Architect's T009 dictionary)
rows = [l.split() for l in open('architect_Tidea_liao_orbits.txt') if not l.startswith('#')]
E = {'a': [1, 3], 'A': [3, 1], 'b': [2, 3], 'B': [3, 2]}
def syzw(w):
    s = []
    for c in w:
        for x in E[c]:
            if s and s[-1] == x: s.pop()
            else: s.append(x)
    while len(s) > 1 and s[0] == s[-1]: s = s[1:-1]
    return s
LL = sorted(((float(r[5]), len(syzw(r[7])), r[0], r[7]) for r in rows), key=lambda r: -r[0]/r[1])
print(f"\nLi-Liao 2017: {len(LL)} orbits; largest T*/n_s:")
for Ts, n, cl, w in LL[:5]: print(f"   {cl:6s} T*={Ts:8.3f} n_s={n:4d} T*/n_s={Ts/n:.5f}  word={w[:30]}")
print(f"smallest: {LL[-1][0]/LL[-1][1]:.5f}")
