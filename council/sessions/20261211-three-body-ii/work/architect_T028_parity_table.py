"""ARCHITECT T028 §3: the parity corollary, evaluated.
  (-1)^{ind_sp(gamma_0)} = -sign(b1 b2 b3) sign(Delta)                       [hill_det_tumbling + (ii) in space]
  (-1)^{ind(Gamma_i)}    = -sign(b_i) sign(Delta) sign((b_i-b_j)(b_i-b_k))   [lawK_tangent on Gamma_i + T025 (e) + (ii)]
  ratio = sign(b_j b_k (b_i-b_j)(b_i-b_k)) = (-1)^{m_i},  m_i = #{j != i : 1/b_j < 1/b_i}   (SCHOLAR T027, Prop. M (b) mod 2)
Checked here: the sign identity on random triples, and the table for the eight and I.B_1 (values from T023, T025)."""
import random
sg = lambda x: (x > 0) - (x < 0)
random.seed(28); bad = 0
for _ in range(200000):
    b = [random.uniform(-5, 5) for _ in range(3)]
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        m = sum(1 for x in (j, k) if 1 / b[x] < 1 / b[i])
        if sg(b[j] * b[k] * (b[i] - b[j]) * (b[i] - b[k])) != (-1) ** m: bad += 1
print("sign identity failures on 200000 random triples x 3 axes:", bad)
for name, axes, b, sD, ind_pl, nraw, negB in [
    ("eight", ("normal (Henon)", "long (P12)", "short (Gamma_2)"), (-14.364051, -3.934852, 1.460013), +1, 2, 6, 1),
    ("I.B_1", ("normal", "b*=-4.03", "b*=-2.11"), (11.83, -4.03, -2.11), +1, 9, None, 2)]:
    p0 = -sg(b[0] * b[1] * b[2]) * sD
    print(f"{name}: (-1)^ind_sp(gamma_0) = {p0:+d}", end="")
    if nraw is not None:
        print(f"   [(T2): ind_sp = ind_pl + n_raw - negB = {ind_pl} + {nraw} - {negB} = {ind_pl + nraw - negB}]")
    else:
        print(f"   [(T2): ind_sp = {ind_pl} + n_raw - {negB}, n_raw even => parity {(-1) ** (ind_pl - negB):+d}]")
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        pi = -sg(b[i]) * sD * sg((b[i] - b[j]) * (b[i] - b[k]))
        m = sum(1 for x in (j, k) if 1 / b[x] < 1 / b[i])
        kind = "hyperbolic" if (b[i] - b[j]) * (b[i] - b[k]) < 0 else "elliptic"
        print(f"   axis {axes[i]:16s} b*={b[i]:+10.4f}  tumbling pair {kind:10s}  (-1)^ind(Gamma_i) = {pi:+d}   m_i = {m}   p0*(-1)^m = {p0 * (-1) ** m:+d}")
