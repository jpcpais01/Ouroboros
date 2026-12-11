r"""HERETIC T016: two exact identities behind the tumbling law, checked on random data (mpmath, 40 digits).

(E) Euler form of the vertical variational equation, ANY masses, ANY angular momentum L, any planar solution:
    write a centre-of-mass-free vertical variation as a tilt  zeta_i = c(t).q_i(t)  (c in R^2), put G = sum m_i q_i q_i^T
    (planar inertia tensor) and p = G c'.  Then      p' = L * Jr * c' = L * Jr * G^{-1} p,     Jr = [[0,-1],[1,0]].
    Equivalent pointwise statement, tested here at random phase points (positions q, velocities v, arbitrary c, c', and
    c'' chosen so that zeta'' = -Lap zeta holds):   G c'' + G' c' - L Jr c' = 0.
(P) Picone identity at L = 0:  sum m zeta'^2 - zeta.Lap.zeta = c'^T G c' + d/dt( c^T (X^T m X') c ).
(S2) SKEPTIC T007:  M (Q I - U) >= P * sum 1/r_k,  via  M Q I = sum_k (M-m_k) w_k/r_k + P sum_{k != l} ((M-m_k)/m_l) r_l^2/r_k^3.
"""
from mpmath import mp, mpf, matrix, rand, sqrt
mp.dps = 40
def rnd(a=-1, b=1): return a + (b-a)*rand()
worstE = worstP = worstS = mpf(0)
for trial in range(300):
    m = [rnd(0.1, 3) for _ in range(3)]; Mt = sum(m)
    q = [[rnd(), rnd()] for _ in range(3)]; v = [[rnd(), rnd()] for _ in range(3)]
    for a in range(2):                       # centre of mass at rest at 0
        cq = sum(m[i]*q[i][a] for i in range(3))/Mt; cv = sum(m[i]*v[i][a] for i in range(3))/Mt
        for i in range(3): q[i][a] -= cq; v[i][a] -= cv
    if trial % 2 == 0:                       # half of the samples: project to L = 0 by removing a rigid rotation
        L = sum(m[i]*(q[i][0]*v[i][1]-q[i][1]*v[i][0]) for i in range(3)); I = sum(m[i]*(q[i][0]**2+q[i][1]**2) for i in range(3))
        for i in range(3): v[i][0] += L/I*q[i][1]; v[i][1] -= L/I*q[i][0]
    L = sum(m[i]*(q[i][0]*v[i][1]-q[i][1]*v[i][0]) for i in range(3))
    def r3(i, j): return ((q[i][0]-q[j][0])**2+(q[i][1]-q[j][1])**2)**mpf(1.5)
    acc = [[sum(m[j]*(q[j][a]-q[i][a])/r3(i, j) for j in range(3) if j != i) for a in range(2)] for i in range(3)]
    def lap(z): return [sum(m[i]*m[j]*(z[i]-z[j])/r3(i, j) for j in range(3) if j != i) for i in range(3)]   # (Lap z)_i ; m_i z_i'' = -(Lap z)_i
    c = [rnd(), rnd()]; cd = [rnd(), rnd()]
    G = matrix(2, 2); Gd = matrix(2, 2)
    for a in range(2):
        for b in range(2):
            G[a, b] = sum(m[i]*q[i][a]*q[i][b] for i in range(3)); Gd[a, b] = sum(m[i]*(v[i][a]*q[i][b]+q[i][a]*v[i][b]) for i in range(3))
    # zeta = X c ; zeta'' = X'' c + 2 X' c' + X c'' must equal -m^{-1} Lap zeta.  X'' c = acc.c = -m^{-1} Lap (X c) holds identically
    # (Newton's equations are linear in positions with the same Laplacian), so the equation is  2 X' c' + X c'' = 0  as a vector in R^3.
    z = [q[i][0]*c[0]+q[i][1]*c[1] for i in range(3)]
    lz = lap(z); chk = max(abs(m[i]*(acc[i][0]*c[0]+acc[i][1]*c[1]) + lz[i]) for i in range(3))
    # solve X c'' = -2 X' c'  in the least-squares (mass metric) sense: c'' = -2 G^{-1} X^T m X' c' ; residual is zero because both sides are COM-free
    XmXd = matrix(2, 2)
    for a in range(2):
        for b in range(2): XmXd[a, b] = sum(m[i]*q[i][a]*v[i][b] for i in range(3))
    cdv = matrix(cd); cdd = -2*(G**-1)*(XmXd*cdv)
    res3 = max(abs(2*(v[i][0]*cd[0]+v[i][1]*cd[1]) + q[i][0]*cdd[0]+q[i][1]*cdd[1]) for i in range(3))
    Jr = matrix([[0, -1], [1, 0]])
    Eres = G*cdd + Gd*cdv - L*(Jr*cdv)
    worstE = max(worstE, abs(Eres[0]), abs(Eres[1]), chk, res3)
    if trial % 2 == 0:                       # Picone at L = 0: compare integrands; d/dt(c^T S c) with S = X^T m X' (symmetric at L=0)
        zd = [v[i][0]*c[0]+v[i][1]*c[1] + q[i][0]*cd[0]+q[i][1]*cd[1] for i in range(3)]
        lhs = sum(m[i]*zd[i]**2 for i in range(3)) - sum(z[i]*lz[i] for i in range(3))
        cv_ = matrix(c)
        # S' = X'^T m X' + X^T m X'' ;  X^T m X'' = -X^T Lap X
        Sd = matrix(2, 2)
        for a in range(2):
            for b in range(2): Sd[a, b] = sum(m[i]*v[i][a]*v[i][b] for i in range(3)) + sum(m[i]*q[i][a]*acc[i][b] for i in range(3))
        rhs = (cdv.T*G*cdv)[0] + (2*cdv.T*XmXd*cv_)[0] + (cv_.T*Sd*cv_)[0]
        worstP = max(worstP, abs(lhs-rhs)/(1+abs(lhs)))
    # (S2)
    r = [sqrt((q[(k+1) % 3][0]-q[(k+2) % 3][0])**2+(q[(k+1) % 3][1]-q[(k+2) % 3][1])**2) for k in range(3)]   # side opposite k
    w = [m[(k+1) % 3]*m[(k+2) % 3] for k in range(3)]; Pm = m[0]*m[1]*m[2]
    I = sum(w[k]*r[k]**2 for k in range(3))/Mt; U = sum(w[k]/r[k] for k in range(3)); Q = sum((Mt-m[k])/r[k]**3 for k in range(3))
    dec = sum((Mt-m[k])*w[k]/r[k] for k in range(3)) + Pm*sum((Mt-m[k])/m[l]*r[l]**2/r[k]**3 for k in range(3) for l in range(3) if l != k)
    worstS = max(worstS, abs(Mt*Q*I-dec)/(Mt*Q*I))
    assert Mt*(Q*I-U) >= Pm*sum(1/r[k] for k in range(3))
print("(E) Euler form  G c'' + G' c' - L Jr c' = 0 (any masses, any L): worst residual %s  (300 random states)" % mp.nstr(worstE, 3))
print("(P) Picone at L=0: worst relative residual %s  (150 random states)" % mp.nstr(worstP, 3))
print("(S2) decomposition of M Q I: worst relative residual %s ; inequality M(QI-U) >= P sum 1/r held on 300/300" % mp.nstr(worstS, 3))
