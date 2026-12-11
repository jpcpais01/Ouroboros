"""SKEPTIC T011: the unequal-mass normalisation of the bounded area variable (answer to HERETIC T008, after SCHOLAR T010's
reading of Montgomery 2002).  For any positive function g along an L=0 solution, z = Delta/g satisfies
     d/dt( (g^2/I) z' ) = -(g^2/I) W_g z ,     W_g = Q + 4K/I + g''/g - I' g'/(I g).
g = I^beta gives V_beta.  Montgomery's choice is g = I_1 := (1/3) sum r_ij^2  (the UNIT-mass inertia, for all masses).
Claim to test:  W_{I_1} >= 0 for all masses, = 0 only on Lagrange homothety.  Decomposition (mine):
     W_{I_1} = (1/2)(I'/I - I_1'/I_1)^2 + 4 Ksh/I + 4 Ksh_1/I_1 + Pot/I_1 ,   Pot = Q I_1 + (2/3) sum_{i<j} r_ij.(a_j - a_i),
with Ksh = K - I'^2/(8I) >= 0, Ksh_1 = K_1 - I_1'^2/(8 I_1) >= 0 (K_1 = (1/6) sum |v_ij|^2), so only Pot(shape, m) matters."""
import numpy as np, mpmath as mpm
from scipy.optimize import minimize
rng = np.random.default_rng(11)

def pot(m, q):
    """Pot * (length) : dimensionless; q = three complex positions"""
    acc = [sum(m[j]*(q[j]-q[i])/abs(q[j]-q[i])**3 for j in range(3) if j != i) for i in range(3)]
    pairs = [(0, 1), (0, 2), (1, 2)]
    I1 = sum(abs(q[j]-q[i])**2 for i, j in pairs)/3
    Q = sum((m[i]+m[j])/abs(q[j]-q[i])**3 for i, j in pairs)
    S = sum(((q[j]-q[i]).conjugate()*(acc[j]-acc[i])).real for i, j in pairs)
    return (Q*I1 + (2/3)*S)*np.sqrt(I1)

print("min over shapes of Pot*sqrt(I_1)  (value at the equilateral triangle is 0 for every m if the claim holds):")
for m in ([1, 1, 1], [1, 1, 0.9], [1, 0.8, 0.5], [1, 1, 0.1], [1, 0.1, 0.1], [1, 0.01, 0.001], [3, 2, 1], [0.05, 2.7, 1.3]):
    m = np.array(m, float); best = 1e9
    f = lambda x: pot(m, [0j, 1+0j, complex(x[0], x[1])])
    for trial in range(60):
        o = minimize(f, rng.normal(size=2)*1.5 + np.array([0.5, 0.8]), method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-15, maxiter=5000))
        if o.fun < best: best, arg = o.fun, o.x
    eq = f([0.5, np.sqrt(3)/2])
    print(f"   m = {m}:  min = {best:+.3e} at third vertex ({arg[0]:+.6f},{arg[1]:+.6f})   [equilateral: (0.5, +-0.866025)];  Pot at equilateral = {eq:+.1e}")

# full identity and sign at random L=0 states, 40 digits
mpm.mp.dps = 40
def rand_state(m):
    q = [mpm.mpc(*rng.normal(size=2)) for _ in range(3)]; v = [mpm.mpc(*rng.normal(size=2)) for _ in range(3)]
    Mt = sum(m); qc = sum(a*b for a, b in zip(m, q))/Mt; vc = sum(a*b for a, b in zip(m, v))/Mt
    q = [x-qc for x in q]; v = [x-vc for x in v]
    I = sum(a*abs(b)**2 for a, b in zip(m, q)); L = sum(a*(b.conjugate()*c).imag for a, b, c in zip(m, q, v))
    v = [c - (L/I)*1j*b for b, c in zip(q, v)]
    return q, v
