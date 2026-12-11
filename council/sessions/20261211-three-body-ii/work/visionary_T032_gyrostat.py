"""
visionary_T032_gyrostat.py -- the whole vertical-index curve of the unfolded triple point against the
leading-order GYROSTAT model (no new integration: the data are the CRAFTSMAN's files
craftsman_T027_unfold_I.B_1_b.out, _c.out; T031 section 3 compared only the two zeros).

Model (CRAFTSMAN T031 section 3, from HERETIC T025 (b) centred at the periodic member):
    rho(mu) = B (mu - delta e_3),     return map  mu -> mu - rho(mu) x mu,
which is one step of the Zhukovsky-Volterra gyrostat  dM/dt = M x A (M - k)  with A = frakB, k = delta e_3,
and is the gradient system of  G(mu) = -(1/2) (mu - delta e_3) . B (mu - delta e_3)  on the spheres |mu| = L*.
Linearised at the planar orbit mu = t e_3 (2 x 2, area preserving):
    2 - c(t) = det(A - 1) = (t b_1 - chi (t - delta)) (t b_2 - chi (t - delta)).
Test of the model as a CURVE: tensor (b_1, b_2, chi) taken at EQUAL masses (I.B_1), delta measured.
"""
import re, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
b1, b2, chi = -4.03347637, -2.1121686, 11.829359
for f in ('craftsman_T027_unfold_I.B_1_b.out', 'craftsman_T027_unfold_I.B_1_c.out', 'craftsman_T027_unfold_I.B_1.out'):
    txt = open(os.path.join(HERE, f)).read().splitlines()
    m = re.search(r"masses \((.*?)\).*delta = ([-+0-9.e]+).*chi\* = ([-+0-9.e]+)", txt[1])
    masses, delta, chi_there = m.group(1), float(m.group(2)), float(m.group(3))
    rows = []
    for l in txt[3:]:
        mm = re.match(r"\s*([-+][0-9.]+)\s+([-+][0-9.]+)\s+([-+][0-9.]+e[-+][0-9]+)\s", l)
        if mm:
            rows.append([float(mm.group(i)) for i in (1, 2, 3)])
    A = np.array(rows)
    t = A[:, 0] * delta
    pred = (t * b1 - chi * (t - delta)) * (t * b2 - chi * (t - delta))
    print("%s   masses (%s)   delta = %.4e   chi* at these masses %.3f (equal masses %.3f)   %d orbits"
          % (f, masses, delta, chi_there, chi, len(A)))
    print("     L*/delta   (2-c)/delta^2 measured   gyrostat   ratio")
    for x, v, p in zip(A[:, 0], A[:, 2], pred):
        flag = "" if abs(p) > 0.02 * chi ** 2 * delta ** 2 else "   (near a zero of the model)"
        print("     %+.3f      %+10.4f           %+10.4f   %7.4f%s" % (x, v / delta ** 2, p / delta ** 2, v / p, flag))
    ok = np.abs(pred) > 0.02 * chi ** 2 * delta ** 2
    r = A[ok, 2] / pred[ok]
    print("     away from the zeros (%d orbits): ratio between %.4f and %.4f, median %.4f" % (ok.sum(), r.min(), r.max(), np.median(r)))
    # measured minimum between the zeros against the model's
    print("     minimum of (2-c)/delta^2: measured %.4f at L*/delta = %.3f ; model %.4f at %.3f"
          % ((A[:, 2] / delta ** 2).min(), A[np.argmin(A[:, 2]), 0],
             -(chi * (b1 - b2)) ** 2 / (4 * (chi - b1) * (chi - b2)),
             (chi * (2 * chi - b1 - b2)) / (2 * (chi - b1) * (chi - b2))))
