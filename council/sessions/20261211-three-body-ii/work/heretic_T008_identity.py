"""Pointwise check (random states, mpmath 40 digits) of the Sturm identities at L=0, general masses.
 w3 = 2 Im(z1 conj z2) (mass-normalised Jacobi), I = sum m|q|^2 (COM frame), K kinetic, U = sum m_i m_j / r_ij
 (W)  d/dt( w3'/(4I) ) = -[ K/I^2 + (1/(4I)) sum (m_i+m_j)/r_ij^3 ] w3
 (V)  d/dt( I v' ) = -P v ,  v = w3/I ,  P = 8K - I'^2/I + I sum (m_i+m_j)/r_ij^3 - 2U
 and the sign of the potential part  G = I sum (m_i+m_j)/r^3 - 2U  (>=0 for equal masses by Chebyshev)."""
import mpmath as mp, random
mp.mp.dps = 40
def cross(a, b): return a[0]*b[1] - a[1]*b[0]
def dot(a, b): return a[0]*b[0] + a[1]*b[1]
def state(m, rnd):
    M = sum(m)
    q = [[mp.mpf(rnd.uniform(-1, 1)) for _ in range(2)] for _ in range(3)]
    v = [[mp.mpf(rnd.uniform(-1, 1)) for _ in range(2)] for _ in range(3)]
    for X in (q, v):
        c = [sum(m[i]*X[i][k] for i in range(3))/M for k in range(2)]
        for i in range(3):
            for k in range(2): X[i][k] -= c[k]
    # remove angular momentum by a rigid rotation rate
    L = sum(m[i]*cross(q[i], v[i]) for i in range(3)); I = sum(m[i]*dot(q[i], q[i]) for i in range(3))
    w = L/I
    for i in range(3):
        v[i] = [v[i][0] + w*q[i][1], v[i][1] - w*q[i][0]]
    return q, v
def derived(m, q, v):
    M = sum(m)
    a = [[mp.mpf(0)]*2 for _ in range(3)]
    U = 0; S = 0
    for i in range(3):
        for j in range(3):
            if i != j:
                d = [q[j][k] - q[i][k] for k in range(2)]; r = mp.sqrt(dot(d, d))
                a[i] = [a[i][k] + m[j]*d[k]/r**3 for k in range(2)]
                if i < j: U += m[i]*m[j]/r; S += (m[i]+m[j])/r**3
    I = sum(m[i]*dot(q[i], q[i]) for i in range(3)); Id = 2*sum(m[i]*dot(q[i], v[i]) for i in range(3))
    K = sum(m[i]*dot(v[i], v[i]) for i in range(3))/2
    Idd = 4*K - 2*U
    mu1 = m[0]*m[1]/(m[0]+m[1]); mu2 = (m[0]+m[1])*m[2]/M
    J = lambda X: ([mp.sqrt(mu1)*(X[1][k]-X[0][k]) for k in range(2)],
                   [mp.sqrt(mu2)*(X[2][k]-(m[0]*X[0][k]+m[1]*X[1][k])/(m[0]+m[1])) for k in range(2)])
    z1, z2 = J(q); z1d, z2d = J(v); z1dd, z2dd = J(a)
    w3 = 2*cross(z2, z1); w3d = 2*(cross(z2d, z1) + cross(z2, z1d)); w3dd = 2*(cross(z2dd, z1) + 2*cross(z2d, z1d) + cross(z2, z1dd))
    Icheck = dot(z1, z1) + dot(z2, z2)
    return I, Id, Idd, K, U, S, w3, w3d, w3dd, Icheck
rnd = random.Random(7)
worstW = worstV = 0; Gmin_eq = mp.inf; Gneg = 0; Pneg = 0; ntest = 0
for trial in range(4000):
    m = [mp.mpf(1)]*3 if trial % 2 == 0 else [mp.mpf(rnd.uniform(0.05, 3)) for _ in range(3)]
    q, v = state(m, rnd)
    I, Id, Idd, K, U, S, w3, w3d, w3dd, Ic = derived(m, q, v)
    assert abs(I - Ic) < mp.mpf(10)**-30
    qq = K/I**2 + S/(4*I)
    resW = w3dd/(4*I) - w3d*Id/(4*I**2) + qq*w3
    P = 8*K - Id**2/I + I*S - 2*U
    resV = (w3dd - w3d*Id/I - w3*Idd/I + w3*Id**2/I**2) + P*w3/I
    worstW = max(worstW, abs(resW)/abs(qq*w3)); worstV = max(worstV, abs(resV)/(abs(P*w3/I)+abs(w3dd)))
    G = I*S - 2*U
    if trial % 2 == 0: Gmin_eq = min(Gmin_eq, G*mp.sqrt(I))
    else:
        ntest += 1; Gneg += (G < 0); Pneg += (P < 0)
print("worst relative residual  (W): %s   (V): %s" % (mp.nstr(worstW, 3), mp.nstr(worstV, 3)))
print("equal masses: min of sqrt(I)*G over 2000 random shapes = %s (>=0, =0 only at Lagrange)" % mp.nstr(Gmin_eq, 6))
print("unequal masses: G<0 in %d of %d random states; P<0 in %d" % (Gneg, ntest, Pneg))
