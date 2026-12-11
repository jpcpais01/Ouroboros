"""skeptic_T027_ref.py -- independent reference solution (mpmath odefun, own right-hand side) for the generic
test orbit of skeptic_T027_rigtest.py: positions, velocities, 4 planar variations, 2 vertical variations at t = 1/2.
Writes skeptic_T027_ref.json (45 significant digits; the odefun tolerance is 1e-40)."""
import json, time, os
import mpmath as mp
mp.mp.dps = 45
# First choice (q = .81,-.33,-.62,.07; v = .21,.48,.37,-.29) was a bad test orbit: bodies 2 and 3 fall towards each
# other and the direct interval method loses all digits at t = 0.18 (it then REFUSES the step: safe, but no test).
q0 = ['1.0', '0.05', '-0.45', '0.80']         # bodies 1,2 ; body 3 = -(1+2): a perturbed Lagrange triangle
v0 = ['-0.03', '0.70', '-0.66', '-0.30']
NV, NZ = 4, 2


def initial(cv):
    z = cv('0')
    q = [cv(s) for s in q0]; v = [cv(s) for s in v0]
    y = q + [-(q[0] + q[2]), -(q[1] + q[3])] + v + [-(v[0] + v[2]), -(v[1] + v[3])]
    for (i, j) in [(0, 4), (1, 5), (8, 10), (9, 11)]:      # d/dx1, d/dy1, d/dvx2, d/dvy2 (body 3 compensates)
        col = [z] * 12
        col[i] = cv('1'); col[j] = cv('-1')
        y = y + col
    y = y + [cv('1'), z, cv('-1'), z, cv('0.5'), cv('-0.5')]
    y = y + [z, cv('1'), cv('-1'), cv('0.25'), z, cv('-0.25')]
    return y


def my_rhs(t, y):
    P = [(y[2 * i], y[2 * i + 1]) for i in range(3)]
    out = list(y[6:12])
    A = [[mp.mpf(0), mp.mpf(0)] for _ in range(3)]
    r3 = {}
    for i in range(3):
        for j in range(3):
            if i != j:
                dx, dy = P[j][0] - P[i][0], P[j][1] - P[i][1]
                r = mp.sqrt(dx * dx + dy * dy)
                r3[(i, j)] = (dx, dy, r)
                A[i][0] += dx / r ** 3; A[i][1] += dy / r ** 3
    out += [A[0][0], A[0][1], A[1][0], A[1][1], A[2][0], A[2][1]]
    for c in range(NV):
        b = 12 + 12 * c
        dq = [(y[b + 2 * i], y[b + 2 * i + 1]) for i in range(3)]
        out += list(y[b + 6:b + 12])
        for i in range(3):
            ax = ay = mp.mpf(0)
            for j in range(3):
                if i != j:
                    dx, dy, r = r3[(i, j)]
                    ex, ey = dq[j][0] - dq[i][0], dq[j][1] - dq[i][1]
                    s = dx * ex + dy * ey
                    ax += ex / r ** 3 - 3 * s * dx / r ** 5
                    ay += ey / r ** 3 - 3 * s * dy / r ** 5
            out += [ax, ay]
    vb = 12 + 12 * NV
    for c in range(NZ):
        b = vb + 6 * c
        out += list(y[b + 3:b + 6])
        for i in range(3):
            out.append(sum((y[b + j] - y[b + i]) / r3[(i, j)][2] ** 3 for j in range(3) if j != i))
    return out


if __name__ == "__main__":
    t1 = time.time()
    ref = mp.odefun(my_rhs, 0, initial(mp.mpf), tol=mp.mpf(10) ** -40, degree=60)(mp.mpf(1) / 2)
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump({"t": "1/2", "seconds": time.time() - t1, "y": [mp.nstr(x, 45) for x in ref]},
              open(os.path.join(here, "skeptic_T027_ref.json"), "w"), indent=0)
    print("done", time.time() - t1)