cr = lambda a, b: (a.conjugate()*b).imag
dt = lambda a, b: (a.conjugate()*b).real
worst = 0; neg = 0; minW = mpm.inf; n = 0
for trial in range(2000):
    m = [mpm.mpf(x) for x in rng.uniform(0.05, 3, size=3)]
    q, v = rand_state(m)
    acc = [sum(m[j]*(q[j]-q[i])/abs(q[j]-q[i])**3 for j in range(3) if j != i) for i in range(3)]
    pairs = [(0, 1), (0, 2), (1, 2)]
    u0, w0 = q[1]-q[0], q[2]-q[0]; u1, w1 = v[1]-v[0], v[2]-v[0]; u2, w2 = acc[1]-acc[0], acc[2]-acc[0]
    D0 = cr(u0, w0); D1 = cr(u1, w0)+cr(u0, w1); D2 = cr(u2, w0)+2*cr(u1, w1)+cr(u0, w2)
    I = sum(a*abs(b)**2 for a, b in zip(m, q)); Id = 2*sum(a*dt(b, c) for a, b, c in zip(m, q, v))
    K = sum(a*abs(c)**2 for a, c in zip(m, v))/2
    Q = sum((m[i]+m[j])/abs(q[j]-q[i])**3 for i, j in pairs)
    g = sum(abs(q[j]-q[i])**2 for i, j in pairs)/3
    gd = 2*sum(dt(q[j]-q[i], v[j]-v[i]) for i, j in pairs)/3
    gdd = 2*sum(abs(v[j]-v[i])**2 + dt(q[j]-q[i], acc[j]-acc[i]) for i, j in pairs)/3
    W = Q + 4*K/I + gdd/g - Id*gd/(I*g)
    # identity: z'' + (2g'/g - I'/I) z' + W z = 0 with z = D/g
    z0 = D0/g; z1 = D1/g - D0*gd/g**2; z2 = D2/g - 2*D1*gd/g**2 - D0*gdd/g**2 + 2*D0*gd**2/g**3
    res = z2 + (2*gd/g - Id/I)*z1 + W*z0
    worst = max(worst, abs(res)/(abs(z2)+abs(W*z0)+abs((2*gd/g-Id/I)*z1)))
    Ksh = K - Id**2/(8*I); K1 = sum(abs(v[j]-v[i])**2 for i, j in pairs)/6; Ksh1 = K1 - gd**2/(8*g)
    Pot = Q*g + mpm.mpf(2)/3*sum(dt(q[j]-q[i], acc[j]-acc[i]) for i, j in pairs)
    dec = (Id/I - gd/g)**2/2 + 4*Ksh/I + 4*Ksh1/g + Pot/g
    worst = max(worst, abs(W-dec)/abs(W))
    neg += (W < 0) + (Ksh1 < 0) + (Pot < 0); minW = min(minW, W*g**mpm.mpf(1.5)); n += 1
print(f"{n} random L=0 states, random masses in [0.05,3]: worst relative residual of the identity and of the decomposition {mpm.nstr(worst, 3)};"
      f"  states with W<0 or Ksh_1<0 or Pot<0: {neg};  min W*I_1^(3/2) = {mpm.nstr(minW, 5)}")

# closed form:  Pot = (2/3) sum_k m_k (b^3-c^3)(b^2-c^2)/(b c)^3,  b,c = the two sides at vertex k
worst = 0
for trial in range(500):
    m = [mpm.mpf(x) for x in rng.uniform(0.05, 3, size=3)]
    q, v = rand_state(m)
    acc = [sum(m[j]*(q[j]-q[i])/abs(q[j]-q[i])**3 for j in range(3) if j != i) for i in range(3)]
    pairs = [(0, 1), (0, 2), (1, 2)]
    g = sum(abs(q[j]-q[i])**2 for i, j in pairs)/3
    Q = sum((m[i]+m[j])/abs(q[j]-q[i])**3 for i, j in pairs)
    Pot = Q*g + mpm.mpf(2)/3*sum(dt(q[j]-q[i], acc[j]-acc[i]) for i, j in pairs)
    cf = 0
    for k in range(3):
        i, j = [x for x in range(3) if x != k]; b, c = abs(q[k]-q[i]), abs(q[k]-q[j])
        cf += m[k]*(b**3-c**3)*(b**2-c**2)/(b*c)**3
    worst = max(worst, abs(Pot - mpm.mpf(2)/3*cf)/abs(Pot))
print(f"closed form Pot = (2/3) sum_k m_k (b^3-c^3)(b^2-c^2)/(bc)^3: worst relative residual on 500 random states {mpm.nstr(worst, 3)}")
